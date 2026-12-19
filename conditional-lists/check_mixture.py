"""Exact factorial moment and conditional mixture calculations."""

from fractions import Fraction as F
from math import comb, factorial

degree = 7


def mul(a, b):
    return tuple(sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(degree + 1))


def exponential(rate):
    return tuple(F(rate**j, factorial(j)) for j in range(degree + 1))


def point(n):
    return tuple(F(comb(n, j)) for j in range(degree + 1))


def distribution(probs):
    return tuple(
        sum(p * point(i)[j] for i, p in enumerate(probs)) for j in range(degree + 1)
    )


def poisson_on(x, rate):
    return mul(x, exponential(rate))


# Formal coefficients around z=1. The two gates use the same common Poisson
# marks, and differ by a second Poisson class. Means are unconditional.
cases = 0
for first in range(4):
    for second in range(4):
        m = (first + 2 * second) * F(1, 3)
        for common in (F(0), F(1, 4), F(1, 3)):
            for extra in (F(0), F(1, 5), F(4, 7)):
                for observed in (first, second):
                    old = poisson_on(poisson_on(point(observed), common), extra)
                    new = poisson_on(point(observed), common)
                    assert poisson_on(old, -m - common - extra) == poisson_on(
                        new, -m - common
                    )
                    cases += 1
print("normalized generating function cases", cases, "through degree", degree)


def interval_pois(rate, n=25):
    # A rational enclosure of exp(-rate) by the alternating series.
    assert 0 <= rate <= 2 and n % 2
    coeff = [(-rate) ** j / F(factorial(j)) for j in range(n + 2)]
    lower = sum(coeff[:-1])
    upper = lower + coeff[-1]
    return (lower, upper)


def pois_weight_bounds(rate, upto):
    lower, upper = interval_pois(rate)
    return [
        (lower * rate**n / F(factorial(n)), upper * rate**n / F(factorial(n)))
        for n in range(upto + 1)
    ]


def convolution_bounds(probs, rate, upto):
    terms = pois_weight_bounds(rate, upto)
    return [
        tuple(
            sum(p * terms[n - i][j] for i, p in enumerate(probs) if i <= n)
            for j in range(2)
        )
        for n in range(upto + 1)
    ]


mixtures = 0
for zeroes in range(9):
    for ones in range(9 - zeroes):
        probs = tuple(F(k, 8) for k in (zeroes, ones, 8 - zeroes - ones))
        sigma = probs[1] + 2 * probs[2]
        for m in (F(1), F(3, 2), F(2)):
            if sigma > m:
                continue
            signal = distribution(probs)
            raw = poisson_on(signal, m - sigma)
            assert raw[1] == m
            assert poisson_on(raw, -m) == poisson_on(signal, -sigma)
            if sigma > 0:
                upper = pois_weight_bounds(m, 12)
                cond = convolution_bounds(probs, m - sigma, 12)
                overlap = sum(min(a[0], b[0]) for a, b in zip(upper, cond, strict=True))
                assert 1 - overlap <= 2 * sigma
                assert probs[0] * upper[0][1] <= cond[0][0]
            mixtures += 1
print("conditional mixture bounds", mixtures)
