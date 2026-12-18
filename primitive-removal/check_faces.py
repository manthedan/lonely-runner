"""Small exact examples of the face and sieve arguments."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Use assertions")


def lifts(n):
    """Input on a boundary, L1=x1, L2=x1-x2, kernel vectors (0,1) and (1,1)."""
    line = [(j, n - j) for j in range(1, n) if gcd(j, n) == 1]
    assert len({a for a, _ in line}) == len({a - b for a, b in line}) == len(line)
    box = range(-n, n + 1)
    face1, face2 = Counter(), Counter()
    for (a, b), star1, star2, i, j in product(line, box, box, box, box):
        y01, y02 = a - star1 - j, b - star2 - i - j
        assert max(abs(y01), abs(y02)) <= 4 * n
        assert a == y01 + star1 + j
        assert a - b == y01 - y02 + star1 - star2 - i
        face1[y01, y02, star1, star2, j] += 1
        face2[y01, y02, star1, star2, i] += 1
    count = len(line) * len(box) ** 4
    for face in (face1, face2):
        assert max(face.values()) == 1
        assert sum(face.values()) == count
        # Ratio to the probability of this face under the product law.
        assert F((8 * n + 1) ** 2 * len(box) ** 3, count) == F(
            (8 * n + 1) ** 2, len(line) * len(box)
        )
    return count


def recover(weights, cells):
    """Randomize the location within each positive atom of an ordered prefix law."""
    answer = [F(0)] * cells
    total = sum(weights)
    left = F(0)
    for mass in weights:
        right = left + F(mass, total)
        if mass:
            weights_in_cells = []
            for cell in range(cells):
                start = max(F(cell, cells), left)
                stop = min(F(cell + 1, cells), right)
                cond = max(F(0), stop - start) / (right - left)
                weights_in_cells.append(cond)
                answer[cell] += cond * F(mass, total)
            assert sum(weights_in_cells) == 1
        left = right
    assert left == 1 and answer == [F(1, cells)] * cells


def primes():
    """Check the uniform residue output conditional on the other vertices."""
    total = 0
    for p in (2, 3, 5, 7, 11):
        for offset in product(range(p), repeat=2):
            counts = Counter(
                ((a + offset[0]) % p, (b + offset[1]) % p)
                for a, b in product(range(p), repeat=2)
            )
            assert len(counts) == p * p and counts[0, 0] == max(counts.values()) == 1
            total += 1
    return total


def main():
    count = 0
    for w in product(range(4), repeat=4):
        if sum(w):
            for k in (2, 4, 8, 16):
                recover(w, k)
                count += 1
    print("Conditional prefix laws and partitions", count)
    print("Lifts of primitive boundary points", sum(lifts(n) for n in range(2, 6)))
    print("Prime residue translations", primes())


if __name__ == "__main__":
    main()
