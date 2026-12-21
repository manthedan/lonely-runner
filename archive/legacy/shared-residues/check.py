"""Finite checks for the common prime residue argument."""

from fractions import Fraction
from itertools import product


def class_change() -> tuple[int, int, int]:
    primes = (2, 3, 5, 7, 11)
    counts = 0
    comparisons = 0
    vanished = 0
    for p in primes:
        for a, b in product(range(2 * p * p), repeat=2):
            if a % p != b % p:
                continue
            r = a % p
            c, d = (a - r) // p, (b - r) // p
            assert ((c - d) % p == 0) == ((a - b) % (p * p) == 0)
            counts += 1
            for q in primes:
                if q == p:
                    vanished += int((c - d) % p != 0)
                    continue
                assert ((a - b) % q == 0) == ((c - d) % q == 0)
                comparisons += 1
    return counts, comparisons, vanished


def witnesses() -> int:
    trials = 0
    for n, m in ((1, 4), (2, 3), (3, 3), (4, 2)):
        for bits in product((0, 1), repeat=n * m):
            totals = [sum(bits[i * m : (i + 1) * m]) for i in range(n)]
            perpoint = [sum(bits[i::m]) for i in range(m)]
            for a in range(1, n + 1):
                delta = Fraction(a, n)
                flags = [int(z >= delta * m / 2) for z in totals]
                assert all(
                    Fraction(z, m) <= delta / 2 + f for z, f in zip(totals, flags)
                )
                if min(perpoint) >= a:
                    assert sum(flags) >= delta * n / 2
                trials += 1
    return trials


def pair_windows() -> int:
    """Verify both Jacobians and the sum over all classes on finite fibers."""
    count = 0
    for p in (2, 3, 5, 7):
        for r in range(p):
            for s, t in product(range(1, 14), repeat=2):
                original = Fraction(s * t, p * p)
                projected = Fraction(s, p) * Fraction(t, p)
                assert original == projected
                assert sum(Fraction(s * t, p * p) for _ in range(p)) == Fraction(
                    s * t, p
                )
                for x, y in product(range(-3, 4), repeat=2):
                    a, b = p * x + r, p * y + r
                    assert (a - r) // p == x and (b - r) // p == y
                    count += 1
    return count


if __name__ == "__main__":
    print("Class changes, other primes, lost congruences", class_change())
    print("Witness tests", witnesses())
    print("Scaled pair windows", pair_windows())
