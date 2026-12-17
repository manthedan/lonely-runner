"""Finite checks of the slope count and complementary pairings."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random


def check_exponents():
    counts = Counter()
    for unit in (11, 17, 26, 65):
        for h in range(unit):
            for f in range(h + 1):
                for a in range(h + 1, unit + 1):
                    k = (unit - f) // (a - f) + 1
                    lower = k * (a - f) + f
                    assert lower > unit >= lower - (a - f)
                    mu_max = unit + 2 * k * (h - f) - lower
                    assert mu_max <= 2 * unit + h - 3 * f
                    if 2 * h < unit or k >= 3:
                        assert 2 * mu_max <= 5 * unit
                    else:
                        assert k == 2
                        assert 2 * a == unit + 4 * h - 3 * f - mu_max
                    counts["crossing"] += 1

        if unit > 26:
            continue
        for alpha in range(3 * unit // 4 + 1, unit + 1):
            for mu in range(5 * unit // 2 + 1, 2 * alpha + unit + 1):
                limit = 2 * alpha + unit - mu
                for v, g in product(range(limit + 1), repeat=2):
                    if not limit < v + g < unit / 2:
                        continue
                    nu, pi = alpha - v, alpha - g
                    beta = pi + nu
                    assert 2 * min(pi, nu) > unit
                    assert unit < beta < mu - unit
                    for rho in range(v + g + 1):
                        assert rho < mu - 2 * unit
                        for r in range(v + 1):
                            for delta in range(v + g + 1):
                                h = v + g - delta
                                paired = h + delta - rho - alpha + nu + r
                                assert paired == g + r - rho
                                projected = -nu - r - alpha + rho
                                assert paired + projected == -beta
                                if paired >= 0:
                                    assert unit + max(0, 2 * beta - mu) + projected < 0
                                counts["pair"] += 1
    return counts


def check_walks():
    rng = Random(13649)
    counts = Counter()
    for _ in range(4000):
        x = rng.choice((7, 11, 16, 25, 35, 55, 71))
        size = rng.randrange(2, 11)
        units = [i for i in range(1, 26) if gcd(i, x) == 1]
        # Store the two sides of a vertex coordinate U/V times its speed.
        labels = [(rng.choice(units), rng.choice(units)) for _ in range(size + 1)]
        y = rng.choice(units)
        start = y
        p, q = 1, 1
        for j in range(size):
            a, b = rng.choice(units), rng.choice(units)
            u, v = labels[j]
            r, s = labels[j + 1]
            # A departing factor multiplies its own U and the arriving V.
            first, second = a * u * s, b * v * r
            z = (y * first * pow(second, -1, x)) % x + rng.randrange(6) * x
            assert (first * y - second * z) % x == 0
            p *= a
            q *= b
            y = z
        u, v = labels[0]
        r, s = labels[-1]
        assert (p * u * s * start - q * v * r * y) % x == 0
        counts["odd" if size % 2 else "even"] += 1
    return counts


def check_pairings():
    rng = Random(810291)
    counts = Counter()
    for _ in range(6000):
        x = rng.choice((7, 11, 16, 21, 25, 39, 55))
        q, p = rng.sample((17, 19, 23, 29, 31), 2)
        z = rng.randrange(1, 5 * x)
        units = [i for i in range(1, 17) if gcd(x, i) == 1]
        first = []
        for _ in range(2):
            t = rng.choice(units)
            s = rng.randrange(1, 15)
            y = p * s * z * pow(q * t, -1, x) % x + rng.randrange(1, 5) * x
            a = (p * s * z - q * t * y) // x
            assert a * x + q * t * y == p * s * z
            first.append((a, y, t, s))
        (a, y, t, s), (b, w, u, d) = first
        assert q * (t * d * y - u * s * w) == (b * s - a * d) * x
        common = gcd(t * d, u * s)
        left, right = (t * d) // common, (u * s) // common
        assert (left * y - right * w) % (x // gcd(x, common)) == 0
        assert Fraction(left, right) == Fraction(t * d, u * s)
        counts["cofactor"] += 1
        counts["nontrivial_gcd"] += common > 1

        # Second orientation, with common s and t and possible cross equalities.
        t = rng.randrange(1, 18)
        s = rng.choice(units)
        r, j = rng.sample((17, 19, 23, 29, 31), 2)
        if q == r or p == j:
            continue
        second = []
        for prime_b, prime_c in ((q, p), (r, j)):
            z = prime_b * t * y * pow(prime_c * s, -1, x) % x + rng.randrange(1, 5) * x
            a = (prime_c * s * z - prime_b * t * y) // x
            assert a * x + prime_b * t * y == prime_c * s * z
            second.append((a, z))
        (a, z), (b, w) = second
        assert (a * r - b * q) * x == s * (r * p * z - q * j * w)
        assert gcd(r * p, q * j) == 1
        counts["prime"] += 1
        counts["cross"] += q == j or r == p
    return counts


def check_loads():
    rng = Random(11173)
    count = 0
    for _ in range(50):
        graph = [
            (rng.randrange(20), rng.randrange(30), rng.randrange(1, 7))
            for _ in range(80)
        ]
        for side in (0, 1):
            parts = defaultdict(list)
            for edge in graph:
                parts[edge[side]].append(edge)
            mass = sum(w for _, _, w in graph)
            total = Fraction()
            for members in parts.values():
                m = sum(w for _, _, w in members)
                total += sum(
                    Fraction(i[-1] * j[-1], m) for i, j in product(members, repeat=2)
                )
                count += len(members) ** 2
            assert total == mass
    return count


if __name__ == "__main__":
    assert __debug__
    print("Exponents", dict(sorted(check_exponents().items())))
    print("Walks", dict(sorted(check_walks().items())))
    print("Eliminations", dict(sorted(check_pairings().items())))
    print("Normalized pairings", check_loads())
