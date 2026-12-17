"""Independent exact replay of the weighted-norm classification.

Uses Python 3.10+ and no imports from the primary verifier.
Generate rank-three seeds by row Hermite forms. Solve support questions
with integer elimination of equations and Fourier-Motzkin inequalities.
Enumerate all sign choices and exclude nonpointed ones by circuits.
"""

from functools import cache
from itertools import combinations, permutations, product
from math import gcd


def inner(v, w):
    return sum(a * b for a, b in zip(v, w))


def times(a, x):
    return tuple(a * i for i in x)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def project(x):
    return min(x, times(-1, x))


def area(v, w):
    return tuple(v[i - 2] * w[i - 1] - v[i - 1] * w[i - 2] for i in range(3))


def volume(t):
    return inner(t[0], area(t[1], t[2]))


def spans(vectors):
    return any(volume(t) for t in combinations(vectors, 3))


def cofactor_rows(triple):
    return tuple(area(triple[i - 2], triple[i - 1]) for i in range(3))


def residues(triple):
    """Generate the subgroup by the images of the ambient unit vectors."""
    d = abs(volume(triple))
    group = {(0, 0, 0)}
    for column in zip(*cofactor_rows(triple)):
        group = {
            tuple((x + k * y) % d for x, y in zip(q, column))
            for q in group
            for k in range(d)
        }
    assert len(group) == d
    return group


def passes(group):
    d = len(group)
    return all(sum(min(i, d - i) for i in q) >= d for q in group if any(q))


def normal_form(group):
    d = len(group)
    return min(
        tuple(sorted(tuple((s * q[i]) % d for s, i in zip(sign, order)) for q in group))
        for sign in product((-1, 1), repeat=3)
        for order in permutations(range(3))
    )


def hermite_seeds():
    """Upper triangular representative for every integer row lattice."""
    canonical = {}
    total = valid = 0
    for a, b, c in product(range(1, 5), repeat=3):
        if a * b * c > 4:
            continue
        for x, y, z in product(range(b), range(c), range(c)):
            total += 1
            t = ((a, 0, 0), (x, b, 0), (y, z, c))
            group = residues(t)
            if passes(group):
                valid += 1
                canonical.setdefault(normal_form(group), t)
    print("Hermite forms, valid, inequivalent", total, valid, len(canonical))
    for key, t in sorted(canonical.items(), key=lambda v: (len(v[0]), v[0])):
        yield key, t


def candidates(seed):
    """Search an ambient-coordinate cube by Cramer's rule."""
    indices = cofactor_rows(seed)
    d = volume(seed)
    radii = tuple(sum(map(abs, r)) for r in zip(*seed))
    for v in product(*(range(-r, r + 1) for r in radii)):
        if v != project(v) or gcd(*v) != 1:
            continue
        coords = [abs(inner(r, v)) for r in indices]
        if max(coords) <= d <= sum(coords):
            yield v


@cache
def allowed(triple, d):
    k = abs(volume(triple))
    if k < 2:
        return True
    return k <= d and passes(residues(triple))


def all_systems(seed):
    basis = tuple(project(v) for v in seed)
    d = volume(seed)
    pool = list(candidates(seed))
    for v in basis:
        pool.remove(v)
    pool = [
        v for v in pool if all(allowed((a, b, v), d) for a, b in combinations(basis, 2))
    ]
    # A bit mask diff records a forbidden triple after fixing the seed.
    bad = []
    for size in (2, 3):
        for choice in combinations(range(len(pool)), size):
            tail = tuple(pool[j] for j in choice)
            if any(not allowed(t + tail, d) for t in combinations(basis, 3 - size)):
                bad.append(sum(1 << j for j in choice))
    print("  pool, forbidden masks", len(pool), len(bad))
    for mask in range(1 << len(pool)):
        if mask.bit_count() >= 5 and not any(mask & x == x for x in bad):
            yield basis + tuple(v for j, v in enumerate(pool) if mask >> j & 1)


@cache
def primitive_normal(v, w):
    n = area(v, w)
    g = gcd(*n)
    assert g
    return project(tuple(x // g for x in n))


def midpoint_system(columns):
    # An index of the columns divides the determinant of the seed.
    if any(all(volume(t) % p == 0 for t in combinations(columns, 3)) for p in (2, 3)):
        return None
    closed = list(columns)
    pos = 0
    while pos < len(closed):
        u = closed[pos]
        for v in closed[:pos]:
            if any((x - y) % 2 for x, y in zip(u, v)):
                continue
            for sign in (-1, 1):
                w = project(tuple((x + sign * y) // 2 for x, y in zip(u, v)))
                assert any(w)
                if w not in closed:
                    closed.append(w)
                    if len(closed) > 13:
                        return None
        pos += 1
    # Equality in the norm inequalities on all midpoint vectors implies
    # vanishing of any covector strictly violating an individual inequality.
    pairs = [
        (v, w)
        for v, w in combinations(closed, 2)
        if all((x - y) % 2 == 0 for x, y in zip(v, w))
    ]
    normals = {primitive_normal(v, w) for v, w in combinations(columns, 2)}
    compatible = tuple(
        sorted(
            n for n in normals if not any(inner(n, v) and inner(n, w) for v, w in pairs)
        )
    )
    if not spans(compatible):
        return None
    return tuple(sorted(closed)), compatible, normals


def planes_saturated(columns, normals):
    # The index on each plane divides a nonzero triple determinant at most 4.
    for n in normals:
        kernel = [v for v in columns if not inner(v, n)]
        for p in (2, 3):
            if not any(
                any(c % p for c in area(v, w)) for v, w in combinations(kernel, 2)
            ):
                return False
    return True


def circuits(columns):
    """Enumerate the minimal real dependencies by signed cofactors."""
    for k in (3, 4):
        for ids in combinations(range(len(columns)), k):
            group = tuple(columns[j] for j in ids)
            if k == 3:
                if volume(group):
                    continue
                # The first two independent rows give a null vector.
                deps = next(
                    area(a, b)
                    for a, b in combinations(zip(*group), 2)
                    if any(area(a, b))
                )
            else:
                deps = tuple(
                    (-1) ** i * volume(group[:i] + group[i + 1 :]) for i in range(k)
                )
            if all(deps):
                support = sum(1 << i for i in ids)
                positive = sum(1 << i for i, z in zip(ids, deps) if z > 0)
                yield support, positive, support ^ positive


def pointed(columns):
    dependencies = tuple(circuits(columns))
    for mask in range(1 << len(columns)):
        if all(mask & subset not in (pos, neg) for subset, pos, neg in dependencies):
            yield tuple(
                times(-1 if mask >> i & 1 else 1, v) for i, v in enumerate(columns)
            )


def normalize(row):
    g = gcd(*row)
    return tuple(x // g for x in row) if g else row


def reduce_affine(equations, coordinates):
    """Substitute each linear equality into the remaining affine forms.

    The final entry in each tuple is the constant. Any positive rescaling
    preserves equations and the signs of the coordinate expressions.
    """
    equations = list(equations)
    while equations:
        row = equations.pop()
        pivot = next((i for i, x in enumerate(row[:-1]) if x), None)
        if pivot is None:
            if row[-1]:
                return None
            continue
        if row[pivot] < 0:
            row = times(-1, row)

        def drop(r, row=row, pivot=pivot):
            return normalize(
                tuple(
                    row[pivot] * x - r[pivot] * y
                    for j, (x, y) in enumerate(zip(r, row))
                    if j != pivot
                )
            )

        coordinates = tuple(map(drop, coordinates))
        equations = list(map(drop, equations))
    return coordinates


def inequalities_feasible(forms, strict_index=None):
    """Fourier-Motzkin projection of the system of weak/strict lower bounds."""
    strict_indices = strict_index if isinstance(strict_index, set) else {strict_index}
    current = {(row, i in strict_indices) for i, row in enumerate(forms)}
    while current:
        if any(row[-1] < int(strict) and not any(row[:-1]) for row, strict in current):
            return False
        current = {(row, strict) for row, strict in current if any(row[:-1])}
        if not current:
            return True

        def pairs(j, current=current):
            return (
                sum(r[j] > 0 for r, _ in current) * sum(r[j] < 0 for r, _ in current),
                j,
            )

        width = len(next(iter(current))[0]) - 1
        i = min(map(pairs, range(width)))[1]
        positive = []
        negative = []
        rest = set()
        for row, strict in current:
            v = row[:i] + row[i + 1 :]
            if row[i] > 0:
                positive.append((row[i], v, strict))
            elif row[i] < 0:
                negative.append((-row[i], v, strict))
            else:
                rest.add((v, strict))
        for a, x, s in positive:
            for b, y, t in negative:
                rest.add((normalize(add(times(b, x), times(a, y))), s or t))
        current = rest
    return True


@cache
def variable_signs(closed, normals, balance):
    """Compute possible and mandatory supports without vertex enumeration."""
    equations = [tuple(abs(inner(m, x)) for m in normals) + (-1,) for x in closed]
    if balance:
        equations += [tuple(r) + (0,) for r in zip(*normals)]
    n = len(normals)
    coordinates = tuple(tuple(int(i == j) for i in range(n)) + (0,) for j in range(n))
    forms = reduce_affine(equations, coordinates)
    if forms is None or not inequalities_feasible(forms):
        return (), ()
    possible = tuple(
        m for i, m in enumerate(normals) if inequalities_feasible(forms, i)
    )
    forced = tuple(
        m
        for i, m in enumerate(normals)
        if not inequalities_feasible(forms + (times(-1, forms[i]),))
    )
    return possible, forced


def signed_normals(oriented, compatible):
    # Include all midpoint-compatible normals regardless of the unsigned LP.
    return tuple(
        sorted(
            n
            for m in compatible
            for n in (m, times(-1, m))
            if sum(max(0, inner(n, x)) for x in oriented) > 1
        )
    )


REFERENCE = (
    (0, 0, 1),
    (0, 1, -2),
    (0, 1, -1),
    (0, 1, 0),
    (-1, 1, 0),
    (1, -1, 1),
    (1, 0, -1),
    (1, 0, 0),
)
ACTIVE = {(0, -2, -1), (-1, 0, 1), (-1, 0, -1), (2, 2, 1)}


def identify(oriented, forced):
    """Find the identification by choosing images of e1,e2,e3 directly."""
    assert len(oriented) == len(REFERENCE)
    columns = set(oriented)
    for a, b, c in permutations(oriented, 3):
        if abs(volume((a, b, c))) != 1:
            continue
        if add(b, times(-1, c)) not in columns or add(b, times(-2, c)) not in columns:
            continue
        images = {tuple(inner(r, x) for r in zip(a, b, c)) for x in REFERENCE}
        if images == columns:
            pulled = {tuple(inner(f, x) for x in (a, b, c)) for f in forced}
            assert pulled == ACTIVE
            return
    raise AssertionError("No integral identification with the final matrix")


def replay(seed):
    stages = [0] * 5
    for columns in all_systems(seed):
        stages[0] += 1
        assert len(columns) <= 13
        mid = midpoint_system(columns)
        if mid is None:
            continue
        stages[1] += 1
        closed, compatible, normals = mid
        possible, _ = variable_signs(closed, compatible, False)
        if not spans(possible):
            continue
        stages[2] += 1
        assert planes_saturated(columns, normals)
        for u in pointed(columns):
            stages[3] += 1
            signed = signed_normals(u, compatible)
            possible, forced = variable_signs(closed, signed, True)
            if spans(possible):
                stages[4] += 1
                assert possible == forced
                identify(u, forced)
    return tuple(stages)


def contact_sites(normal):
    """Integer box on a face, using each contributing count below one."""
    possible = [x for x in REFERENCE if inner(normal, x) >= 0]
    height = sum(inner(x, normal) for x in possible)
    dims = []
    for row in zip(*possible):
        lo = sum(min(0, x) for x in row)
        hi = sum(max(0, x) for x in row)
        dims.append(range(min(lo + 1, 0), max(hi, 1)))
    return tuple(x for x in product(*dims) if 0 < inner(x, normal) < height)


def contact_feasible(normals, sites):
    """Solve for the eight capacities and the independent free counts."""
    free = [
        (j, i)
        for j, m in enumerate(normals)
        for i, x in enumerate(REFERENCE)
        if inner(m, x) == 0
    ]
    n = len(REFERENCE)
    entries = n + len(free)
    variables = tuple(
        tuple(int(i == k) for k in range(entries)) + (0,) for i in range(entries)
    )
    one = (0,) * entries + (1,)
    forms = list(variables[:n]) + [add(one, times(-1, v)) for v in variables[:n]]
    counts = dict(zip(free, variables[n:]))
    for (j, i), v in counts.items():
        forms.extend([v, add(variables[i], times(-1, v))])
    equations = [(1,) * n + (0,) * len(free) + (-4,)]
    for j, (m, site) in enumerate(zip(normals, sites)):
        for k, goal in enumerate(site):
            row = times(-goal, one)
            for i, x in enumerate(REFERENCE):
                if inner(m, x) >= 0:
                    row = add(row, times(x[k], counts.get((j, i), variables[i])))
            equations.append(row)
    reduced = reduce_affine(equations, forms)
    return reduced is not None and inequalities_feasible(reduced, set(range(2 * n)))


def last_step():
    # Three of the four forced normals already suffice.
    normals = ((0, -2, -1), (-1, 0, 1), (2, 2, 1))
    assert set(normals) <= ACTIVE
    candidates = [contact_sites(f) for f in normals]
    total = possible = 0
    feasible = []
    for sites in product(*candidates):
        total += 1
        if contact_feasible(normals, sites):
            possible += 1
            feasible.append(sites)
            for character in product((0, 1), repeat=3):
                if any(character):
                    assert any(inner(character, x) % 2 for x in sites)
    print("Contact triples, jointly feasible", total, possible)
    for triple in feasible:
        print(" ", triple)
    assert possible


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    counts = []
    for label, seed in hermite_seeds():
        result = replay(seed)
        counts.append(result)
        print("  residue class", label, "counts", result)
    totals = tuple(map(sum, zip(*counts)))
    print("Global counts with both signs", totals)
    assert totals == (3717, 188, 83, 3406, 160)
    last_step()


if __name__ == "__main__":
    main()
