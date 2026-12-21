"""Integer tests for the planar and line counts and the largest frequencies."""

from itertools import combinations, product
from math import gcd


def main():
    line = plane = zero = 0
    points = rank = 0
    for x, y, z in combinations(range(5, 31), 3):
        norm = z // gcd(x, y, z)
        n = 9
        lengths = []
        for a, b in product(range(-n, n + 1), repeat=2):
            c, e = divmod(-a * x - b * y, z)
            if e or c == 0 or a * b == 0 or abs(c) > n:
                continue
            lengths.append((max(abs(a), abs(b), abs(c)), a, b, c))
        for L in (2, 4, 6, 9):
            vectors = [v[1:] for v in lengths if v[0] <= L]
            if not vectors:
                zero += 1
                continue
            a, b, c = vectors[0]
            independent = False
            for u, v, w in vectors:
                det = a * v - b * u
                assert det % norm == 0
                if det:
                    independent = True
                    rank += 1
                sizes = sorted((abs(u), abs(v), abs(w)))
                assert 2 * z * sizes[1] >= x * sizes[2]
            points += len(vectors)
            if independent:
                # Project the triangulation onto the first two coordinates.
                assert (len(vectors) - 1) * norm <= 8 * L * L
                plane += 1
            else:
                shortest = min(max(map(abs, v)) for v in vectors)
                assert len(vectors) == 2 * (L // shortest)
                line += 1
    assert min(line, plane, zero) > 0
    print("empty, line, plane", zero, line, plane)
    print("vectors, nonzero minors", points, rank)


if __name__ == "__main__":
    main()
