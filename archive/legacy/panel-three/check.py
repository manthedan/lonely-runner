"""Finite checks of ternary charts and the repeated sampling argument."""

from itertools import combinations, permutations, product
from random import Random


def linear_combinations(forms):
    span = {(0,) * len(forms[0])}
    for form in forms:
        if form not in span:
            span |= {
                tuple((x + c * y) % 3 for x, y in zip(v, form, strict=True))
                for v in span
                for c in (1, 2)
            }
    return span


def verify_ternary_functions():
    # Each slice in the last input is a Latin square and values in each
    # stack must form a permutation.
    candidates = list(permutations(range(3)))
    squares = [
        tuple(z for row in rows for z in row)
        for rows in product(candidates, repeat=3)
        if all(len(set(column)) == 3 for column in zip(*rows, strict=True))
    ]
    assert len(squares) == 12
    affine = set(
        linear_combinations(
            [(1,) * 27]
            + [tuple(x[i] for x in product(range(3), repeat=3)) for i in range(3)]
        )
    )
    count = 0
    for triple in product(squares, repeat=3):
        if all(len(set(column)) == 3 for column in zip(*triple, strict=True)):
            assert tuple(x for layer in triple for x in layer) in affine
            count += 1
    assert count == 24
    return count


def bits(mask):
    while mask:
        b = mask & -mask
        yield b
        mask -= b


def cells(events, universe):
    intersections = {universe}
    for a in events:
        intersections.update([e & a for e in intersections])
    return intersections


def check_event_law(events, universe):
    size = universe.bit_count()
    assert len(set(events)) == len(events)
    assert all(3 * e.bit_count() == size for e in events)
    states = cells(events, universe)
    assert all(
        b.bit_count() > 0
        and (b & a).bit_count() in {b.bit_count(), b.bit_count() // 3}
        and 3 * (b & a).bit_count() >= b.bit_count()
        for b in states
        for a in events
    )
    return len(states) * len(events)


def make_system():
    # Five events realizing the non-ternary rank-three uniform matroid.
    # Glue a projective plane to the first event using a shared coordinate.
    atoms = [set()] * 6 + [set(range(5))]
    atoms += [set(pair) for pair in combinations(range(5), 2)] * 2
    assert len(atoms) == 27
    outcomes = [
        (atom, int(0 not in atom), u, v)
        for atom in atoms
        for u, v in product(range(3), repeat=2)
    ]
    universe = (1 << len(outcomes)) - 1
    events = [
        sum(1 << i for i, item in enumerate(outcomes) if j in item[0]) for j in range(5)
    ]
    for a, b, c in product(range(3), repeat=3):
        if not (b or c):
            continue
        mask = sum(
            1 << i
            for i, (_, x, u, v) in enumerate(outcomes)
            if not (a * x + b * u + c * v) % 3
        )
        if mask not in events:
            events.append(mask)
    assert len(events) == 17
    check_event_law(events, universe)
    return universe, events


def line(events, x, y):
    common = x & y
    return [e for e in events if common & e == common]


def complete(events, universe, x):
    enlarged = list(events)
    lines = []
    for y in events:
        if x == y:
            continue
        members = line(enlarged, x, y)
        if len(members) == 3:
            missing = (x & y) | (universe ^ (members[0] | members[1] | members[2]))
            assert missing not in enlarged
            enlarged.append(missing)
            members.append(missing)
        if len(members) == 4 and members not in lines:
            lines.append(members)
    return enlarged, lines


def test_chart(events, universe, x):
    enlarged, lines = complete(events, universe, x)
    identities = check_event_law(enlarged, universe)
    atoms = {}
    for bit in bits(universe ^ x):
        code = tuple(bool(bit & y) for y in enlarged)
        atoms[code] = atoms.get(code, 0) | bit
    outside = list(atoms.values())
    forms = [(1,) * len(outside)]
    for members in lines:
        others = [y for y in members if y != x]
        assert all(sum(bool(y & bit) for y in others) == 1 for bit in outside)
        forms.append(
            tuple(next(i for i, y in enumerate(others) if bit & y) for bit in outside)
        )
    affine = set(linear_combinations(forms))
    representatives = {x: forms[0]}
    for y in events:
        if y == x:
            continue
        for f in affine:
            if all(
                bool(y & bit) == (v == 0) for bit, v in zip(outside, f, strict=True)
            ):
                representatives[y] = f
                for t in (1, 2):
                    event = (x & y) | sum(
                        bit for bit, v in zip(outside, f, strict=True) if v == t
                    )
                    if event not in enlarged:
                        enlarged.append(event)
                break
    identities += check_event_law(enlarged, universe)
    for y, z in combinations(representatives, 2):
        assert all(w in representatives for w in line(events, y, z))
        f, g = representatives[y], representatives[z]
        span = set(linear_combinations([f, g]))
        assert len(span) == 9
        for w, h in representatives.items():
            assert (h in span) == (w in line(events, y, z))
            identities += 1
    for y in events:
        if y != x and len(line(events, x, y)) >= 3:
            assert y in representatives
    return set(representatives), identities


def test_sampling(events, charts, rng):
    all_triangles = [
        (x, y, z) for x, y, z in permutations(events, 3) if x & y & z == x & y
    ]
    edges = {(x, y) for x, y, _ in all_triangles}
    checks = 0
    for _ in range(20):
        sample = {x for x in events if rng.random() < 0.8}
        triangles = [t for t in all_triangles if set(t) <= sample]
        active = {(y, z) for y, z, _ in triangles}
        for x in sample:
            chart = charts[x]
            graph = sum(
                (x, y) in edges
                and (x, z) in edges
                and (y, z) in edges
                and (y, z) in active
                for y, z in permutations(sample - {x}, 2)
            )
            assert graph <= sum(set(t) <= chart for t in triangles)
            checks += 1
        old = rng.sample(list(charts.values()), min(len(charts), 3))
        covered = set().union(*(set(product(sample & c, repeat=2)) for c in old))
        earlier = sum(sum(set(t) <= c for t in triangles) for c in old)
        for c in charts.values():
            gain = len(set(product(sample & c, repeat=2)) - covered)
            assert sum(set(t) <= c for t in triangles) - earlier <= 2 * gain
            checks += 1
    return checks


def run():
    rng = Random(360117)
    universe, pool = make_system()
    identities = 0
    count = 0
    tests = 0
    for i in range(16):
        events = pool if not i else [x for x in pool if rng.random() < 0.69]
        charts = {}
        for x in events:
            c, n = test_chart(events, universe, x)
            charts[x] = c
            identities += n
            count += 1
        tests += test_sampling(events, charts, rng)
    print("ternary quasigroups", verify_ternary_functions())
    print("charts", count)
    print("extension and line identities", identities)
    print("area and triangle comparisons", tests)


if __name__ == "__main__":
    run()
