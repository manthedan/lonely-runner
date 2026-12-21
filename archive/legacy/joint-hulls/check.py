"""Finite diagnostics for Simultaneous short vectors in two directions."""

from fractions import Fraction as F
from itertools import product
from math import gcd


def flow():
    histories = partial = shifts = 0
    for n in range(2, 8):
        for code in product(range(2), repeat=n):
            for x in range(n):
                # An invariant kernel at width e^s, as a periodic vector.
                first = tuple(code[(s - x) % n] for s in range(n))
                histories += 1
                for shift in range(-2, 3):
                    after = tuple(code[(s - x - shift) % n] for s in range(n))
                    assert after == tuple(first[(s - shift) % n] for s in range(n))
                    shifts += 1
                    for initial in range(4):
                        moved = initial + shift
                        if 0 <= moved < 4:
                            assert all(
                                first[(s + initial) % n] == after[(s + moved) % n]
                                for s in range(n)
                            )
                            partial += 1
    print("histories, shifts, partial moves", histories, shifts, partial)


def clocks():
    starts = pairs = units = words = 0
    depth = 13
    for p, q in [(3, 2), (5, 2), (5, 3), (7, 3), (11, 7)]:
        names = set()
        for numerator in range(19, 19 * q):
            initial = F(numerator, 19)
            starts += 1
            history = [(initial, 0)]
            name = []
            for _ in range(depth):
                h, m = history[-1]
                nxt = h / p
                k = 0
                while nxt < 1:
                    k += 1
                    nxt *= q
                assert 1 <= nxt < q and k >= 1
                d = F(q**k, p)
                assert d / nxt == 1 / h
                history.append((nxt, m + k))
                name.append(k)
            names.add(tuple(name))
            for j, (h, m) in enumerate(history):
                for length, (nxt, end) in enumerate(history[j + 1 :], start=1):
                    qq = q ** (end - m)
                    pp = p**length
                    assert h / pp == nxt / qq
                    assert pp < q * qq and qq < q * pp
                    pairs += 1
                    for prime, local in ((p, F(1, pp)), (q, F(qq)), (13, F(1))):
                        unit = local * pp / qq
                        assert (unit.numerator * unit.denominator) % prime != 0
                        units += 1
        assert 0 < len(names) <= depth + 1
        words += len(names)
    print("starts, descendant pairs, units, names", starts, pairs, units, words)


def tails():
    intersections = both = prisms = gaps = adjacent = 0
    n = 2**4 * 3**2
    moduli = [i for i in range(1, n + 1) if n % i == 0]
    # Two uniform marginals giving a common posterior on an intersection.
    for a, b in product(moduli, repeat=2):
        d = a * b // gcd(a, b)
        e1, e2 = d // a, d // b
        for x in range(a):
            for y in range(b):
                if (x - y) % gcd(a, b):
                    continue
                common = {i for i in range(x, n, a) if i % b == y}
                assert n == len(common) * d
                assert e1 * e2 * len(common) ** 2 == (n // a) * (n // b)
                intersections += 1
                both += int(e1 > 1 and e2 > 1)
    # A rank-two module with basis rows diag(2^i,2^j).
    for i, j, k, l in product(range(5), repeat=4):
        index = 2 ** (abs(i - k) + abs(j - l))
        right = [F(2**i, 2**k), F(2**j, 2**l)]
        for f, g in product(right, repeat=2):
            err = index**2 * f / g
            assert err.denominator == 1
            prisms += 1
    # For each retained pair the random endpoint cost is bounded pointwise.
    for size in range(2, 8):
        blocks = [
            tuple(k for k in range(size) if m & (1 << k))
            for m in range(1 << size)
            if 2 * m.bit_count() >= size
        ]
        for first, second in product(blocks, repeat=2):
            cost = sum((size + j - i) ** 2 for i in first for j in second)
            assert cost * size**2 <= 4 * len(first) * len(second) * cost
            adjacent += 1
        for mask in range(2**9):
            chosen = [0] + [size * (k + 2) - 1 for k in range(9) if mask & (1 << k)]
            end = size * 10 + size - 1
            gaps0 = [y - x for x, y in zip(chosen, chosen[1:] + [end], strict=True)]
            assert sum(l for l in gaps0 if l > 2 * size) <= 4 * size * (
                10 - mask.bit_count()
            )
            gaps += 1
    print(
        "intersections, incomparable, congruences, long gaps, adjacent",
        intersections,
        both,
        prisms,
        gaps,
        adjacent,
    )


def multiply(a, b):
    return tuple(
        tuple(
            sum(x * y for x, y in zip(row, col, strict=True))
            for col in zip(*b, strict=True)
        )
        for row in a
    )


def transpose(a):
    return tuple(zip(*a, strict=True))


def diagonal(ds):
    return tuple(
        tuple(d * int(i == j) for j in range(len(ds))) for i, d in enumerate(ds)
    )


def shears(i, j, t):
    return tuple(
        tuple(int(u == v) + t * int(i == u and j == v) for v in range(3))
        for u in range(3)
    )


def conjugate(a, b, c):
    return multiply(multiply(a, b), c)


def graphs():
    checks = rows = shrinking = 0
    for i, j, k, l in product(range(3), repeat=4):
        if i == j or k == l:
            continue
        for first, second in product([-2, 1], repeat=2):
            a = multiply(shears(i, j, first), shears(k, l, second))
            b = multiply(shears(k, l, -second), shears(i, j, -first))
            assert multiply(a, b) == diagonal([1, 1, 1])
            checks += 1
            for dual, (s, t) in enumerate([(a, b), (transpose(b), transpose(a))]):
                eigs = (-2, -1, 3) if not dual else (2, 1, -3)
                z = conjugate(s, diagonal(eigs), t)
                assert sum(z[i][i] for i in range(3)) == 0
                for index, value in enumerate(eigs):
                    if value >= 0:
                        continue
                    row = t[index]
                    assert multiply((row,), z)[0] == tuple(value * x for x in row)
                    rows += 1
                    for r in (2, 4, 8):
                        h = conjugate(s, diagonal([F(r) ** e for e in eigs]), t)
                        short = multiply((row,), h)[0]
                        assert short == tuple(F(r) ** value * x for x in row)
                        assert sum(x * x for x in short) < sum(x * x for x in row)
                        shrinking += 1
    print(
        "split elements, negative integer rows, contractions", checks, rows, shrinking
    )


if __name__ == "__main__":
    flow()
    clocks()
    tails()
    graphs()
