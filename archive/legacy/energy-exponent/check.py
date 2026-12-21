"""Exact checks of finite steps in the two new estimates."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import ceil, gcd, prod
from random import Random


def translations():
    rng = Random(1441)
    trials = 6000
    lost = exact = 0
    for _ in range(trials):
        j = rng.randint(1, 10)
        x, y, c, a = [[rng.randint(1, 80) for _ in range(j)] for _ in range(4)]
        frac = [Fraction(ai, ci) % 1 for ai, ci in zip(a, c)]
        d = [q.denominator for q in frac]
        u = u0 = Fraction(17, 203)
        cap = z = xp = yp = 1
        for i in range(j):
            # x u - y u' = alpha (mod one).
            u2 = ((x[i] * u - frac[i] + rng.randrange(y[i])) / y[i]) % 1
            assert (x[i] * u - y[i] * u2 - frac[i]) % 1 == 0
            cap *= gcd(c[i] * x[i], z) * gcd(y[i], x[i] * z)
            z *= c[i] * x[i] * y[i]
            xp *= x[i]
            yp *= y[i]
            assert gcd(xp, yp) <= cap
            u = u2
        coeff = [prod(y[:i]) * prod(x[i + 1 :]) for i in range(j)]
        translation = sum(m * q for m, q in zip(coeff, frac)) % 1
        assert (xp * u0 - yp * u - translation) % 1 == 0
        total = prod(d)
        numer = total * translation
        assert numer.denominator == 1
        numer = int(numer)
        cost = prod(gcd(di, m * (total // di)) for m, di in zip(coeff, d))
        assert gcd(total, numer) <= cost
        for di, m, q in zip(d, coeff, frac):
            assert gcd(numer, di) == gcd(di, m * (total // di))
            assert (numer - q.numerator * m * (total // di)) % di == 0
        lost += gcd(total, numer) > 1
        exact += cost == 1
    print(f"{trials} translations, {lost} with cancellation, {exact} exact recoveries")


def inverse_branches():
    rng = Random(8154)
    total = 0
    for _ in range(900):
        u0 = Fraction(41, 97)
        visits = Counter([u0])
        bound = wp = 1
        for _ in range(rng.randint(1, 5)):
            x, y = rng.randint(1, 8), rng.randint(1, 5)
            alpha = Fraction(rng.randint(0, 10), rng.randint(1, 11))
            next_visits = Counter()
            for u, count in visits.items():
                for i in range(y):
                    next_visits[((x * u - alpha + i) / y) % 1] += count
            bound *= gcd(x, wp)
            wp *= y
            assert sum(next_visits.values()) == wp
            assert max(next_visits.values()) <= bound
            assert len({(wp * w) % 1 for w in next_visits}) == 1
            visits = next_visits
            total += 1
    print(f"{total} inverse-branch iterations")


def path_length():
    total = 0
    for i in range(1, 101):
        nu = Fraction(i, 100)
        epsilon = nu**3 / 10**8
        for k in range(101):
            w = Fraction(k, 100)
            j = ceil(16 / (w + nu / 2))
            assert j <= 33 / nu and j * w <= 17
            assert j * (w + nu) - 24 * j * j * epsilon > 13
            total += 1
    print(f"{total} path-length comparisons")


def projection_exponents():
    # All exponents multiplied by a common factor.
    count = equality = 0
    for p, l, xi, y, v, e, f, beta in product(
        range(1, 5), range(1, 6), range(5), *(range(3) for _ in range(5))
    ):
        if p + e > l or p < e + y + v:
            continue
        u = xi + e + y
        delta = xi - y - 2 * v
        assert u - delta == e + 2 * y + 2 * v
        for t in range(-4, 18):
            sigma = 3 * p + t - l - u
            # Both inequalities for 2C from the operator estimates.
            low = 4 * (p + f) + 3 * (t - delta)
            high = 6 * sigma - 8 * (p + f)
            if low > high:
                continue
            count += 1
            assert low >= 2 * (3 * l - p + 3 * (u - delta) + 8 * f)
            # Add the angular and physical lower bounds when C >= 3l.
            assert sigma - t + delta + beta < -l + 4 * p + 2 * beta
            # For C < 3l the path inequality also gives the following cap.
            cap = 2 * (3 * l - p - (u - delta) - beta)
            if low <= cap:
                assert low == cap == high
                assert v == y == e == f == beta == 0
                assert t == 2 * (l - p) + xi
                assert sigma == l + p and low == 6 * l - 2 * p
                if p == l and 2 * xi <= t:
                    assert t == xi == 0
                equality += 1
    assert count and equality
    print(f"{count} projected comparisons including {equality} equalities")


def mixed():
    count = 0
    for a, b, x, y, z in product(
        range(-5, 9), range(-5, 9), range(9), range(9), range(15)
    ):
        # a,b = log h, log h'; x,y = log Q, log Q'; z = log U.
        offset = y + a - x - b
        extra = min(0, offset - z) - y
        assert extra + z - a <= -b - x
        assert 4 * extra + 2 * z - 3 * a <= -2 * b - a
        count += 1
    for s in range(-6, 49):
        # kappa is 48 units, s = log y_*.
        mass = min(0, -s, Fraction(-48 - s, 4))
        assert 3 * s + 4 * mass <= -6
        for t in range(-15, 50):
            assert min(-2 * t, 8 * mass + t) <= 8 * mass * Fraction(2, 3)
    print(f"{count} mixed-square coefficient comparisons")


if __name__ == "__main__":
    translations()
    inverse_branches()
    path_length()
    projection_exponents()
    mixed()
