"""Exact finite diagnostics for Thin Labels. Run with assertions enabled."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd


def rational():
    """Test both comparisons in (3), then remove a most populated center."""
    rows = bins = pairs = opposite = hits = remaining = 0
    primes = (3, 5, 7, 11, 13)
    P = 7
    for Y in (4093, 5021):
        X = Y * P
        by_bin = defaultdict(lambda: defaultdict(list))
        by_row = defaultdict(list)
        for d in range(14, 48):
            for a in range(1, d):
                if gcd(a, d) != 1:
                    continue
                for f, p in product(range(-2, 3), primes):
                    if d % p == 0:
                        continue
                    # x=a/d+f/X, image in [i/Y,(i+1)/Y) modulo one.
                    branch, i = divmod((p * (X * a + d * f)) // (P * d), Y)
                    u = p * a - branch * d
                    v = (2 * i + 1) * d - 2 * Y * u
                    assert gcd(u, d) == 1 and abs(P * v - 2 * p * f * d) <= P * d
                    by_row[d, a, f].append((p, i, u, v, branch))
                    by_bin[i][d].append((p, a, f, u, branch))
        rows += len(by_row)
        bins += len(by_bin)
        for groups in by_bin.values():
            for d, items in groups.items():
                assert len({u for _, _, _, u, _ in items}) == 1
                for (p, a, f, u, j), (q, b, g, _, k) in combinations(items, 2):
                    if p == q:
                        assert j == k and a == b
                        continue
                    opposite += 1
                    assert (p * a - q * b) % d == 0
                    assert abs(p * f - q * g) <= P
                    assert (u + j * d) % p == (u + k * d) % q == 0
        for (d, a, f), labels in by_row.items():
            for (p, _, u, v, _), (q, _, w, z, _) in combinations(labels, 2):
                pairs += 1
                assert (q * u - p * w) % d == 0
                assert abs(q * v - p * z) <= (p + q) * d
            speeds = {}
            expected = 0
            for p, i, _, _, j in labels:
                centers = set()
                for e, items in by_bin[i].items():
                    u = items[0][3]
                    center = Fraction(j * e + u, p * e)
                    assert center not in centers
                    centers.add(center)
                    # Check both ends of [x-1/X,x+1/X].
                    for shift in (-1, 1):
                        assert (
                            abs(p * e * (X * a + d * (f + shift)) - d * X * (j * e + u))
                            <= 12 * P * d * e
                        )
                    assert speeds.setdefault(p * e, center) == center
                expected += len(centers) - 1
            hits += len(speeds)
            after = len(speeds) - max(Counter(speeds.values()).values())
            assert after * len(primes) >= expected
            remaining += after
    assert min(remaining, pairs, opposite) > 0
    print(
        "Rational rows, image bins, row pairs, bin pairs, speeds, retained",
        rows,
        bins,
        pairs,
        opposite,
        hits,
        remaining,
    )


def independent(u, v):
    return any(u[i] * v[j] != u[j] * v[i] for i, j in ((0, 1), (1, 2), (2, 0)))


def determinant(u, v, w):
    return sum(
        w[k] * (u[i] * v[j] - u[j] * v[i])
        for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1))
    )


def sections():
    """Compute successive minima by direct enumeration in the box in (13)."""
    rank = [0] * 4
    combinations_checked = projected = reductions = 0
    D = 420
    P = 7
    limit = D * P**2

    for T, x, y in product(
        (770, 2100, 7560), (16, 71, 77, 126, 143, 181), (4, 60, 84, 89, 105, 131, 173)
    ):

        def norm(v, T=T, x=x, y=y):
            a, b, c = v
            return max(D * abs(a), D * abs(b), T * abs(a * x - b * y - c * D))

        points = []
        for a, b in product(range(-(P**2), P**2 + 1), repeat=2):
            if a == b == 0:
                continue
            c = (a * x - b * y + D // 2) // D
            v = (a, b, c)
            width = norm(v)
            if width <= limit:
                points.append((width, v))
        points.sort()
        for p in (3, 5, 7, 11, 13):
            basis = []
            for width, v in points:
                if v[0] % p:
                    continue
                if (
                    not basis
                    or (len(basis) == 1 and independent(basis[0][1], v))
                    or (len(basis) == 2 and determinant(basis[0][1], basis[1][1], v))
                ):
                    basis.append((width, v))
                    if len(basis) == 3:
                        break
            rank[len(basis)] += 1
            if len(basis) == 3:
                assert determinant(*(v for _, v in basis)) % p == 0
            if len(basis) != 2:
                continue
            (m, u), (n, v) = basis
            if not u[0] and not v[0]:
                continue
            for j in range(n // m):
                w = (
                    tuple((j + 1) * z for z in u)
                    if u[0]
                    else tuple(r + j * z for r, z in zip(v, u))
                )
                assert w[0] and w[0] % p == 0 and norm(w) <= 2 * n
                combinations_checked += 1
        # A=0 gives the approximation at the second endpoint in (15).
        for width, (a, b, c) in points:
            if a:
                continue
            r = Fraction(-c, b)
            assert r.denominator * max(1, T * abs(Fraction(y, D) - r)) <= Fraction(
                width, D
            )
            for p in (3, 5, 7, 11, 13):
                s = p * r
                reductions += s.denominator < r.denominator
                for shift in (-1, 1):
                    row = Fraction(p * y, D) + Fraction(shift * P, T)
                    assert s.denominator * max(
                        1, Fraction(T, P) * abs(row - s)
                    ) <= 3 * Fraction(width, D)
                    projected += 1
            break
    assert min(rank[1:]) > 0 and reductions > 0
    print(
        "Sections by rank, nonzero combinations, projections, reductions",
        *rank,
        combinations_checked,
        projected,
        reductions,
    )


def records():
    # Build exact legs with all branches in [0,1) for the left points.
    count = 0
    for p1, p2, q1, q2 in permutations((3, 5, 7, 11), 4):
        for u0 in (1, 5, 13, 20):
            u = Fraction(u0, 23)
            i1, i2 = int(q1 * u), int(q2 * u)
            for j1, j2 in product(range(p1), range(p2)):
                u1 = (q1 * u - i1 + j1) / p1
                u2 = (q2 * u - i2 + j2) / p2
                a, b, c = q2 * p1, q1 * p2, q1 * (i2 - j2) - q2 * (i1 - j1)
                assert gcd(a, b) == 1 and a * u1 - b * u2 == c
                assert ((p1 * u1) % 1) == ((q1 * u) % 1)
                assert ((p2 * u2) % 1) == ((q2 * u) % 1)
                count += 1
    print("Four-label records", count)


def margins():
    # Each exponent is represented by its integer numerator with denominator Z.
    Z = 60
    beta = Z // 3
    rational = mixed = sharp = 0
    for t, c in product(range(1, 2 * Z // 3), range(Z + 1)):
        m = Z + t - c
        e = min(2 * m - 2 * t, m if c > 0 else 3 * Z // 2)
        assert e + beta < Z - t + m
        assert 2 * e + beta - Z + 3 * t - 3 * m < 0
        rational += 1
    for t in range(Z // 4, beta + 1):
        for sigma in range(min(2 * t - Z // 2, beta - t) + 1):
            theta = Z + sigma
            for c in range(t + sigma, Z + sigma + 1):
                for E in range(beta - t + 1):
                    if (
                        2 * E > max(2 * (beta - t - sigma), c + E - Z)
                        or c + E > Z + sigma
                    ):
                        continue
                    low = Z - t - sigma - E
                    rho = Z - t + c
                    assert 3 * rho + low - 4 * Z - (c + E + sigma - Z) >= Z // 3
                    assert low + theta >= 5 * Z // 3
                    for k in range(2 * Z, 8 * Z // 3):
                        g = 10 * Z // 3 - k
                        assert 4 * Z - k > g > 2 * Z // 3
                        assert 2 * (4 * Z - g) - (k + 8 * Z // 3) <= 4 * Z // 3
                        assert 2 * Z // 3 < theta and Z // 3 < 2 * t
                        mixed += 1
                        if low + theta == 5 * Z // 3:
                            assert sigma == 0
                            w = 2 * Z - (g - 2 * Z // 3)
                            assert w < 2 * Z and 2 * w - k <= 3 * Z // 2
                            assert w - (k + Z - beta) == -4 * Z // 3
                            sharp += 1
    print("Tail margins, mixed ranges, equality cases", rational, mixed, sharp)


if __name__ == "__main__":
    rational()
    sections()
    records()
    margins()
