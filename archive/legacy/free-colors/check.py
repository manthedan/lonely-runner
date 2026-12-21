"""Check the finite common-center estimate used in the substitution lemma."""

from fractions import Fraction
from itertools import combinations


def elected_centers(labels):
    winners = {}
    for speed in sorted(labels):
        for numerator in range(speed):
            winners.setdefault(Fraction(numerator, speed), speed)
    return winners


def lifted_centers(winners, prime):
    return {
        (center + digit) / prime: speed
        for center, speed in winners.items()
        for digit in range(prime)
    }


def lost_mass(winners, prime):
    # Width is in units 2K/N, before dilation.
    return sum(
        Fraction(1, speed)
        for center, speed in winners.items()
        if winners[(prime * center) % 1] < speed
    )


def check(labels, primes):
    winners = elected_centers(labels)
    lifts = {p: lifted_centers(winners, p) for p in primes}
    losses = {p: lost_mass(winners, p) for p in primes}
    counts = [0, 0]
    for p, q in combinations(primes, 2):
        charges = [Fraction(0)] * 3
        left, right = lifts[p], lifts[q]
        for center in left.keys() & right.keys():
            v, w = left[center], right[center]
            mass = Fraction(1, max(p * v, q * w))
            if v < w:
                assert winners[(p * q * center) % 1] < w
                charges[0] += mass
            elif v > w:
                assert winners[(p * q * center) % 1] < v
                charges[1] += mass
            else:
                assert (v * center).denominator == 1
                charges[2] += mass
            counts[1] += 1
        assert charges[0] <= losses[p]
        assert charges[1] <= losses[q]
        assert charges[2] <= Fraction(len(labels), max(p, q))
        counts[0] += 1
    return counts


def main():
    pairs = centers = 0
    for mask in range(1, 1 << 9):
        labels = {v for v in range(1, 10) if mask & (1 << (v - 1))}
        a, b = check(labels, (2, 3, 5, 7, 11, 13))
        pairs += a
        centers += b
    print(f"{pairs} pairs of dilated lists and {centers} shared centers passed")


if __name__ == "__main__":
    main()
