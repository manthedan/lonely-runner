"""Check the weighted counting identities and a finite block example."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random


def ratio_loads():
    rng = Random(27041)
    cases = n_positive = 0
    for h in range(1, 9):
        for _ in range(6):
            xset, yset, zset = (
                rng.sample(range(1, 16), rng.randint(3, 8)) for _ in range(3)
            )
            for sa, sb, sc in product((-1, 1), repeat=3):
                direct = Counter()
                for a, b in product(range(1, h + 1), repeat=2):
                    for x, y in product(xset, yset):
                        ans = -sc * (sa * a * x + sb * b * y)
                        if ans <= 0:
                            continue
                        for z in zset:
                            if ans <= h * z and ans % z == 0:
                                direct[Fraction(sa * a, sb * b)] += 1
                # Constant term of sum_d W(d theta) times the target sum.
                targets = Counter(-sc * c * z for c in range(1, h + 1) for z in zset)
                recovered = Counter()
                for p, q in product(range(1, h + 1), repeat=2):
                    if gcd(p, q) > 1:
                        continue
                    terms = Counter(
                        sa * p * x + sb * q * y for x, y in product(xset, yset)
                    )
                    terms.pop(0, None)
                    for d in range(1, h // max(p, q) + 1):
                        recovered[Fraction(sa * p, sb * q)] += sum(
                            value * targets[d * freq] for freq, value in terms.items()
                        )
                assert direct == recovered
                cases += 1
                n_positive += sum(direct.values())
    print(f"{cases} signed ratio tests, {n_positive} equations")


def progressions():
    rng = Random(4331)
    tests = 0
    for h in range(2, 25):
        length = 1000 * h**4
        base = 10 * length * h**3
        marks = [sum((i * base) ** j for j in range(4)) for i in range(1, h + 1)]
        assert all(mark < base**4 for mark in marks)
        for _ in range(500):
            a, b, c = (rng.randint(h // 2 + 1, h) for _ in range(3))
            if gcd(a, c) > 1:
                continue
            y = rng.randint(length // 10, length // 5)
            x0 = (-b * y * pow(a, -1, c)) % c
            x = length // 10 + (x0 - length // 10) % c
            z, remainder = divmod(a * x + b * y, c)
            assert remainder == 0 and 1 <= z <= length
            if gcd(x, y) <= length // (100 * h**2):
                assert x // gcd(gcd(x, y), z) > 2 * h**2
            tests += 1
    print(f"{tests} block equations and primitive-height tests")


def block_energy():
    tests = 0
    for h, length in product(range(1, 9), range(1, 17)):
        base = 10 * length * h**3
        marks = [sum((i * base) ** j for j in range(4)) for i in range(1, h + 1)]
        speeds = {q * x for q in marks for x in range(1, length + 1)}
        assert len(speeds) == h * length
        sums = Counter(x + y for x, y in product(speeds, repeat=2))
        single = (2 * length**3 + length) // 3
        mixed = 2 * h * (h - 1) * length**2
        assert sum(n**2 for n in sums.values()) == h * single + mixed
        tests += 1
    print(f"{tests} exact block energies")


def energy():
    # Polynomial weights on the multipliers, including signed coefficients.
    rng = Random(1729)
    tests = 0
    for _ in range(200):
        speeds = rng.sample(range(1, 110), rng.randint(5, 15))
        alpha = {n: rng.choice((-2, -1, 1, 2)) for n in rng.sample(range(1, 9), 4)}
        f = Counter()
        for a, weight in alpha.items():
            for v in speeds:
                f[a * v] += weight
        convol = Counter()
        diff = Counter()
        for x, y in product(f, repeat=2):
            convol[x + y] += f[x] * f[y]
            diff[x - y] += f[x] * f[y]
        assert sum(t * t for t in convol.values()) == sum(t * t for t in diff.values())
        centered = Counter(
            a * (x - y) for a in alpha for x, y in product(speeds, repeat=2) if x != y
        )
        assert centered[0] == 0
        mass = sum(weight**2 for weight in alpha.values())
        assert sum(t * t for t in convol.values()) <= (
            2 * len(alpha) * len(speeds) * mass * sum(t * t for t in f.values())
            + 4 * mass**2 * sum(t * t for t in centered.values())
        )
        tests += 1
    print(f"{tests} weighted energy identities")


if __name__ == "__main__":
    ratio_loads()
    progressions()
    block_energy()
    energy()
