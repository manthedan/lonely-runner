"""Finite arithmetic checks for the restricted multiplier estimate."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random


def check_witnesses():
    random = Random(21803)
    count = powers = nonunits = 0
    for r in range(4, 47):
        units = [a for a in range(1, r) if gcd(a, r) == 1]
        for _ in range(8):
            a = random.choice(units)
            rho = random.randrange((r + 1) // 2, 2 * r)
            J = random.randrange(1, (r + 1) // 2)
            T = random.randrange(1, min(r, 8))
            support = defaultdict(list)
            for b in units:
                h = (b * rho + r // 2) % r - r // 2
                if 0 < abs(h) <= J:
                    support[h].append(b)
                    assert h % gcd(rho, r) == 0
                    assert len(support[h]) <= gcd(rho, r)
            assert sum(map(len, support.values())) <= 2 * J
            span = defaultdict(set)
            vals = tuple(range(-T, 0)) + tuple(range(1, T + 1))
            for m, n in product(vals, repeat=2):
                for h, labels in support.items():
                    good = [b for b in labels if (m * a - n * b) % r == 0]
                    if not good:
                        continue
                    count += len(good)
                    d = gcd(m, r)
                    assert d == gcd(n, r)
                    nonunits += d > 1

                    e = gcd(d, rho)
                    i, j = m // d, n // d * h
                    assert i * j and j % e == 0 and (i * a * rho - j) % (r // d) == 0
                    assert len({b % (r // d) for b in good}) == 1
                    assert len(good) <= e
                    span[d].add((i, j))
            for d, points in span.items():
                area_min = None
                for (i, j), (k, l) in combinations(points, 2):
                    determinant = abs(i * l - k * j)
                    assert determinant % (r // d) == 0
                    if determinant:
                        area_min = min(area_min or determinant, determinant)
                if area_min:
                    powers += 1
                    # Symmetric hull and triangles with vertex zero.
                    assert len(points) * d * r <= 8 * T * T * J
    assert count > 300 and nonunits > 40 and powers > 5
    print("witness triples", count, "nonunit parameters", nonunits, "rank two", powers)


def mobius(n):
    sign = 1
    for d in range(2, n + 1):
        if n % d:
            continue
        n //= d
        if n % d == 0:
            return 0
        sign = -sign
    assert n == 1
    return sign


def check_gram():
    trials = 0
    random = Random(7112)
    for r in range(2, 45):
        units = [a for a in range(1, r) if gcd(a, r) == 1]
        phi = len(units)
        divisors = {d: mobius(d) for d in range(1, r + 1) if r % d == 0}
        for _ in range(7):
            start = random.randrange(-2 * r, 2 * r)
            L = random.randrange(1, r + 3)
            marks = range(start, start + L)
            used = [m for m in marks if gcd(m, r) == 1]
            h = len(used)
            a = random.choice(units)
            profile = Counter(a * pow(m, -1, r) % r for m in used)
            for b in units:
                other = Counter(b * pow(m, -1, r) % r for m in used)
                gram = sum((phi * profile[u] - h) * (phi * other[u] - h) for u in units)
                pair_count = 0
                total_area = F(0)
                for d, mu in divisors.items():
                    indices = [m for m in marks if m % d == 0]
                    pair_count += mu * sum(
                        (a * m - b * n) % r == 0 for m, n in product(indices, repeat=2)
                    )
                    total_area += F(mu * L * L, r * d)
                assert total_area == F(L * L * phi, r * r)
                assert gram == phi * (phi * pair_count - h * h)
                trials += 1
    print("centered Gram entries", trials)


def intersection(rows):
    n = len(rows)
    table = [list(map(F, row)) for row in rows]
    for j in range(n):
        pivot = next((i for i in range(j, n) if table[i][j]), None)
        if pivot is None:
            return None
        table[j], table[pivot] = table[pivot], table[j]
        scale = table[j][j]
        table[j] = [v / scale for v in table[j]]
        for i in range(n):
            if i != j:
                factor = table[i][j]
                if factor:
                    table[i] = [x - factor * y for x, y in zip(table[i], table[j])]
    return tuple(row[n] for row in table)


def vertices(rows):
    out = set()
    for active in combinations(rows, 5):
        v = intersection(active)
        if v is None:
            continue
        if all(sum(x * y for x, y in zip(v, row)) <= row[-1] for row in rows):
            out.add(v)
    return out


def check_exponents():
    # Variables nu,p,beta,k,u. Dropping omega relaxes all constraints here.
    base = [
        (-3, 0, 0, 0, 0, -7),
        (0, 0, -1, 0, 0, 0),
        (0, 0, 0, 1, 0, 2),
        (0, 1, 0, -1, 0, 0),
        (0, 0, 0, 0, -1, 0),
        (1, -2, 2, 0, 1, 0),
        (1, 2, 0, -3, 0, 0),
        (1, 1, 1, -2, 0, 0),
    ]
    for large in (True, False):
        # epsilon=(3nu−7)/12, v=max(0,u+2−nu+epsilon).
        sign = 1 if large else -1
        vals = vertices(base + [(9 * sign, 0, 0, 0, -12 * sign, 17 * sign)])
        assert vals
        print("positive bins" if large else "unit bins", "vertices", len(vals))
        for nu, p, b, k, u in vals:
            eps = (3 * nu - 7) / 12
            v = max(0, u + 2 - nu + eps)
            assert 0 <= v <= u and k + u - nu - v <= -eps
            ratio = 2 - p - b + u - 2 * v
            assert ratio >= 0 and (ratio > 0 or nu == F(7, 3))
            second = v + k - 1 - (nu + u) / 2
            assert second <= 0 and (second < 0 or nu == F(7, 3))
            if large:
                assert v + 2 * k - 1 - nu - (p + b + u) / 2 <= -11 * eps

    vals = vertices(base + [(-9, 0, 0, 0, 12, -17), (2, 1, 1, -4, 1, -2)])
    assert vals
    print("scalar restriction vertices", len(vals))
    for nu, p, b, k, u in vals:
        assert p + b <= 6 - 2 * nu <= nu - 1
        assert 2 - k + 3 * p / 2 - nu <= 0 and (
            2 - k + 3 * p / 2 - nu < 0 or nu == F(7, 3)
        )


if __name__ == "__main__":
    check_witnesses()
    check_gram()
    check_exponents()
