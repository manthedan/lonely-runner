"""Outside-prime residue permutations and finite multiplicity partitions."""

from itertools import product
from math import gcd


def verify():
    residue_tests = cell_tests = 0
    for p in [2, 3, 5, 7, 11]:
        for modulus in range(2, 12):
            if gcd(p, modulus) > 1:
                continue
            for k in range(1, 5):
                perm = [pow(p, k, modulus) * j % modulus for j in range(modulus)]
                inverse = pow(p, -k, modulus)
                assert sorted(perm) == list(range(modulus))
                assert [j * inverse % modulus for j in perm] == list(range(modulus))
                residue_tests += 1
                for record in product((0, 1, 2), repeat=3):
                    # Three individual root occurrences. Cells count
                    # residues with cap two before and after the map.
                    counts = [
                        min(2, sum((a % modulus) == j for a in record))
                        for j in range(modulus)
                    ]
                    changed = [perm[a % modulus] for a in record]
                    transformed = [min(2, changed.count(j)) for j in range(modulus)]
                    assert [transformed[j] for j in perm] == counts
                    cell_tests += 1
    print(f"{residue_tests} residue permutations and {cell_tests} capped mark tests")


if __name__ == "__main__":
    verify()
