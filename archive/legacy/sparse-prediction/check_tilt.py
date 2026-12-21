"""Exact normalized jump products and their large-atom domination in cover.md."""

from fractions import Fraction as F
from itertools import product
from math import ceil


def branches(law, cutoff, r):
    n = len(law)
    total = dominated = mass = tilted_mass = 0
    paths = qualifying = 0
    for bits in product((0, 1), repeat=n):
        chance = U = large = F(1)
        H = integral = F()
        for j, x in enumerate(bits):
            a = law[j](bits[:j])
            chance *= a if x else 1 - a
            if not chance:
                break
            H += a
            if H <= cutoff and F(1, 2) < a < 1:
                large *= 1 + F(1 - x) / (1 - a)
            if H <= cutoff and a <= r and a < 1:
                integral += U * (x - a) / (1 - a)
                U *= (1 - x) / (1 - a)
            assert U == 1 - integral and U >= 0
        if not chance:
            continue
        paths += 1
        assert U <= 4 ** ceil(cutoff) * large
        if H <= cutoff and U:
            for j, x in enumerate(bits):
                a = law[j](bits[:j])
                if x:
                    assert a > r or a == 1
            qualifying += 1
        total += chance * U
        dominated += chance * large
        mass += chance * H
        tilted_mass += chance * U * H
    assert total == 1
    assert dominated <= 2 ** ceil(2 * cutoff)
    return paths, qualifying, mass, tilted_mass


def verify():
    choices = (F(), F(1, 4), F(1, 2), F(2, 3), F(4, 5), F(9, 10), F(1))

    def step(a, b):
        return lambda bits: choices[(a + b * sum(bits)) % len(choices)]

    checked = paths = qualifying = fixed = 0
    for seed, slope in product(range(7), (0, 1, 3)):
        law = [step(seed + 2 * j, slope) for j in range(5)]
        for cutoff, r in product(
            (F(1, 3), F(1), F(8, 5), F(2), F(5)), (F(1, 4), F(1, 2), F(4, 5), F(1))
        ):
            n, q, m, m_tilt = branches(law, cutoff, r)
            if slope == 0:
                assert m == m_tilt
                fixed += 1
            paths += n
            qualifying += q
            checked += 1
    print(
        f"{checked} jump laws and cutoffs, {paths} positive paths, {qualifying} surviving within the cutoff"
    )
    print(f"{fixed} fixed compensator masses preserved")


if __name__ == "__main__":
    verify()
