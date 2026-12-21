"""Exact checks for congruence lattices, weighted grids and closed walks."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, isqrt, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def factors(n):
    d = 2
    while d * d <= n:
        e = 0
        while n % d == 0:
            e += 1
            n //= d
        if e:
            yield e
        d += 1
    if n > 1:
        yield 1


def tau(n, j=2):
    ans = 1
    for e in factors(n):
        ans *= comb(e + j - 1, e)
    return ans


def norm2(c):
    return sum(x * x for x in c.values())


def grid(base, coeff):
    b = sorted(base)
    m = len(b)
    points = list(product(b, repeat=2))
    lines = defaultdict(set)
    slopes = Counter()
    for u, v in product(points, repeat=2):
        dx, dy = v[0] - u[0], v[1] - u[1]
        if dx * dy <= 0:
            continue
        p, q = dx // gcd(dx, dy), dy // gcd(dx, dy)
        if p < 0:
            p, q = -p, -q
        slope = F(q, p)
        slopes[slope] += 1
        lines[slope, p * u[1] - q * u[0]].update([u, v])
    assert sum(len(line) * (len(line) - 1) for line in lines.values()) == sum(
        slopes.values()
    )
    assert norm2(slopes) <= m * m * sum(
        len(line) * (len(line) - 1) ** 2 for line in lines.values()
    )
    boxes = 0
    for r in range(2, m + 1):
        width = (8 * m + r - 1) // r
        index = {v: i // width for i, v in enumerate(b)}
        rich = [line for line in lines.values() if len(line) >= r]
        for line in rich:
            cells = {(index[x], index[y]) for x, y in line}
            assert 2 * len(cells) <= r
            boxes += 1
        assert r * len(rich) <= 2 * m * m * width**2

    merged = Counter()
    spectrum = Counter()
    products = Counter()
    ratios = Counter()
    for h, w in coeff.items():
        merged[abs(h)] += w
        for x, y in points:
            spectrum[h * (x - y)] += w
    assert norm2(merged) <= 2 * norm2(coeff)
    for h, k in product(merged, repeat=2):
        products[h * k] += merged[h] * merged[k]
        ratios[F(h, k)] += merged[h] * merged[k]
    term = sum(ratios[r] * slopes[r] for r in ratios)
    assert norm2(spectrum) == m * m * sum(merged.values()) ** 2 + term
    assert norm2(products) == norm2(ratios)
    assert norm2(products) <= max(tau(x) for x in products) * norm2(merged) ** 2
    assert term**2 <= norm2(products) * norm2(slopes)
    return len(lines), boxes, len(spectrum)


def grids():
    coeff = {j: 1 + (j * j + j) % 5 for j in range(-11, 14) if j and j % 7}
    out = [
        grid(base, coeff)
        for base in [
            [29],
            range(-6, 7),
            [j * j * j + 3 * j + 5 for j in range(-6, 6)],
            [2**j for j in range(11)],
            [84 * i + 9 * j for i, j in product(range(4), range(3))],
            [3**35 + 7 * i for i in range(17)],
        ]
    ]
    print(
        "grid lines, rich-line tests, frequency bins:",
        *(sum(row[k] for row in out) for k in range(3)),
    )


def order(g, v):
    return g // gcd(g, v)


def signed(y):
    return [v for v in range(-y, y + 1) if v]


def classes(g, y):
    vals = signed(y)
    residues = [r for r in range(g) if order(g, r) > 2 * y]
    solutions = defaultdict(list)
    groups = defaultdict(list)
    for r, a in product(residues, vals):
        groups[(a * r) % g].append((r, a))
    for cells in groups.values():
        for (r, a), (s, b) in product(cells, repeat=2):
            solutions[r, s].append((a, b))
    labels = {r: [r + g * i for i in (0, 1, 4 + r % 3)] for r in residues}
    freq = Counter()
    left = Counter()
    right = Counter()
    first = Counter()
    direction = Counter()
    direct = Counter()
    independent = collinear = determinants = 0
    for (r, s), vecs in solutions.items():
        assert len({a for a, b in vecs}) == len({b for a, b in vecs}) == len(vecs)
        d = lcm(order(g, r), order(g, s))
        det = [a * f - b * e for (a, b), (e, f) in product(vecs, repeat=2)]
        assert all(k % d == 0 for k in det)
        determinants += len(det)
        if any(det):
            independent += 1
            length2 = min(a * a + b * b for a, b in vecs)
            assert d * d <= 2 * y * y * length2
            # Along a line the Euclidean diameter is less than 3y.
            across = isqrt(8 * y * y * length2) // d + 1
            along = isqrt(8 * y * y // length2) + 1
            assert len(vecs) <= across * along
            assert len(vecs) * d <= 18 * y * y
            for a, b in vecs:
                left[r, a] += 1
                right[s, b] += 1
                for v, w in product(labels[r], labels[s]):
                    k = (a * v - b * w) // g
                    assert k * g == a * v - b * w
                    freq[k] += 1
            continue

        collinear += 1
        a, b = min((a, b) for a, b in vecs if a > 0)
        mult = y // max(a, abs(b))
        assert sorted(vecs) == [(a * t, b * t) for t in signed(mult)]
        for v, w in product(labels[r], labels[s]):
            k = (a * v - b * w) // g
            if k:
                first[k] += 1
                for t in signed(mult):
                    direction[k * t] += 1
            for e, f in vecs:
                out = (e * v - f * w) // g
                if out:
                    direct[out] += 1
    assert independent and collinear and direction == direct
    weight = sum(
        p * q * 2 * (y * gcd(i, j) // max(abs(i), abs(j)))
        for i, p in first.items()
        for j, q in first.items()
    )
    assert norm2(direction) <= weight
    # Integrals on the two sides of Cauchy by counting differences.
    energies = []
    for counts in (left, right):
        diffs = Counter()
        separate = defaultdict(Counter)
        for (r, a), power in counts.items():
            for v, w in product(labels[r], repeat=2):
                diffs[a * (v - w)] += power
                separate[r][a * (v - w)] += power
        assert norm2(diffs) <= len(separate) * sum(norm2(c) for c in separate.values())
        energies.append(norm2(diffs))
    assert norm2(freq) ** 2 <= energies[0] * energies[1]
    print(
        f"g={g}, Y={y}, independent, collinear, determinants, harmonics:",
        independent,
        collinear,
        determinants,
        sum(freq.values()) - freq[0] + sum(direct.values()),
    )


def multiplier_sums():
    # Rational Cauchy with weights w(r)=1/tau(r).
    values = {i: (3 * i * i + i + 2) % 13 for i in range(1, 151)}
    bound1 = sum(F(tau(i), i) for i in values)
    bound2 = sum(
        a * a * sum(F(1, tau(d)) for d in values if i % d == 0)
        for i, a in values.items()
    )
    common = sum(
        F(iw * jw * gcd(i, j), max(i, j))
        for i, iw in values.items()
        for j, jw in values.items()
    )
    # Also test the square-root form on square indices.
    limit = 200
    squares = {i * i: values[i] for i in range(1, isqrt(limit) + 1)}
    assert common <= bound1 * bound2
    root = sum(
        F(iw * jw * gcd(i, j), isqrt(i * j))
        for i, iw in squares.items()
        for j, jw in squares.items()
    )
    exact_divisors = sum(
        sum(F(iw, isqrt(i)) for i, iw in squares.items() if i % d == 0) ** 2 * d
        for d in range(1, limit + 1)
    )
    assert root <= exact_divisors
    print(
        "gcd kernels, ordinary and square pairs:", len(values) ** 2, len(squares) ** 2
    )


def order_sums(g, y):
    residues = list(range(1, g))
    merged = defaultdict(Counter)
    for r in residues:
        d = order(g, r)
        for e in range(1, y + 1):
            if d % e == 0:
                m = d // e
                x = (r // (g // d)) % m
                assert gcd(x, m) == 1
                merged[d, e][x] += 1
    direct = sum(F(norm2(c), e) for (d, e), c in merged.items())
    by_pairs = F(0)
    for r, s in product(residues, repeat=2):
        d = order(g, r)
        if d == order(g, s):
            j = order(g, r - s)
            by_pairs += sum(F(1, e) for e in range(j, y + 1, j) if d % e == 0)
    q = sum(F(1, order(g, r - s)) for r, s in product(residues, repeat=2))
    assert direct == by_pairs <= q * sum(F(1, e) for e in range(1, y + 1))
    return len(merged)


def walk(m, y, j):
    assert 2 * y**j < m
    units = [v for v in signed(y) if gcd(m, v) == 1]
    start = {u * v % m for u, v in product(units, repeat=2)}
    cells = defaultdict(Counter)
    for x in start:
        for u in units:
            cells[x * u % m][x] += 1
    graph = defaultdict(Counter)
    for c in cells.values():
        for x, y0 in product(c, repeat=2):
            graph[x][y0] += c[x] * c[y0]
    trace = 0
    for root in start:
        ways = {root: 1}
        for _ in range(j):
            after = Counter()
            for x, w in ways.items():
                for z, power in graph[x].items():
                    after[z] += power * w
            ways = after
        trace += ways[root]
    products0 = Counter()
    for steps in product(units, repeat=j):
        val = 1
        for u in steps:
            val *= u
        products0[val] += 1
    assert len(products0) == len({t % m for t in products0})
    assert trace <= len(start) * norm2(products0)
    assert norm2(products0) <= 4**j * sum(tau(n, j) ** 2 for n in range(1, y**j + 1))
    print(
        f"walks modulus {m}, length {j}, trace, unit products:", trace, len(products0)
    )


if __name__ == "__main__":
    grids()
    for mod, cap in [(45, 7), (60, 9), (84, 8), (105, 9)]:
        classes(mod, cap)
    multiplier_sums()
    print("order groupings:", sum(order_sums(mod, 15) for mod in [36, 72, 105, 120]))
    for mod, cap, power in [(377, 7, 2), (730, 7, 3), (2501, 5, 4), (9009, 4, 5)]:
        walk(mod, cap, power)
    checks = 0
    for rank, n in product(range(2, 9), range(1, 2001)):
        assert tau(n, rank) ** 2 <= tau(n, rank**2)
        checks += 1
    print("factorization inequalities:", checks)
