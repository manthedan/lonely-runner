"""Enumerate orderings of conditions with finite and infinite lifetimes."""

from fractions import Fraction
from itertools import permutations, product
from math import factorial, inf


def main():
    checks = changes = prefixes = 0
    for finite in product([0, 1, 2, 3, 4], repeat=4):
        total = 0
        for order in permutations(range(5)):
            lives = finite + (inf,)
            highest = records = 0
            for p in order:
                if p != 4 and lives[p] > highest:
                    highest = lives[p]
                    records += 1
            seen = 0
            for level in range(1, 4):

                def first(j, order=order, lives=lives):
                    return next((i for i, p in enumerate(order) if lives[p] > j), 5)

                i, j = first(level), first(level + 1)
                assert i <= j
                seen += i != j
                for t in range(6):
                    left = any(lives[p] > level for p in order[:t])
                    right = any(lives[p] > level + 1 for p in order[:t])
                    assert int(left) - int(right) == int(i < t <= j)
                    prefixes += 1
            assert seen <= records
            checks += 1
            total += seen
        assert total <= factorial(5) * sum(Fraction(1, k) for k in range(1, 5))
        changes += total
    print(
        "Orders and lifetime vectors",
        checks,
        "changes",
        changes,
        "prefix checks",
        prefixes,
    )


if __name__ == "__main__":
    main()
