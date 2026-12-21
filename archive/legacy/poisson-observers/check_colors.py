"""Finite color recovery and exact error bounds for overlapping slow tests."""

from fractions import Fraction
from itertools import product
from math import comb


def main():
    rows = recovered = counts = 0
    for size in range(1, 7):
        tests = [
            set(range(size)),
            {i for i in range(size) if i % 2},
            {i for i in range(size) if i % 3 != 1},
            {0, size - 1},
            set(),
        ]
        target = tuple(map(len, tests))
        for b in range(1, 6):
            errors = 0
            for color in product(range(b), repeat=size):
                bits = [
                    tuple(int(not any(color[i] == c for i in test)) for c in range(b))
                    for test in tests
                ]
                guessed = tuple(b - sum(vacant) for vacant in bits)
                different = guessed != target
                assert different == (len(set(color)) < size)
                errors += different
                recovered += not different
                rows += 1
            assert Fraction(errors, b**size) <= Fraction(comb(size, 2), b)
            counts += 1
    print("colorings", rows, "fully recovered", recovered, "collision bounds", counts)


if __name__ == "__main__":
    main()
