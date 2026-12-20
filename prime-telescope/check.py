"""Finite checks for the mixed-moment argument. Python 3.10+."""

from fractions import Fraction as F
from itertools import product
from math import prod


def lower(c, i, x):
    return [v + (x * c[s | (1 << i)] if not s >> i & 1 else 0) for s, v in enumerate(c)]


def change(c, block, weights):
    for i in block:
        c = lower(c, i, -weights[i])
    return c


def telescope():
    # Three successive blocks of two commuting square-zero lowerings.
    blocks = ((0, 1), (2, 3), (4, 5))
    sites = range(6)
    masks = range(64)
    decompositions = entries = cancellations = 0
    for weights in product((-1, 1), repeat=6):
        for seed in range(12):
            c = [((s + 3 * seed) * (s + seed + 1)) % 17 - 8 for s in masks]
            full = change(c, sites, weights)
            y = change(c, blocks[0], weights)
            for t in (1, 2):
                z = [a - b for a, b in zip(change(c, blocks[t], weights), c)]
                for earlier in blocks[:t]:
                    z = change(z, earlier, weights)
                y = [a + b for a, b in zip(y, z)]
            assert y == full
            decompositions += 1
            entries += len(full)
            # Residual triangular factors in (17) with independent errors.
            z = list(full)
            errors = [(seed + 2 * i) % 3 - 1 for i in sites]
            for i in sites:
                z = lower(z, i, weights[i] + errors[i])
            assert z == change(c, sites, [-a for a in errors])
            cancellations += len(z)
    return decompositions, entries, cancellations


def masks_and_weights():
    primes = (2, 3, 5, 7, 11, 13)
    masks = range(1 << len(primes))
    n = sum_tests = 0

    def value(mask):
        return prod(p for i, p in enumerate(primes) if mask >> i & 1)

    for weight in map(F, ("1/4", "1/20", "1/127")):
        lhs = sum(weight ** d.bit_count() / value(d) for d in masks)
        assert lhs == prod(1 + weight / p for p in primes)
        for pattern in product(range(3), repeat=6):
            slots = sum((k == 1) << i for i, k in enumerate(pattern))
            count = sum(k != 0 for k in pattern)
            rhs = sum(weight ** d.bit_count() for d in masks if d & slots == d)
            assert rhs == (1 + weight) ** slots.bit_count()
            assert rhs <= (1 + weight) ** count
            n += 1
            sum_tests += 2 ** slots.bit_count()
    return n, sum_tests


def angle():
    # Cauchy interpolation in (26), on polynomials of degree <=3.
    # Coefficients a_j+ib_j are over small integers, with no rounding.
    # The expansion can be truncated to degree 3 before integration.
    n = 0
    for signs in product((-1, 1), repeat=6):
        co = list(zip(signs[::2], signs[1::2])) + [(1, -2)]
        for x in range(-8, 9):
            out = [0, 0]
            for k in range(4):
                for a, (u, v) in enumerate(co):
                    for j in range(4):
                        # Multiply the conjugated output by i^(k*j).
                        phase = k * (j - a) % 4
                        re, im = ((u, -v), (v, u), (-u, v), (-v, -u))[phase]
                        out[0] += re * x**j * 16 ** (3 - j)
                        out[1] += im * x**j * 16 ** (3 - j)
            exact = [
                sum(c * x**j * 16 ** (3 - j) for j, c in enumerate(column))
                for column in zip(*co)
            ]
            assert out == [4 * exact[0], -4 * exact[1]]
            n += 1
    return n


def election():
    # Old center denominator D*m with (D,m)=1, D a product of shell primes.
    # Reducing the D part gives center denominator m. The removed primes
    # can divide a new numerator. Competitors must have been divisible by D.
    from math import gcd

    tests = wins = 0
    for d, m, seed in product((2, 3, 5, 6, 10, 15, 30), range(1, 31), range(9)):
        if gcd(d, m) != 1:
            continue
        labels = [w for w in range(1, 781) if (w * w + seed) % 13 < 9]
        full = [w for w in labels if not w % (d * m)]
        reduced = [w // d for w in labels if not w % d]
        after = [u for u in reduced if not u % m]
        for w in full:
            if gcd(w // d, d) != 1:
                continue
            assert (w == min(full)) == (w // d == min(after))
            tests += 1
            wins += w == min(full)
    return tests, wins


if __name__ == "__main__":
    print("Telescope", *telescope())
    print("Weight masks", *masks_and_weights())
    print("Interpolation", angle())
    print("Lowered elections", *election())
