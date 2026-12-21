"""Exact path, determinant and prime-power identities for the relative count."""

from collections import Counter
from fractions import Fraction
from itertools import pairwise
from math import gcd, lcm, prod
from random import Random

if not __debug__:
    raise RuntimeError("Use assertions")


def valuation(n, p):
    assert n > 0
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def dyadic_survival():
    count = 0
    for diff in range(1, 80):
        length = 2 ** ((2 * diff - 1).bit_length())
        assert 2 * diff <= length < 4 * diff
        for old in range(120):
            new = old + diff
            keep = 0
            for shift in range(length):
                keep += (old + shift) // length == (new + shift) // length
            assert keep == length - diff and keep * 2 >= length
            count += 1
    return count


def primitive_edge(rng, x, y, z):
    while True:
        b, c = rng.randint(1, 90), rng.choice((-1, 1)) * rng.randint(1, 90)
        if b * y + c * z:
            break
    a, b, c = -(b * y + c * z), b * x, c * x
    scale = gcd(a, b, c)
    return a // scale, b // scale, c // scale


def records():
    rng = Random(785)
    counts = Counter()
    for case in range(12000):
        x = 2 ** rng.randint(1, 8) * 3 ** rng.randint(1, 5) * 5 ** rng.randint(0, 3)
        length = 2 * rng.randint(1, 6)
        labels = [rng.randint(1, 50000) for _ in range(length + 1)]
        edges = []
        if case % 7 == 0:
            labels = labels[: length // 2 + 1]
            labels += labels[-2::-1]
            for y, z in pairwise(labels[: length // 2 + 1]):
                edges.append(primitive_edge(rng, x, y, z))
            edges += [(a, c, b) for a, b, c in reversed(edges)]
        else:
            edges = [primitive_edge(rng, x, y, z) for y, z in pairwise(labels)]
        normalized = []
        t = [Fraction(rng.choice((-1, 1)) * rng.randint(1, 50), rng.randint(1, 25))]
        orders = [x // gcd(x, y) for y in labels]
        divided = [y // gcd(x, y) for y in labels]
        common = gcd(*orders)
        for i, (y, z) in enumerate(pairwise(labels)):
            a, b, c = edges[i]
            assert a * x + b * y + c * z == 0 and gcd(a, b, c) == 1
            g = gcd(x, y, z)
            ux, uy, uz = gcd(y, z) // g, gcd(x, z) // g, gcd(x, y) // g
            assert gcd(ux, uy * uz) == gcd(uy, uz) == 1
            assert a % ux == b % uy == c % uz == 0
            b0, c0 = b // uy, c // uz
            assert x % (g * uy * uz * common) == 0
            assert (b0 * divided[i] + c0 * divided[i + 1]) % common == 0
            t.append(-t[-1] * b / c)
            assert b0 * t[i] * orders[i] + c0 * t[i + 1] * orders[i + 1] == 0
            normalized.append((b0, c0))
            counts["edges"] += 1
            jumps = prod(
                p ** abs(valuation(gcd(x, y), p) - valuation(gcd(x, z), p))
                for p in (2, 3, 5)
            )
            assert jumps == uy * uz <= abs(b * c)
            counts["valuation_jumps"] += int(jumps > 1)
        shared = []
        for j in range(length + 1):
            incoming = normalized[j - 1][1] if j else 0
            outgoing = normalized[j][0] if j < length else 0
            shared.append(gcd(incoming, outgoing, rng.randint(1, 5000)))
        departure = arrival = 1
        for i, (b, c) in enumerate(normalized):
            departure *= b // shared[i]
            arrival *= c // shared[i + 1]
            sign = (-1) ** (i + 1)
            left = shared[0] * departure
            right = shared[i + 1] * arrival * sign
            assert left * t[0] * orders[0] == right * t[i + 1] * orders[i + 1]
            assert (left * divided[0] - right * divided[i + 1]) % common == 0
            counts["repeated_prime"] += int(gcd(departure, arrival, common) > 1)
        reduced_arrival = abs(arrival) // gcd(departure, arrival)
        bound = shared[0] * (orders[0] // common) * t[0].numerator * t[-1].denominator
        assert bound % reduced_arrival == 0
        counts["determinants"] += 1
        a1 = -(departure * shared[0] * divided[0] - arrival * shared[-1] * divided[-1])
        assert a1 % common == 0
        a1 //= common
        a2 = departure * shared[0] * (orders[0] // common)
        a3 = -arrival * shared[-1] * (orders[-1] // common)
        assert a1 * x + a2 * labels[0] + a3 * labels[-1] == 0
        assert a3 % arrival == 0
        g = gcd(x, labels[0], labels[-1])
        assert x // g == lcm(orders[0], orders[-1])
        assert a1 % (gcd(labels[0], labels[-1]) // g) == 0
        assert a2 % (gcd(x, labels[-1]) // g) == 0
        assert a3 % (gcd(x, labels[0]) // g) == 0
        if a1 == 0:
            assert labels[0] % (abs(a3) // gcd(a2, a3)) == 0
            counts["zero_coefficient"] += 1
        counts["records"] += 1
    return counts


if __name__ == "__main__":
    print("dyadic shifts", dyadic_survival())
    print("path checks", dict(records()))
