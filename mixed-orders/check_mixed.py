"""Exact arithmetic checks for the mixed determinant and short-path recovery."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Assertions are required")


def ladder(box):
    """Check the commutator and the diagonal inner product on one small box."""
    size = sum(box)

    def shift(e, sign):
        targets = Counter()
        for i, (h, width) in enumerate(zip(e, box, strict=True)):
            if 0 <= h + sign <= width:
                v = e[:i] + (h + sign,) + e[i + 1 :]
                targets[v] += h + 1 if sign == 1 else width - h + 1
        return targets

    def norm(e):
        return prod(comb(w, j) for w, j in zip(box, e, strict=True))

    count = 0
    for e in product(*(range(w + 1) for w in box)):
        count += 1
        result = Counter()
        for sign in (1, -1):
            for v, a in shift(e, sign).items():
                reverse = shift(v, -sign)
                assert a * norm(v) == reverse[e] * norm(e)
                for f, b in reverse.items():
                    result[f] += sign * a * b
        result[e] -= size - 2 * sum(e)
        assert not any(result.values())
    return count


def gap(box, h, ell, f):
    """Deduce the order slack from the proved upper bound for the section mean."""
    S, k = sum(box), len(box)
    h = min(h, S - h)

    def H(b):
        return sum(
            (-1) ** sum(bits)
            * max(h - sum(a * x for a, x in zip(box, bits, strict=True)), 0) ** b
            for bits in product((0, 1), repeat=k)
        )

    W = h - Q(H(k), k * H(k - 1))
    c = 2 + Q(1, ell)
    assert f > c
    lower = (S - c * W) / (f - c)
    assert lower > 10 * abs(h - Q(S, 2))
    return int(lower)


def main():
    count = sum(ladder(box) for box in ((3, 5), (3, 2, 4), (2, 1, 3, 4), (2,) * 6))
    print("Commutator vectors", count)

    f6, f7, f8 = map(Q, ("2.973012", "2.820075", "2.71739"))
    c6 = Q(611844975235, 205569990094)
    c7 = Q(56309911777265, 19901404710906)
    c8 = Q(296633, 108417)
    assert Q("2.672") < f8 < c8 < f7 < c7 < f6 < c6 < 3
    assert c6 > Q(374, 127)
    gaps = [
        gap((200, 200, 175, 196, 205, 205, 205), 690, 3, f6),
        gap((100, 100, 100, 93, 93, 100, 100, 100), 393, 3, f7),
        gap((100, 100, 100, 92, 90, 98, 102, 102, 102, 102), 493, 4, f8),
    ]
    print("Section slack floors", *gaps)
    F = f6 + f7
    C = F + f8
    b = (5 + C) / 5
    assert b == Q("2.7020954") < Q("2.7021")
    assert C > 7
    print("Cutoff", b)

    floor = Q("2.70")
    assert 6 > F and 5 < c6 + c7 and 4 > c6
    assert (c6 + c7 - 5) / c8 < 4
    scores = (
        6 + F - 4 * floor + (6 - F) * (1 - floor / c8),
        6 + c6 + c7 - 4 * floor + (5 - c6 - c7) * (1 - floor / c8),
        6 + c6 - 3 * floor + (4 - c6) * (1 - floor / c6),
        9 - 3 * floor,
    )
    assert max(scores) < 1
    print("Short schedule margin", 1 - max(scores))


if __name__ == "__main__":
    main()
