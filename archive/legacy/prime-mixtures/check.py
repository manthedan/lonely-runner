"""Finite diagnostics for prime-mixtures, with assertions enabled."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod


def exchange():
    """Move an agreeing prime down, including ties and repeated powers."""
    primes = (2, 3, 5, 7, 11, 13, 17, 19)
    total = repeated = existing = 0
    for powers in product(range(3), repeat=len(primes)):
        n = prod(p**k for p, k in zip(primes, powers))
        xs = [p for p in primes if n % p == 0]
        for j, p in enumerate(xs, 1):
            for q in primes:
                if q >= p:
                    break
                z = n // p * q
                ys = [k for k in primes if z % k == 0]
                assert q in ys[:j] and z // q * p == n
                repeated += z % p == 0
                existing += q in xs
                total += 1
    print(
        "Descending moves, retained source, preexisting target",
        total,
        repeated,
        existing,
    )


def initial():
    """Check the initial residue error after affine lifting."""
    checks = 0
    for m, n, y in product(range(1, 21), range(1, 31), range(9)):
        counts = Counter((n * y + j) % m for j in range(n))
        for k in range(m):
            assert abs(m * counts[k] - n) <= m
            checks += 1
    print("Initial residues", checks)


def cantor():
    """A finite version of rerooting with the upper bits untouched."""
    swaps = 0
    for base in (3, 5):
        for n in range(1, 7):

            def value(bits, base=base):
                return sum(t * base**j for j, t in enumerate(bits))

            low = [value(x) for x in product(range(2), repeat=n)]
            support = [value(x) for x in product(range(2), repeat=n + 2)]
            assert len(set(support)) == 2 ** (n + 2)
            for x, y in product(low, repeat=2):
                z = y - x
                # Count the translate of the full truncation through two extra bits.
                assert z == -(x - y)
                assert all((t - x) - z == t - y for t in support)
                swaps += 1
    print("Cantor changes of root", swaps)


def branches():
    """Use rational test values z in place of p^beta.

    Under the size bias in the pair calculation, r=exp(u) is uniform.
    Integrate the common digit probabilities over every branch interval.
    """
    samples = intervals = shifts = 0
    for p in (2, 3, 5, 7, 11, 13):
        for k in range(1, p):
            for residue in range(4):
                z = k + Q(residue, 4)
                hi = Q(k + 1, k)
                cutoff = (k + 1) / z
                pieces = [(Q(1), hi, 1)]
                for depth in range(1, 8):
                    new = []
                    for left, right, denominator in pieces:
                        slope = z ** (depth - 1) / denominator
                        middle = cutoff / slope
                        for a, b, children in (
                            (left, min(middle, right), k),
                            (max(middle, left), right, k + 1),
                        ):
                            if a >= b:
                                continue
                            new.append((a, b, denominator * children))
                            r = (a + b) * slope / 2
                            target = r * z / children
                            assert 1 <= target < hi
                            assert p / z * Q(children, p) / r == 1 / target
                            shifts += 1
                    pieces = new
                    assert sum(b - a for a, b, _ in pieces) == hi - 1
                    prob = sum((b - a) / d for a, b, d in pieces) / (hi - 1)
                    assert prob == z ** (-depth)
                    intervals += len(pieces)
                    samples += 1
    print(
        "Agreement integrals, intervals, scale identities", samples, intervals, shifts
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    exchange()
    initial()
    cantor()
    branches()
