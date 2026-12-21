"""Direct inclusion-exclusion and denominator checks for the band sieve."""

from fractions import Fraction
from itertools import combinations, product
from math import prod


def decision(pattern):
    return int(
        (0, 0) not in pattern
        and not {(1, 1), (2, 0)}.issubset(pattern)
        and not {(0, 1), (3, 0)}.issubset(pattern)
        and not {(1, 0), (2, 1), (4, 0)}.issubset(pattern)
    )


def subsets(s):
    return (part for r in range(len(s) + 1) for part in combinations(s, r))


def coefficient(s):
    return sum((-1) ** (len(s) - len(r)) * decision(r) for r in subsets(s))


def counts(s):
    return [sum(i in ids for i, _ in s) for ids in ((0, 1, 2), (3, 4))]


def check():
    primes = (17, 13, 11, 7, 5)
    states = 0
    agreements = 0
    moduli = 0
    cases = {}
    for active in product([-1, 0, 1], repeat=len(primes)):
        s = tuple((i, r) for i, r in enumerate(active) if r >= 0)
        cases[s] = coefficient(s)
        assert abs(cases[s]) <= 2 ** len(s)
    n = prod(primes)
    for level in range(4):
        limits = (level, level + 1)
        selected = {
            s: v
            for s, v in cases.items()
            if all(x <= l for x, l in zip(counts(s), limits, strict=True))
        }
        for s in selected:
            assert prod(primes[i] for i, _ in s) <= 64 ** (2 * level + 2)
            moduli += 1
        mean = Fraction(0)
        for s in cases:
            x = counts(s)
            total = sum(selected.get(t, 0) for t in subsets(s))
            overflow = sum(c for c, l in zip(x, limits, strict=True) if c > l)
            assert abs(total) <= 3**overflow

            states += 1
            if not overflow:
                agreements += 1
                assert total == decision(s)
            mult = prod(p - 2 for i, p in enumerate(primes) if i not in dict(s))
            mean += Fraction(mult * total, n)
        direct = sum(
            Fraction(x, prod(primes[i] for i, _ in s)) for s, x in selected.items()
        )
        assert mean == direct
    print(
        "Sieve states", states, "without overflow", agreements, "support bounds", moduli
    )


if __name__ == "__main__":
    check()
