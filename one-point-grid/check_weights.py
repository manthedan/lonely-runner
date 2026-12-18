"""Exact eight-test certificate, including the entire tail above 128."""

from collections import defaultdict
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Use assertions")

ROWS = (
    (3, 4, 0, F(7, 16), 1),
    (6, 7, 0, F(1, 16), 1),
    (8, 9, 0, F(7, 16), 1),
    (9, 10, 0, F(1, 8), 1),
    (12, 18, 0, F(1), 2),
    (18, 21, 6, F(1), 2),
    (21, 24, 6, F(1, 3), 2),
    (21, 24, 7, F(2, 3), 2),
)


def check():
    stop = 128
    changes = defaultdict(F)
    score = tail = deduction = F(0)
    for a, b, j, w, h in ROWS:
        assert w > 0 and b > a
        if a < 6:
            assert (a, b, j, h) == (3, 4, 0, 1)
            deduction += 2 * w
        elif j:
            assert a >= 18 and h == 2
        else:
            assert h == (2 if a >= 12 else 1)
        score += w * h * (F(6, a) - F(6, b))
        tail += w * (F(6, stop * a) + F(b * b - a * a, 2 * a * b))
        for m in range(1, b * stop // 6 + 1):
            if m != j:
                changes[F(6 * m, b)] += w / m
                changes[F(6 * m, a)] -= w / m

    assert tail < 1 and deduction == F(7, 8)
    changes[F(stop)] += F(0)
    cost = load = last = F(0)
    for x in sorted(changes):
        if x > stop:
            break
        cost += max(0, load - 1) * (x - last)
        load += changes[x]
        last = x
    assert last == stop
    net = score - cost
    assert net == F(131999663, 172972800) > F(3, 4)
    bound = (net + deduction * F(3, 4)) / (1 + deduction)
    assert bound == F(245513063, 324324000) > F("0.7569")
    print(f"{len(ROWS)} tests, tail bound {tail}")
    print(f"score {score}, excess integral {cost}, difference {net}")
    print(f"lower bound {bound} > 0.7569")


if __name__ == "__main__":
    check()
