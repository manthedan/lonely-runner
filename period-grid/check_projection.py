"""Finite rational replays of the exposure, center laws and frequency restrictions."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def cut(p, b):
    k = 1
    while p**k < (2 * b) ** 4:
        k += 1
    return k


def energy_by_order(vals):
    s = len(vals)
    ans = {}
    for d in divisors(s):
        avg = Fraction(sum(sum(vals[j::d]) ** 2 for j in range(d)) * d, s * s)
        ans[d] = avg - sum(ans[k] for k in ans if d % k == 0)
        assert ans[d] >= 0
    assert sum(ans.values()) == Fraction(sum(x * x for x in vals), s)
    return ans


def projection():
    configs = tests = spectra = 0
    for s, primes in [(72, [2, 3]), (385, [5, 7, 11]), (1260, [2, 3, 5, 7])]:
        for B in [1, 2, 4, 7, 15]:
            weights = Counter()
            for exps in product(*(range(cut(p, B)) for p in primes)):
                D = gcd(s, prod(p**e for p, e in zip(primes, exps, strict=True)))
                weights[D] += 1
                configs += 1
            n = sum(weights.values())
            for q in divisors(s):
                if q <= B:
                    assert 4 * sum(w for d, w in weights.items() if d % q == 0) >= 3 * n
                    tests += 1
            for seed in range(1, 8):
                vals = [
                    int((r * r + 3 * r + 1) % 17 < seed or gcd(s, r + seed) > 19)
                    for r in range(s)
                ]
                energy = energy_by_order(vals)
                lhs = sum(e for q, e in energy.items() if 1 < q <= B)
                total = 0
                for d, w in weights.items():
                    direct = Fraction(
                        sum(sum(vals[i::d]) ** 2 for i in range(d)) * d
                        - sum(vals) ** 2,
                        s * s,
                    )
                    total += direct * w
                    assert direct == sum(
                        e for q, e in energy.items() if 1 < q and d % q == 0
                    )
                    spectra += 1
                assert 3 * n * lhs <= 4 * total
    print(
        "Exposure configurations",
        configs,
        "low-order tests",
        tests,
        "variance identities",
        spectra,
    )


def fibers():
    tests = congruences = 0
    for U in range(1, 51):
        for v in range(1, 81):
            A, d = v // gcd(v, U), U // gcd(v, U)
            laws = {}
            for j in range(A):
                q = A // gcd(j, A)
                law = Counter()
                for y in range(U):
                    if (A * y + j) % d:
                        continue
                    n = (A * y + j) // d
                    assert (q * y + j // gcd(j, A)) % d == 0
                    law[gcd(n, v)] += 1
                    congruences += 1
                assert sum(law.values()) == U // d
                assert laws.setdefault(q, law) == law
                tests += 1
    print("Lifted centers", tests, "congruences", congruences)


def frame():
    tests = 0
    for B in range(1, 28):
        frequencies = [
            Fraction(c, d) for d in range(1, B + 1) for c in range(d) if gcd(c, d) == 1
        ]
        for p in (2, 3, 5, 7, 11, 13, 17, 19):
            for j in range(1, 7):
                a = p**j
                low = [r for r in frequencies if r.denominator % (p ** ((j + 1) // 2))]
                classes = Counter(a * r % 1 for r in low)
                assert max(classes.values()) <= p ** ((j - 1) // 2)
                tests += len(low)
    print("Frequency restrictions", tests)


if __name__ == "__main__":
    projection()
    fibers()
    frame()
