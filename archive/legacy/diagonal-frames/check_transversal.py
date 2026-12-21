"""Finite checks of the transversal laws and window estimates."""

from collections import Counter
from math import gcd

if not __debug__:
    raise RuntimeError("Use assertions")


def residue_laws():
    # Compare an average over the second index and one complete interval
    # of possible first indices with the uniform measure on a gcd class.
    trials = atoms = 0
    for modulus in range(1, 41):
        for alpha in range(modulus):
            d = gcd(alpha, modulus)
            partners = [b for b in range(modulus) if gcd(b, d) == 1]
            for q in range(-24, 25):
                if not q:
                    continue
                start = alpha * q + 7
                outcomes = Counter(
                    (m * alpha - q * b) % modulus
                    for m in range(start, start + abs(q))
                    for b in partners
                )
                goal = [j for j in range(modulus) if gcd(j, d) == gcd(q, d)]
                size = abs(q) * len(partners)
                assert sum(outcomes.values()) == size
                assert all(outcomes[j] * len(goal) == size for j in goal)
                trials += 1
                atoms += size
    return trials, atoms


def check_windows():
    # With all lengths scaled by a common factor, let h be the half
    # width of a window, d the spacing, U the endpoint of the average.
    small = large = 0
    for d in range(1, 31):
        for h in range(1, 41):
            for U in range(1, 101):
                total = sum(
                    max(0, min(U, j * d + h) - max(0, j * d - h))
                    for j in range(-h // d, (U + h) // d + 1)
                    if j
                )
                if h < d:
                    assert d * total <= 2 * h * U
                    small += 1
                assert d * total <= 4 * h * U
                large += 1
    return small, large


if __name__ == "__main__":
    trials, atoms = residue_laws()
    small, large = check_windows()
    print(f"Uniform gcd classes: {trials:,} laws on {atoms:,} outcomes")
    print(f"Windows: {small:,} positive-only, {large:,} signed bounds")
