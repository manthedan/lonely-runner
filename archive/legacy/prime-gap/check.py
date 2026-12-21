"""Exact checks for two selected primes, the surplus, and its cost."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod

SMALL = (2, 3, 5, 7)
CHOICES = (11, 13, 17)
FRESH = 19
SPARE = (487, -491)


def extension_pool(x, y, g):
    for p, s, a, b in product(CHOICES, range(1, 6), range(-15, 16), range(-14, 15)):
        c = p * s
        if not a * b or gcd(p, x * y) != 1 or gcd(a, b, c) > 1:
            continue
        z, r = divmod(-a * x - b * y, c)
        if r or z <= 0 or z in (x, y):
            continue
        u = g // gcd(g, z)
        assert s % u == 0
        yield a, b, c, z, p, u


def test_states(x, y, signs, pairs):
    g = gcd(x, y)
    X, Y = x // g, y // g
    Q = pow(X, -1, Y)
    P = (X * Q - 1) // Y
    assert X * Q - Y * P == 1
    candidates = list(extension_pool(x, y, g))
    for S, l0 in product((1, 2, 3, 5, 7, 10, 15, 21), range(g)):
        left, right = P * S + X * l0, Q * S + Y * l0
        ranks = gcd(x, left), gcd(y, right)

        def lift(U, S=S, l0=l0, ranks=ranks):
            J = S * U
            ell = U * l0 % g
            assert l0 == ell * pow(U, -1, g) % g
            nx, ny = P * J + X * ell, Q * J + Y * ell
            assert X * ny - Y * nx == J
            assert (gcd(x, nx), gcd(y, ny)) == ranks
            return J, nx, ny

        working = []
        for idx, item in enumerate(candidates):
            a, b, c, z, p, u = item
            J, nx, ny = lift(p * SPARE[idx % 2])
            A, D = a * P + b * Q, a * X + b * Y
            assert D * g == -c * z and gcd(c // p, J // S) == 1
            good = (a * nx + b * ny) % c == 0
            assert good == ((A * S + D * l0) % (c // p) == 0)
            signs["inputs"] += 1
            if not good:
                continue
            nz = -(a * nx + b * ny) // c
            d = gcd(J, (x * nz - z * nx) // gcd(x, z), (y * nz - z * ny) // gcd(y, z))
            assert abs(J) == c // u * d
            stock = {q for q in SMALL if d % q == 0 and gcd(q, x * y * z * c) == 1}
            assert all(S % q == 0 for q in stock)
            signs["used"] += 1
            signs["negative"] += J < 0
            signs["lift"] += u > 1
            working.append((*item, stock))
        for i, j in combinations(working[:: max(1, len(working) // 22)], 2):
            a, b, c, z, p, _, stock = i
            aa, bb, cc, zz, pp, _, other = j
            delta = a * bb - aa * b
            if not delta:
                continue
            J, nx, ny = lift(p * pp * FRESH)
            nz, r = divmod(-a * nx - b * ny, c)
            nnz, rr = divmod(-aa * nx - bb * ny, cc)
            assert not r and not rr
            assert c * (x * nz - z * nx) == -b * g * J
            assert c * (y * nz - z * ny) == a * g * J
            assert c * cc * (z * nnz - zz * nz) == delta * g * J
            displacement = (z * nnz - zz * nz) // gcd(z, zz)
            inherited = stock & other
            new = {
                q
                for q in SMALL
                if gcd(q, S * x * y * z * zz * a * b * c * aa * bb * cc) == 1
                and delta % q == 0
            }
            assert inherited.isdisjoint(new)
            assert displacement % prod(inherited | new) == 0
            pairs["all"] += 1
            pairs["same"] += p == pp
            pairs["new"] += bool(new)
            pairs["old"] += bool(inherited)
            pairs["both"] += bool(inherited and new)


def test_cauchy():
    checked = 0
    for q in SMALL:
        for values in product(range(1, 8), repeat=4):
            rows = [
                (a, i + 1, 2 * i + 1)
                for i, a in enumerate(values)
                if gcd(a * (i + 1), q) == 1
            ]
            weight = sum(w for _, _, w in rows)
            collisions = sum(
                w * v
                for a, b, w in rows
                for c, d, v in rows
                if (a * d - b * c) % q == 0
            )
            assert collisions * q >= weight**2
            checked += 1
    return checked


def test_exponential():
    totals = []
    for n in range(1, len(SMALL) + 1):
        primes = SMALL[:n]
        period = prod(primes)
        lhs = sum(
            Fraction(7, 5) ** sum(k % p == 0 for p in primes) for k in range(period)
        )
        rhs = period * prod(1 + Fraction(2, 5 * p) for p in primes)
        assert lhs == rhs
        totals.append(str(lhs))
    # log(7/5) >= (7/5-1) - (7/5-1)^2/2 + ... through the fourth term
    lower = sum((-1) ** (k - 1) * Fraction(2, 5) ** k / k for k in range(1, 5))
    assert Fraction(7, 5) * lower - Fraction(2, 5) > Fraction(1, 20)
    assert Fraction(100000, 200) > 16 + 4
    return totals


signs, pairs = Counter(), Counter()
for x, y in [
    (5, 3),
    (10, 6),
    (21, 14),
    (22, 10),
    (25, 15),
    (36, 28),
    (42, 30),
    (48, 24),
]:
    test_states(x, y, signs, pairs)
assert min(signs.values()) and 0 < pairs["same"] < pairs["all"] and pairs["both"]
print(
    "Input tests, used, negative, nontrivial lift",
    *[signs[k] for k in ("inputs", "used", "negative", "lift")],
)
print(
    "Pairs, equal prime, new, inherited, both",
    *[pairs[k] for k in ("all", "same", "new", "old", "both")],
)
print("Weighted Cauchy tests", test_cauchy())
print("Exponential moments", *test_exponential())
