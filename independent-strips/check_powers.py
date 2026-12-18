"""Direct ranks and missed points for cyclic prime powers."""

from itertools import product
from math import comb, gcd


def rows(p, d):
    return [tuple(pow(t, i, p) for i in range(d)) for t in range(p)] + [
        (0,) * (d - 1) + (1,)
    ]


def multiply(f, linear, p, q):
    out = {}
    for a, c in f.items():
        for j, b in enumerate(linear):
            if b and a[j] < q - 1:
                i = a[:j] + (a[j] + 1,) + a[j + 1 :]
                out[i] = (out.get(i, 0) + b * c) % p
    return {a: c for a, c in out.items() if c}


def matrix_rank(f, p, q, d, bound=None):
    if not f:
        return 0
    pivots = {}
    for u in product(range(q if bound is None else bound), repeat=d):
        if bound is not None and sum(u) >= bound:
            continue
        row = {}
        for a, c in f.items():
            z = tuple(x + y for x, y in zip(a, u, strict=True))
            if max(z) < q:
                row[z] = c
        while row:
            key = min(row)
            if key not in pivots:
                inv = pow(row[key], -1, p)
                pivots[key] = {a: c * inv % p for a, c in row.items()}
                break
            t = row[key]
            for a, c in pivots[key].items():
                z = (row.get(a, 0) - t * c) % p
                if z:
                    row[a] = z
                else:
                    row.pop(a, None)
    return len(pivots)


def all_powers(p, q, d):
    directions = rows(p, d)
    counts = [0, 0, 0, 0]

    def walk(h, f):
        if len(h) < len(directions):
            for exponent in range(q):
                walk(h + (exponent,), f)
                f = multiply(f, directions[len(h)], p, q)
            return
        counts[0] += 1
        gap = d * q - sum(h) - sum(min(e, q // p) for e in h)
        if not f:
            assert gap <= 0
            counts[1] += 1
        k = max(1, sum(bool(e) for e in h))
        # Same Hasse proof, using exactly k positive directions.
        bound = max(0, min(q - max(h), (gap + 2 * k - 1) // (2 * k)))
        if bound >= 2:
            rank = matrix_rank(f, p, q, d, bound)
            assert rank == comb(bound + d - 1, d)
            counts[2] += rank
            counts[3] += int(bound > p + 1)

    walk((), {(0,) * d: 1})
    return counts


def row_choices(v, p, q, points, all_sets):
    fibers = [0] * q
    for i, x in enumerate(points):
        r = sum(a * b for a, b in zip(v, x, strict=True)) % q
        fibers[r] |= 1 << i
    scale = gcd(q, *v)
    reduced = tuple((x // scale) % p for x in v)
    u = pow(next(x for x in reduced if x), -1, p)
    normal = tuple(u * x % p for x in reduced)
    slope = rows(p, len(v)).index(normal)
    masks = range(1 << q) if all_sets else [0] + [1 << j for j in range(q)]
    data = []
    for s in masks:
        hit = sum(f for r, f in enumerate(fibers) if s >> r & 1)
        degree = hit.bit_count() // (len(points) // q)
        data.append((slope, degree, hit))
    return data


def all_tables(p, q, forms, all_sets):
    d = len(forms[0])
    points = list(product(range(q), repeat=d))
    directions = rows(p, d)
    tables = [row_choices(v, p, q, points, all_sets) for v in forms]
    counts = [0, 0, 0]
    cache = {}
    for sample in product(*tables):
        hit = 0
        loads = [0] * (p + 1)
        for slope, degree, mask in sample:
            loads[slope] += degree
            hit |= mask
        if max(loads) >= q:
            continue
        h = tuple(loads)
        if h not in cache:
            f = {(0,) * d: 1}
            for power, direction in zip(h, directions, strict=True):
                for _ in range(power):
                    f = multiply(f, direction, p, q)
            cache[h] = matrix_rank(f, p, q, d)
        misses = len(points) - hit.bit_count()
        assert misses >= cache[h]
        counts[0] += 1
        counts[1] += int(misses == cache[h] and misses > 0)
        counts[2] += int(misses == 0)
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cases = [
        (2, 4, 2),
        (2, 4, 3),
        (2, 8, 2),
        (2, 8, 3),
        (3, 9, 2),
        (3, 9, 3),
        (2, 16, 2),
    ]
    n, z, t, a = map(sum, zip(*(all_powers(*case) for case in cases), strict=True))
    assert a > 0
    print(
        f"{n:,} powers, {z:,} vanishing products, {t:,} independent images, {a:,} tests beyond ordinary derivatives"
    )

    table_cases = [
        (2, 4, [(1, 0), (1, 2), (2, 2), (0, 1), (1, 1)], True),
        (2, 4, [(1, 0, 0), (1, 2, 0), (0, 0, 1), (2, 2, 2)], True),
        (2, 8, [(1, 0), (1, 2), (4, 0), (2, 6), (1, 1), (0, 1)], False),
        (3, 9, [(1, 0), (1, 3), (3, 0), (1, 1), (2, 1), (0, 1)], False),
    ]
    n, t, z = map(sum, zip(*(all_tables(*case) for case in table_cases), strict=True))
    print(
        f"{n:,} tables with combined loads below q, {t:,} attained positive ranks, {z:,} covers"
    )
