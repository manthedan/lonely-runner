"""Aligned boxes and shared rational centers, with exact arithmetic."""

from itertools import product
from math import gcd


def run():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    boxes = alignments = denominators = 0
    for G in (3, 4, 6, 9):
        width = 12
        # A base larger than twice the dilated digit range gives G²-properness.
        base = 2 * width * G * G + 1
        coords = {
            i + j * base: (i, j)
            for i, j in product(range(-width, width + 1), repeat=2)
            if i + j * base > 0
        }
        assert len(coords) == ((2 * width + 1) ** 2 - 1) // 2
        for a0 in range(1, G + 1):
            for b0 in range(1, a0 + 1):
                if gcd(a0, b0) != 1:
                    continue
                boxes += 1
                for d0, u in coords.items():
                    if d0 % b0:
                        continue
                    d = d0 // b0
                    for a in range(1, G + 1):
                        if a * a <= G or d % a:
                            continue
                        for b in range(1, a + 1):
                            if gcd(a, b) != 1:
                                continue
                            h = d // a * b
                            if h * a0 not in coords:
                                continue
                            v = coords[h * a0]
                            for x, y in zip(u, v):
                                assert a0 * b * x == b0 * a * y
                                assert a0 * x % a == 0
                            alignments += 1
                            assert d // gcd(d, h) == a
                            for n in range(a):
                                assert (n * h % d == 0) == (n % a == 0)
                                denominators += 1
    print("paired boxes", boxes, "alignments", alignments, "residues", denominators)


if __name__ == "__main__":
    run()
