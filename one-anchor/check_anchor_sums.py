"""Checks of the unweighted projection, prime collisions and cutoff inequalities."""

from collections import Counter
from itertools import product
from math import gcd
from random import Random

MODULI = (1, 4, 6, 9, 10, 15, 24, 35, 64, 81, 100, 210)
PRIMES = (11, 13, 17, 19, 23, 29, 31, 37)


def unweighted_projection():
    """Keep one opposite factor fixed, including losses at composite moduli."""
    rng = Random(700130)
    checks = Counter()
    for X in MODULI:
        for _ in range(500):
            d = rng.choice([n for n in range(1, X + 1) if X % n == 0])
            m = X // d
            dz = rng.randrange(1, 37)
            g = gcd(dz, m)
            ey = g * rng.randrange(1, 23)
            cz = rng.choice(PRIMES)
            z = rng.randrange(1, 2 * X + 1)
            sign = rng.choice([-1, 1])
            dp = d * g
            reduced = m // g
            b1, b2 = rng.sample(PRIMES, 2)
            rows = []
            for by in (b1, b2):
                y = (
                    sign * (ey // g) * cz * z * pow((dz // g) * by, -1, reduced)
                ) % reduced
                y += rng.randrange(1, 4) * reduced
                error = dz * by * y - sign * ey * cz * z
                assert error % m == 0
                rows.append((y, error))
            (y1, err1), (y2, err2) = rows
            diff = b1 * y1 - b2 * y2
            assert err1 - err2 == dz * diff
            assert dp * diff % X == 0 and X == dp * reduced
            assert abs(diff) * dz <= abs(err1) + abs(err2)
            # At given first label and second coefficient, count the second
            # labels in the real window and the recovered residue class.
            bound = abs(diff)
            width = min(bound, 12 * b2 * reduced)
            middle = b1 * y1
            low = max(1, -((width - middle) // b2))
            high = (width + middle) // b2
            values = [
                y for y in range(low, high + 1) if (middle - b2 * y) % reduced == 0
            ]
            assert len(values) <= 1 + 2 * width // (b2 * reduced)
            if width == bound:
                assert y2 in values
            checks["projection"] += 1
            checks["lost_factor"] += g > 1
            checks["modulus_one"] += reduced == 1
            checks["multiple_lifts"] += len(values) > 1
    return dict(sorted(checks.items()))


def prime_pairs():
    """Test both branches of the second pairing with fixed s,t and signed b."""
    rng = Random(115021)
    counts = Counter()
    for X, collide in product(MODULI, [False, True]):
        for _ in range(400):
            p1, p2, q1, q2 = rng.sample(PRIMES, 4)
            if collide:
                q2 = q1
            elif rng.randrange(3) == 0:
                # Coincidence in a numerator can give a repeated factor.
                q2 = p1
            s = rng.randrange(1, 11)
            t = rng.choice([-1, 1]) * rng.randrange(1, 11)
            loss = gcd(s, X)
            m = X // loss
            y = loss * rng.randrange(1, 2 * X + 1)
            rows = []
            for p, q in ((p1, q1), (p2, q2)):
                z = -q * t * (y // loss) * pow(p * (s // loss), -1, m) % m + m
                a, rem = divmod(-q * t * y - p * s * z, X)
                assert rem == 0
                rows.append((a, z))
            (a1, z1), (a2, z2) = rows
            if collide:
                k, u, v = a1 - a2, p1, p2
            else:
                k, u, v = a1 * q2 - a2 * q1, q2 * p1, q1 * p2
            assert gcd(u, v) == 1
            assert k * X + s * (u * z1 - v * z2) == 0
            assert (u * z1 - v * z2) % m == 0
            counts["equal_q" if collide else "distinct_q"] += 1
            counts["repeated_factor"] += q2 == p1
            counts["nonunit_s"] += loss > 1
    return dict(sorted(counts.items()))


def exponents(m=60):
    counts = Counter()
    for mu in range(5 * m // 2 + 1, 3 * m + 1):
        for alpha in range((mu - m + 1) // 2, m + 1):
            L = 2 * alpha + m - mu
            for g, v in product(range(L + 1), repeat=2):
                pi, nu = alpha - g, alpha - v
                assert min(pi, nu) * 2 > m
                if g + v > L:
                    beta = pi + nu
                    assert m < beta < mu - m
                    assert beta > m + max(0, 2 * beta - mu)
                    assert min(pi, nu) * 2 < mu - m
                    counts["product_excluded"] += 1
                    continue
                assert pi + nu >= mu - m
                if g and (2 * nu < mu - m or nu + g > m):
                    continue
                if v and (2 * pi < mu - m or pi + v > m):
                    continue
                assert 3 * min(pi, nu) >= 2 * mu - 3 * m
                counts["uniform_bound"] += 1
                if 2 * pi < mu - m:
                    assert g > 0 and v == 0 and pi >= 2 * alpha - m
                    counts["below_half"] += 1
                counts["equality"] += 3 * min(pi, nu) == 2 * mu - 3 * m
    return dict(sorted(counts.items()))


if __name__ == "__main__":
    print("Unweighted record pairs", unweighted_projection())
    print("Prime collisions", prime_pairs())
    print("Prime bounds", exponents())
