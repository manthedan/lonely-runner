"""Finite checks for the truncated divisor majorants and split elections."""

from functools import cache
from itertools import product
from math import gcd, lcm


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def tau(n):
    return len(divisors(n))


def check_truncation():
    cases = 0
    for v in range(1, 73):
        ds = divisors(v)
        if len(ds) > 8:
            continue
        for mask in product((0, 1), repeat=len(ds)):
            coeff = {}
            for d, value in zip(ds, mask, strict=True):
                coeff[d] = value - sum(coeff[t] for t in divisors(d) if t != d)
                assert abs(coeff[d]) <= tau(d)
            for T in (1, 2, 3, 4, 6, 8, 9, 16, 29):
                for n, value in zip(ds, mask, strict=True):
                    small = [d for d in divisors(n) if d <= T]
                    truncated = sum(coeff[d] for d in small)
                    upper = 1 + sum(tau(d) for d in small)
                    medium = upper * sum(d * d > T for d in small)
                    large = upper * sum(d * d > T and tau(d) == 2 for d in divisors(n))
                    assert abs(truncated) <= upper
                    assert abs(value - truncated) <= medium + large
                    cases += 1
    print("mask, modulus and cutoff cases", cases)


def check_moduli():
    cases = 0
    for v in range(1, 513):
        for T in (2, 3, 4, 5, 9, 12, 24, 36, 72):
            coeff = {}
            for d in divisors(v):
                for f in divisors(v):
                    if d <= T and f <= T < f * f:
                        h = lcm(d, f)
                        coeff[h] = coeff.get(h, 0) + tau(d) + (d == 1)
            for h, val in coeff.items():
                assert T < h * h and h <= T * T
                assert 0 < val <= 2 * tau(h) ** 3
                cases += 1
    print("positive error coefficients", cases)


def check_elections():
    # 1,2 core, 3,4 extensions, 0 exterior, 5 deleted. Use units 2/N.
    speeds = (2, 3, 4, 6, 9, 12)
    period = lcm(*speeds)
    lengths = {v: period // v for v in speeds}
    centers = tuple(
        tuple(v for v in speeds if n % lengths[v] == 0) for n in range(period)
    )
    cases = 0
    changes = 0
    for pattern in product(range(6), repeat=len(speeds)):
        label = dict(zip(speeds, pattern, strict=True))
        group = {v: (label[v] - 2 if label[v] in (3, 4) else label[v]) for v in speeds}
        original = split = difference = 0
        for at_center in centers:
            if not at_center:
                continue
            winner = at_center[0]
            if label[winner] not in (1, 2):
                original += lengths[winner]
            for g in range(3):
                winners = [v for v in at_center if group[v] == g]
                if not winners or label[winners[0]] in (1, 2):
                    continue
                split += lengths[winners[0]]
                core = next((lengths[v] for v in winners if label[v] in (1, 2)), 0)
                difference += lengths[winners[0]] - core
        error = period * pattern.count(5)
        for v, w in product(speeds, repeat=2):
            if v < w and group[v] != group[w] and 5 not in (group[v], group[w]):
                error += gcd(v, w) * lengths[w]
        assert difference <= split <= original + error
        changes += split > original
        cases += 1
    print("split elections", cases, "with increased cost", changes)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_truncation()
    check_moduli()
    check_elections()
