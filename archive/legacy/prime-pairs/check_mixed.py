"""Finite identities for the common-cofactor theorem, with assertions on."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, pairwise, product
from math import gcd, lcm
from random import Random


def check_eliminations():
    rng = Random(87631)
    counts = Counter()
    for _ in range(1800):
        x = rng.choice((7, 11, 13, 16, 25, 36, 65))
        y = rng.randrange(1, 5 * x)
        p = rng.choice((17, 19, 23, 29))
        primes = (31, 37, 41, 43, 47)
        rows = []
        pure = rng.choice((True, False))
        cofactors = [s for s in range(1, 12) if gcd(s, x) == 1]
        for j in range(4):
            t = rng.randrange(1, 12)
            q = rng.choice(primes) if pure else primes[j]
            s = 1 if pure else rng.choice(cofactors)
            z = (q * t * y * pow(p * s, -1, x)) % x + rng.randrange(1, 6) * x
            a = (p * s * z - q * t * y) // x
            assert a * x + q * t * y == p * s * z
            rows.append((q, t, s, z, a))

        total = lcm(*(row[1] for row in rows))
        left = total * y * pow(p, -1, x) % x
        previous = 1
        for i, (q, t, s, z, a) in enumerate(rows):
            earlier = gcd(t, previous)
            assert all(earlier % gcd(t, row[1]) == 0 for row in rows[:i])
            previous *= t // earlier
            other = lcm(*(row[1] // gcd(row[1], t) for row in rows))
            assert other * t == total
            right = other * s * z * pow(q, -1, x) % x
            assert left == right
            distance = Fraction(total * y, p) - Fraction(other * s * z, q)
            assert distance == Fraction(-other * a * x, p * q)
            assert abs(distance) / Fraction(total * x, p) == Fraction(abs(a), q * t)
            counts["cell"] += 1
            counts["prefix"] += earlier > 1
        assert previous == total

        for r1, r2 in combinations(rows, 2):
            q, t, s, z, a = r1
            r, u, d, w, b = r2
            f = gcd(q * t, r * u)
            assert f == gcd(t, u) * gcd(q, r)
            m, n = (q * t) // f, (r * u) // f
            assert (a * n - b * m) % p == 0
            assert (a * n - b * m) // p * x - n * s * z + m * d * w == 0
            counts["equal" if q == r else "distinct"] += 1
    return counts


def check_spacing():
    counts = Counter()
    for x, width in product((7, 16, 25, 39), (Fraction(1, 3), 1, 5)):
        cells = defaultdict(list)
        for y, p, t in product(range(1, 2 * x + 2), (17, 19, 23, 29), range(1, 6)):
            residue = t * y * pow(p, -1, x) % x
            index = Fraction(t * y, p) // (width * x)
            cells[residue, index].append((y, p, t))
        pairs = defaultdict(set)
        for cell in cells.values():
            for (y, p, t), (z, q, u) in combinations(cell, 2):
                if p == q or gcd(t, u) != 1:
                    continue
                b, c = t * q, u * p
                assert gcd(b, c) == 1
                assert (b * y - c * z) % x == 0
                assert abs(b * y - c * z) < width * x * p * q
                pairs[y, z].add((b, c))
                counts["path"] += 1
        for (y, z), options in pairs.items():
            for (b, c), (e, f) in pairwise(
                sorted(options, key=lambda pair: Fraction(*pair))
            ):
                assert (b * f - e * c) % (x // gcd(x, z)) == 0
                assert abs(Fraction(b, c) - Fraction(e, f)) >= Fraction(
                    x, gcd(x, z) * c * f
                )
                counts["spacing"] += 1
    return counts


def check_thresholds():
    count = 0
    for scale in (13, 26, 37, 68):
        for mu in range(5 * scale // 2 + 1, 3 * scale + 1):
            for pi in range(scale // 2 + 1, scale + 1):
                for size in range(scale - pi + 1):
                    for gain in range((scale + 1) // 2):
                        u = pi + size + gain
                        assert u < mu - scale
                        allowed = u <= scale + max(0, 2 * u - mu)
                        assert allowed == (u <= scale)
                        count += 1
    return count


def check_greedy():
    rng = Random(9771)
    count = 0
    for _ in range(150):
        weights = {i: rng.randrange(1, 50) for i in range(1, 16)}
        threshold = rng.randrange(3, 51)
        slack = rng.randrange(2, 4)
        uncovered = min(
            sum(w for t, w in weights.items() if t // gcd(t, d) > slack)
            for d in range(1, threshold + 1)
        )
        mass = Counter({1: 1})
        steps = 0
        while slack**steps <= threshold:
            next_mass = Counter()
            for d, value in mass.items():
                for t, w in weights.items():
                    if d > threshold or t // gcd(t, d) > slack:
                        next_mass[lcm(t, d)] += value * w
            steps += 1
            mass = next_mass
            assert sum(mass.values()) >= uncovered**steps
        assert all(d > threshold for d in mass)
        count += uncovered > 0
    return count


if __name__ == "__main__":
    assert __debug__
    print("Mixed eliminations", dict(sorted(check_eliminations().items())))
    print("Cell paths", dict(sorted(check_spacing().items())))
    print("Thresholds", check_thresholds())
    print("Greedy examples", check_greedy())
