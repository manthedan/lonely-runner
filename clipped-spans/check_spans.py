"""Finite checks of the local cost and speed comparisons."""

from fractions import Fraction as Q
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def check_area():
    for a, c, lam in product(range(1, 21), repeat=3):
        left, right = max(0, a - lam), max(0, c - lam)
        lo = max(0, abs(a - c) - left - right)
        hi = a + c - left - right
        assert hi**2 - lo**2 == 4 * min(lam, a) * min(lam, c)
    print("Clipped areas", 20**3)


def covers(intervals, lam):
    # Endpoints are integral. Test each open unit cell.
    return all(any(x - r <= s < x + r for x, r in intervals) for s in range(-lam, lam))


def pair_or_core(intervals, lam):
    if any(abs(x) < r - lam for x, r in intervals):
        return True
    return any(
        x <= 0 <= y
        and (a - lam) <= -x
        and (c - lam) <= y
        and abs(a - c) <= y - x <= a + c
        for (x, a), (y, c) in combinations(intervals, 2)
    )


def check_segments():
    choices = [(x, r) for x in range(-5, 6) for r in range(1, 6) if x and abs(x) != r]
    cases = 0
    for size in range(1, 4):
        for intervals in combinations(choices, size):
            for lam in range(1, 5):
                if any(x + r == lam or x - r == -lam for x, r in intervals):
                    continue
                if covers(intervals, lam):
                    assert pair_or_core(intervals, lam), (intervals, lam)
                    cases += 1
    print("Segment covers", cases)


def check_speed():
    for n in range(3001):
        z = Q(n, 3000)
        rhs = (3 * z - 1) * (5 * z**3 + 58 * z**2 - 67 * z + 34)
        assert 15 * (3 - z**2) ** 2 - 169 * (1 + z**2) * (1 - z) == rhs
        if z > Q(1, 3):
            m = (3 - z**2) / 2
            assert m < Q(13, 9)
            assert (2 - m) * (1 - z) / m**2 < Q(30, 169)
            assert (2 - m) / m > Q(5, 13)
    assert 67**2 < 4 * 58 * 34
    assert 1 - 5 * Q(30, 169) == Q(19, 169)
    print("Speed identities", 3001)


if __name__ == "__main__":
    check_area()
    check_segments()
    check_speed()
