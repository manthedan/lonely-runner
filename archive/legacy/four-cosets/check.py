"""Exact finite tests of the two maps and the four-coset identities."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product


def trees(depth):
    """All permutations of a depth d dyadic tree on its ordered leaves."""
    if depth == 0:
        return [(0,)]
    left = trees(depth - 1)
    m = 2 ** (depth - 1)
    out = []
    for a, b in product(left, repeat=2):
        out.append(a + tuple(x + m for x in b))
        out.append(tuple(x + m for x in a) + b)
    return out


def inverse(values):
    result = [None] * len(values)
    for i, x in enumerate(values):
        result[x] = i
    assert None not in result
    return tuple(result)


def recenter(law):
    n = len(next(iter(law)))
    assert Counter({inverse(t): m for t, m in law.items()}) == law
    tests = 0
    for s in range(n):
        new = Counter()
        for t, m in law.items():
            b = t.index(s)
            u = tuple((t[(x + b) % n] - s) % n for x in range(n))
            new[u] += m
            tests += 1
        assert new == law
    return tests


def maps():
    depth = 3
    n = 2**depth
    all_trees = trees(depth)
    # A uniformly shifted input interval partition, with endpoints modulo n.
    real = Counter(
        tuple((t[(x + a) % n] - t[a]) % n for x in range(n))
        for t, a in product(all_trees, range(n))
    )
    # Reverse binary digits so that closeness is agreement at low digits.
    rev = [int(f"{x:0{depth}b}"[::-1], 2) for x in range(n)]
    finite = Counter(
        tuple(rev[t[rev[x]]] for x in range(n)) for t in all_trees if t[0] == 0
    )
    print(
        "maps, real actions, finite actions",
        len(all_trees),
        recenter(real),
        recenter(finite),
    )
    return tuple(real), tuple(finite)


def phases(real, finite):
    """Check Haar projections and the cocycle on all four coordinates."""
    tests = 0
    for n in range(2, 11):
        phases = [(a, b, c, (a + b - c) % n) for a, b, c in product(range(n), repeat=3)]
        for omitted in range(4):
            counts = Counter(row[:omitted] + row[omitted + 1 :] for row in phases)
            assert len(counts) == n**3 and set(counts.values()) == {1}
            tests += len(counts)
    print("triple phase masses", tests)

    n = len(real[0])
    checks = 0
    for t in set(real) | set(finite):
        for s in range(n):
            b = t.index(s)
            new = tuple((t[(x + b) % n] - s) % n for x in range(n))
            # The changed legs are either B,D or A,D.
            for a, c, e in product(range(n), repeat=3):
                d = (a + c - e) % n
                new_d = (a - s + c - b - e + s) % n
                assert new[new_d] == (t[d] - s) % n
                checks += 1
    print("translated coordinate identities", checks)


def estimate(y, width, wc, step):
    """Counts visible in (8) for a grid of half-integer hidden positions."""
    d = abs(step)
    m = (wc - 1) // d
    h = (width - y * (1 if step > 0 else -1) - 1) // (2 * d)
    assert (
        h >= 0
        and abs(y + 2 * step * h) < width
        and abs(y + 2 * step * (h + 1)) >= width
    )
    return Q(width, 2) - Q(wc * h, m)


def hidden():
    # Use 2*y for hidden positions and step ±1/s.
    tests = retained = 0
    for widths in ((3, 5, 7, 9), (9, 5, 7, 3), (7, 3, 5, 9), (3, 3, 3, 31)):
        wa, wb, wc, wd = widths
        for orient in (-1, 1):
            scale = 1024
            table = {}
            for width in widths[:3]:
                for y in range(-width + 1, width):
                    estimated = (
                        estimate(y * scale, width * scale, wc * scale, orient) / scale
                    )
                    assert abs(estimated - Q(orient * y, 2)) < Q(1, 16)
                    table[width, y] = estimated
            for a, b, c, j in product(
                range(1 - wa, wa), range(1 - wb, wb), range(1 - wc, wc), range(-12, 13)
            ):
                value = a + b - c + j
                if abs(value) == wd:
                    continue
                guessed = table[wa, a] + table[wb, b] - table[wc, c] + Q(orient * j, 2)
                assert (abs(guessed) < Q(wd, 2)) == (abs(value) < wd)
                tests += 1
                retained += abs(value) < wd
    print("strip decisions, retained", tests, retained)


if __name__ == "__main__":
    phases(*maps())
    hidden()
