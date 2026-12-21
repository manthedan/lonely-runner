"""Exact integer models of the divisor and triangle arguments."""

from itertools import combinations


def partitions(n, floor=1, parts=(), sums=1):
    if n == 0:
        yield parts, sums
    for j in range(floor, n + 1):
        yield from partitions(n - j, j, parts + (j,), sums | (sums << j))


def cases(limit):
    tests = walk = divisors = 0
    types = [0] * 4
    for b in range(5, limit + 1):
        bands = [
            (d, ((1 << (b - d + 1)) - 1) ^ ((1 << (2 * d - 1)) - 1))
            for d in range(1, (b - 1) // 4 + 1)
        ]
        for parts, sums in partitions(b):
            for delta, band in bands:
                # epsilon=1 in units of the exponent mesh.
                # A-epsilon=b-delta is strictly larger than 3b/4.
                tests += 1
                admissible = band & sums
                if parts[-1] <= b - delta:
                    assert admissible
                    divisors += 1
                if admissible.bit_count() != 1:
                    continue
                t = admissible.bit_length() - 1
                if parts[-1] >= t:
                    continue
                q, g = 2 * t - b, b - t
                assert q > 0
                expected = ((g, g, g), (q, g, g), (q, q, q, g), (q,) * 5)
                idx = expected.index(parts)
                types[idx] += 1
                if idx == 0:
                    assert 2 * g <= b - delta
                    assert 4 * g * 3 >= 4 * b
                    continue
                if idx >= 2:
                    assert g == 2 * q
                assert q < delta and g + q == t
                # Every other entry can accompany a chosen q.
                for i in range(1, len(parts)):
                    rest = 1
                    for j, v in enumerate(parts):
                        if j != 0 and j != i:
                            rest |= rest << v
                    assert (rest << (q + parts[i])) & band
                for scale in range(b, (4 * (b - delta) - 1) // 3 + 1):
                    mu = scale + 2 * (b - delta + 1)
                    assert 3 * g > scale + max(0, 3 * b - 2 * q - mu)
                    walk += 1
    assert walk and divisors and min(types) > 0
    return tests, divisors, walk, types


def packings(n):
    edges = list(combinations(range(n), 2))
    triangles = [
        sum(1 << edges.index(e) for e in combinations(t, 2))
        for t in combinations(range(n), 3)
    ]
    counts = [0] * (len(edges) // 3 + 1)

    def search(start, used):
        counts[used.bit_count() // 3] += 1
        for j in range(start, len(triangles)):
            tri = triangles[j]
            if not (tri & used):
                search(j + 1, used | tri)

    search(0, 0)
    return counts


if __name__ == "__main__":
    print("partitions and bands, divisor tests, walk tests, profiles", *cases(36))
    six, seven = packings(6), packings(7)
    assert six[-1] == 0 and six[-2] > 0 and seven[-1] == 30
    print("packings of triangles on six vertices", six)
    print("partitions into triangles on seven vertices", seven[-1])
