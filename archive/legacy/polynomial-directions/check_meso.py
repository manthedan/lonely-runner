"""Exact finite checks for the additional points in a surrounding cell."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions to run these checks.")


def difference(a, b):
    return (a[0] - b[0], a[1] - b[1])


def step(a, b):
    return gcd(*difference(a, b))


def determinant(a, b):
    return a[0] * b[1] - a[1] * b[0]


@lru_cache(None)
def num_divisors(t):
    assert t > 0
    return sum(t % d == 0 for d in range(1, t + 1))


def check_translates():
    points = pairs = shifts = 0
    for degree in range(2, 7):
        for n in range(2, 13):
            # The difference with first coordinate h != 0 has second
            # coordinate (x+h)^degree - x^degree, of degree degree-1.
            graph = {(x, x**degree) for x in range(-n, n + 1)}
            counts = Counter(difference(p, q) for p in graph for q in graph if p != q)
            assert all(h != 0 for h, k in counts)
            assert max(counts.values()) <= degree - 1
            assert (degree - 1) * len(counts) >= len(graph) * (len(graph) - 1)
            points += len(graph)
            pairs += sum(counts.values())
            shifts += len(counts)
    print("curve points, ordered pairs, nonzero translates", points, pairs, shifts)


def check_steps():
    n_edges = n_off = n_rare = certs = 0
    for w in product(range(-3, 4), repeat=2):
        if gcd(*w) != 1:
            continue
        for spacing in (1, 2, 5):
            line = [
                (7 + i * spacing * w[0], -4 + i * spacing * w[1]) for i in range(-6, 7)
            ]
            others = [
                (7 + x, -4 + y)
                for x, y in product(range(-6, 7), repeat=2)
                if determinant((x, y), w)
            ]
            edges = [(x, z, step(x, z)) for x, z in product(line, others)]
            n_edges += len(edges)
            for x, z, t in edges:
                fixed = determinant(difference(z, line[0]), w)
                assert fixed != 0 and fixed % t == 0

            # For each first point, keep only labels used fewer than a
            # given number of times. For each second point, the labels
            # below a second threshold are charged to divisors of 'fixed'.
            first_count = Counter((x, t) for x, z, t in edges)
            budget = sum(num_divisors(step(p, q)) for p, q in combinations(line, 2))
            other_budget = sum(
                num_divisors(step(p, q)) for p, q in combinations(others, 2)
            )
            for cutoff, second in ((3, 2), (8, 3), (17, 4), (31, 5)):
                rare = [(x, z, t) for x, z, t in edges if first_count[x, t] < cutoff]
                second_count = Counter((z, t) for x, z, t in rare)
                popular = {t for (z, t), n in second_count.items() if n >= second}
                discarded = sum(n for n in second_count.values() if n < second)
                allowance = (second - 1) * sum(
                    num_divisors(abs(determinant(difference(z, line[0]), w)))
                    for z in others
                )
                assert discarded <= allowance

                # Distinct first endpoints equal modulo t charge the
                # divisor count of their nonzero coordinate gcd.
                assert len(popular) * second * (second - 1) <= 2 * budget
                assert len(rare) <= discarded + len(line) * len(popular) * (cutoff - 1)
                nonrare = {t for (x, t), n in first_count.items() if n >= cutoff}
                assert len(nonrare) * cutoff * (cutoff - 1) <= 2 * other_budget
                certs += 1
                n_off += discarded
                n_rare += len(rare)
    print(
        "edges, rare instances, removed instances, checks",
        n_edges,
        n_rare,
        n_off,
        certs,
    )


def check_heights():
    cases = surviving = 0
    # All exponents in units of 1/10000. Test values to either side
    # of every discontinuity alpha=C/k for 1 <= k <= 300.
    for C in (1, 2, 5, 13, 41):
        for den in range(1, 301):
            for numerator in (10000 * C - 1, 10000 * C, 10000 * C + 1):
                alpha = Fraction(numerator, den)
                k = int((10000 * C) // alpha) + 1
                assert (k - 1) * alpha <= 10000 * C < k * alpha
                for beta in (1, 2, 4, 8, 12, 15, 19, 21):
                    for delta in (1, beta):
                        cases += 1
                        if k * (beta + delta) < 10000:
                            continue
                        surviving += 1
                        assert alpha <= 4 * C * beta
    assert 0 < surviving < cases

    dilations = 0
    for n, p, q in product(range(1, 13), range(-8, 9), range(1, 9)):
        if not p or gcd(p, q) != 1 or max(abs(p), q) == 1:
            continue
        a = max(abs(p), q)
        k = 1
        while a**k <= n:
            k += 1
        ratio = Fraction(p, q) ** k
        assert max(abs(ratio.numerator), ratio.denominator) == a**k
        values = {q**k * i - p**k * j for i, j in product(range(n + 1), repeat=2)}
        assert len(values) == (n + 1) ** 2
        dilations += 1
    print(
        "exponent tests, surviving cases, injective dilations",
        cases,
        surviving,
        dilations,
    )


if __name__ == "__main__":
    check_translates()
    check_steps()
    check_heights()
