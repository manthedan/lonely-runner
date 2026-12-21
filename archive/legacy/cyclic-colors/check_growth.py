"""Diagnostics for the planar criterion and the induction at all cyclic orders."""

from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import gcd


def shift(values, b, q):
    return values | {(v + b) % q for v in values}


def planar():
    counts = Counter()
    for q in range(4, 41):
        for x, y in combinations(range(1, q), 2):
            if gcd(q, x, y) > 1:
                continue
            for b in range(1, q):
                assert len(shift({0, x, y}, b, q)) >= 4
                counts["generating triples"] += 1
        for b, c in combinations_with_replacement(range(1, q), 2):
            assert len(shift(shift({0, 1}, b, q), c, q)) >= 4
            counts["two removals"] += 1
        for b, c, d in combinations_with_replacement(range(1, q), 3):
            values = shift(shift(shift({0}, b, q), c, q), d, q)
            counts["three removals"] += 1
            if len(values) >= 4:
                continue
            index = gcd(q, b, c, d)
            assert {b, c, d} <= {b, q - b}
            assert index > 1 and len(values) == q // index
            assert len(shift(set(range(index)), b, q)) >= 4
            counts["subgroup reversals"] += 1
    print("short planar proof", dict(counts))


def triples():
    counts = Counter()
    for q in range(6, 101):
        for x, y in combinations(range(1, q), 2):
            if gcd(q, x, y) > 1:
                continue
            values = {0, x, y}
            if not q % 2:
                assert {i % 2 for i in values} == {0, 1}
                counts["even"] += 1
                continue
            if any((x + y - 3 * b) % q == 0 for b in values):
                assert any(
                    {(v + k * b) % q for k in range(3)} == values
                    for v in values
                    for b in range(1, q)
                    if gcd(q, b) == 1
                )
                counts["odd progressions"] += 1
                continue
            if any(not (3 * b) % q for b in (x, y)):
                assert not q % 3 and q // 3 >= 3
                assert len({v % (q // 3) for v in values}) <= 2
                counts["order-three collisions"] += 1
                continue
            doubles = {2 * v % q for v in values}
            # Anchor the spanning color at 0. The actual four-point output
            # can be any one of the four values. Check both other colors.
            assert any(not doubles & {v, -v % q} for v in (x, y))
            counts["odd reflected"] += 1
    print("four-color base", dict(counts))


def residual():
    tested = 0
    for q in range(4, 16):
        for size in range(2, q):
            for rest in combinations(range(1, q), size - 1):
                values = {0, *rest}
                if any(
                    len({v % d for v in values}) < min(d, size)
                    for d in range(2, q)
                    if not q % d
                ):
                    continue
                for shift_size in range(1, q):
                    assert len(shift(values, shift_size, q)) > size
                    tested += 1
    print("residual quotient-growth checks", tested)


def supported():
    tested = 0
    for q in range(2, 15):
        for mask in range(1, 1 << (q - 1)):
            marks = {i + 1 for i in range(q - 1) if mask >> i & 1}
            for b in range(1, q):
                assert len(shift(marks, b, q) | {b}) > len(marks)
                tested += 1
    print("supported mark growth checks", tested)


if __name__ == "__main__":
    planar()
    triples()
    residual()
    supported()
