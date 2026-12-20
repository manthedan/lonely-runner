"""Exact checks for the two-section argument, using the standard library."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, lcm, prod


def determinant(rows):
    """Bareiss elimination over the integers."""
    a = [list(r) for r in rows]
    n = len(a)
    d = 1
    sign = 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * a[k][k] - a[i][k] * a[k][j]
                a[i][j], r = divmod(num, d)
                assert not r
        d = a[k][k]
    return a[-1][-1] * sign


def exponents(cols):
    c = min(i + j for i, j in cols)
    b = sum(i + j for i, j in cols)
    lengths = Counter(j for i, j in cols)
    low = 2 * sum(comb(n, 2) for n in lengths.values())
    return c, b, low, c * len(cols)


CONIC = ((2, 0), (1, 1), (0, 2), (2, 1), (1, 2), (2, 2))


def shapes():
    assert exponents(CONIC) == (2, 16, 8, 12)
    tests = 0
    for m in range(3, 103, 3):
        c = 2 * m // 3
        shape = [(i, j) for i, j in product(range(m + 1), repeat=2) if i + j >= c]
        _, b, low, cm = exponents(shape)
        for v, lead in zip((b, low, cm), (73, 53, 42)):
            assert abs(v - F(lead * m**3, 81)) < 4 * m * m
        assert b == m * (m + 1) ** 2 - sum(i * (i + 1) for i in range(c))
        assert cm == c * ((m + 1) ** 2 - comb(c + 1, 2))
        assert low == 2 * sum(comb(m + 1 - max(0, c - j), 2) for j in range(m + 1))
        tests += 1
    # All injective choices of coordinate exponents in the conic expansion.
    choices = [list(product(range(i + 1), range(j + 1))) for i, j in CONIC]
    count = 0
    for shifts in product(*choices):
        if len(set(shifts)) < len(CONIC):
            continue
        # The lower bound for each order is a formal polynomial statement.
        # Grouping only by distinct pairs can retain cancelling low terms.
        count += 1
    # Compute the combined coefficient for each choice of new columns.
    support = set().union(*map(set, choices))
    nonzero = cancel = 0
    for new in combinations(sorted(support), 6):
        degree1 = sum(i for i, j in new)
        degree2 = sum(j for i, j in new)
        coefficient = determinant(
            [[comb(i, k) * comb(j, l) for k, l in new] for i, j in CONIC]
        )
        if coefficient:
            nonzero += 1
            assert degree1 >= 4 and degree2 >= 4
        elif min(degree1, degree2) < 4:
            cancel += 1
    assert count and nonzero and cancel
    print("shapes and expansions", tests, count, nonzero, cancel)


def arithmetic_minors():
    tests = shared = nonzero = with_overlap = 0
    for y, z in product(range(2, 12), repeat=2):
        for r, s in ((1, 1), (1, -1), (y, -z), (2, 4)):
            entries = []
            for x in range(2, 50):
                roots = []
                for t, v in ((r, y), (s, z)):
                    g = gcd(v, x)
                    if t % g:
                        break
                    k = x // g
                    j = (-t // g * pow(v // g, -1, k)) % k
                    # Perturb the chosen representative to avoid rank loss.
                    j += k * ((x * v + t) % 5 - 2)
                    if not t + v * j:
                        j += k
                    roots.append(t + v * j)
                if len(roots) == 2:
                    entries.append((x, *roots))
            for i in range(len(entries) - 5):
                block = entries[i : i + 6]
                value = determinant(
                    [[u**a * v**b for a, b in CONIC] for x, u, v in block]
                )
                dx = prod(x**2 for x, u, v in block)
                dy = (y * z) ** 4
                assert value % lcm(dx, dy) == 0
                tests += 1
                nonzero += bool(value)
                shared += bool(value and gcd(y, z) > 1)
                with_overlap += bool(value and gcd(dx, dy) > 1)
    assert shared and with_overlap
    print(
        "minors, nonzero, shared moduli, overlapping factors",
        tests,
        nonzero,
        shared,
        with_overlap,
    )


def interpolation():
    ptests = roots = global_cases = 0
    for p in (2, 3, 5, 7):
        for e in range(1, 6):
            q = p**e
            modulus = p ** ((e + 1) // 2)
            for a, b, c in product(range(-2, 3), repeat=3):
                if gcd(a, b, c, p) > 1:
                    continue
                solutions = [t for t in range(q) if (a * t * t + b * t + c) % q == 0]
                assert len({t % modulus for t in solutions}) <= 2
                ptests += 1
                roots += len(solutions)
    for y, z in product(range(1, 45), repeat=2):

        def least(d):
            return next(j for j in range(1, d + 1) if j * j % d == 0)

        for a, b, c, d in ((1, 1, 1, 1), (2, -1, 5, 7), (-3, 2, 4, 3), (3, 0, 3, 5)):
            # U2=(a U1^2+b U1)/d, with U1=y t+c, U2=z t'+c.
            q = (
                d
                * z
                // gcd(d * z, a * y * y, (2 * a * c + b) * y, a * c * c + b * c - d * c)
            )
            m = z // gcd(z, y * y)
            assert q * gcd(c, z) % m == 0
            assert least(q) * gcd(c, z) >= least(m)
            global_cases += 1
    print("prime powers, roots, normalized polynomials", ptests, roots, global_cases)


def nearby_rows():
    # Exact Taylor data through order five on integer polynomial graphs.
    tests = nonzero = 0
    for a, b, c in product(range(-2, 3), repeat=3):

        def f(t, a=a, b=b, c=c):
            return a * t**3 + b * t + c

        for vals in combinations(range(-5, 5), 6):
            rows = [[t**i * f(t) ** j for i, j in CONIC] for t in vals]
            vand = prod(v - u for u, v in combinations(vals, 2))
            value = determinant(rows)
            diff = [rows[0]]
            for d in range(1, 6):
                order = []
                for j, (row, prev) in enumerate(zip(rows[1:], rows)):
                    step = vals[j + d] - vals[j]
                    assert all((x - y) % step == 0 for x, y in zip(row, prev))
                    order.append([(x - y) // step for x, y in zip(row, prev)])
                rows = order
                diff.append(rows[0])
            assert value == vand * determinant(diff)
            tests += 1
            nonzero += bool(value)
    assert nonzero
    print("divided differences and nonzero minors", tests, nonzero)


def ranges():
    inside = outside = 0
    for a_i in range(101, 201):
        a = F(a_i, 200)
        lower = max((15 - 14 * a) / 4, (288 * a + 265) / 232)
        for u in [F(j, 100) for j in range(160, 321)] + [lower]:
            right = min(2 * a - 1, (4 * u - 15 + 14 * a) / 11)
            left = max(0, (146 * a - 44 * u) / 53)
            assert (u > lower) == (right > left)
            if u > lower:
                s = (right + left) / 2
                assert 0 <= s < 2 * a - 1 and 22 * u > 73 * a - 53 * s / 2
                assert 4 * u > 16 * a - 4 * s - 15 * (2 * a - 1 - s)
                inside += 1
            else:
                outside += 1
    assert (15 - 14 * F(11, 20)) / 4 == (288 * F(11, 20) + 265) / 232 == F(73, 40)
    print("ranges inside and outside", inside, outside)


if __name__ == "__main__":
    shapes()
    arithmetic_minors()
    interpolation()
    nearby_rows()
    ranges()
