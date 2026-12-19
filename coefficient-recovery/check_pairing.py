"""Auxiliary-prime identity and parameter checks for coefficient recovery."""

from collections import Counter
from itertools import product
from math import gcd

assert __debug__


def exponents():
    count = 0
    for width in range(2, 101):
        for numer, extra in product(range(1, width + 1), repeat=2):
            # Units of 1/(2*width). Take tau halfway between the endpoints
            # max(0, j*g - (mu-1)) and j*g - 1.
            g, one, mu = 2 * numer, 2 * width, 4 * width + 2 * extra
            j = one // g + 1
            upper = j * g - one
            lower = max(0, j * g - mu + one)
            tau = (upper + lower) // 2
            a = j * g - tau
            assert j >= 2 and 0 < tau < g and one < a < mu - one
            assert a > one + max(0, 2 * a - mu)
            count += 1
    print("strict path gains", count)


def pairing():
    edges = paired = primes = settings = 0
    for x, y, d, b in product(
        (11, 13, 17, 19, 23), (4, 6, 7, 9, 10), range(1, 11), (3, 5)
    ):
        if gcd(d, x) > 1:
            continue
        data = []
        for a in range(-90, 0):
            residue, rem = divmod(-a * x - b * y, d)
            if rem or residue <= 0:
                continue
            s = 1 + a % 7
            while residue % s:
                s -= 1
            z = residue // s
            assert a * x + b * y + d * s * z == 0
            data.append((a, s, z, 1 + z % 6))
        if not data:
            continue
        settings += 1
        edges += len(data)
        assert len({a % d for a, *_ in data}) == 1
        total = sum(e[-1] for e in data)
        divisibility = Counter()
        for first, second in product(data, repeat=2):
            a1, h, z, w1 = first
            a2, s, u, w2 = second
            k, rem = divmod(a1 - a2, d)
            assert rem == 0 and k * x + h * z == s * u
            paired += 1
            for p in (2, 3, 5, 7, 11):
                if k % p == 0:
                    divisibility[p] += d * w1 * w2
        for p in (2, 3, 5, 7, 11):
            mass = Counter()
            for a, _, _, w in data:
                mass[a % (d * p)] += w
            assert len(mass) <= p
            assert divisibility[p] == d * sum(w * w for w in mass.values())
            assert p * divisibility[p] >= d * total**2
            primes += 1
    print("settings", settings, "edges", edges, "ordered pairs", paired)
    print("prime residue comparisons", primes)


if __name__ == "__main__":
    pairing()
    exponents()
