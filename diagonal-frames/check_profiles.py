"""Exact step-function certificates for the diagonal-frame inequalities."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Use assertions")

LIMIT = 100
SPLITS = 16
FINITELRC = 13

# p=0 omits the divisibility condition.
CASES = (
    (2, 4, 200, [16, 15, 23] + [32] * 4 + [46] * 4 + [66] * 10 + [100] * 50),
    (
        3,
        2,
        200,
        [
            19,
            24,
            23,
            39,
            49,
            60,
            66,
            66,
            58,
            66,
            56,
            66,
            77,
            77,
            89,
            117,
            117,
            133,
            133,
            133,
            133,
            133,
            133,
            133,
            133,
            133,
            112,
            112,
            112,
            112,
            87,
            87,
            32,
            32,
            32,
            32,
        ],
    ),
    (
        5,
        2,
        200,
        [
            15,
            30,
            31,
            30,
            24,
            26,
            26,
            26,
            69,
            72,
            76,
            80,
            80,
            144,
            149,
            154,
            160,
            160,
            160,
            160,
            160,
            160,
            160,
            160,
            160,
            160,
            160,
            160,
            30,
            30,
            21,
            21,
            10,
            10,
        ],
    ),
    (7, 1, 200, [17, 9, 28, 54, 85, 124, 171, 171, 171, 171, 171, 93, 93]),
    (
        0,
        2,
        200,
        [
            0,
            2,
            17,
            10,
            33,
            45,
            38,
            67,
            88,
            100,
            104,
            126,
            175,
            175,
            195,
            200,
            183,
            200,
            200,
            200,
            200,
            200,
            191,
            184,
            146,
            122,
        ],
    ),
    (
        0,
        2,
        500,
        [
            0,
            0,
            8,
            10,
            46,
            58,
            97,
            153,
            205,
            257,
            294,
            376,
            494,
            500,
            507,
            558,
            541,
            602,
            589,
            583,
            565,
            575,
            500,
            451,
            368,
            247,
        ],
    ),
)


def bound_tail(R, den, w, discrepancy=1):
    """Upper trapezoidal sum for int f(t)/t and variation of f(t)/t."""
    integral = F(0)
    variation = F(0)
    prev = F(0)
    demand = F(0)
    for i, weight in enumerate(w):
        assert weight >= 0
        value = F(weight, den)
        a = i + R
        gap = F(R, a * (a + 1))
        demand += min(FINITELRC, a // R) * value * gap
        variation += abs(value * F(R, a) - prev) + value * gap
        prev = value * F(R, a + 1)
        for j in range(a * SPLITS, (a + 1) * SPLITS):
            integral += value * (F(1, j) + F(1, j + 1)) / 2
    variation += prev
    return demand, integral + discrepancy * variation / LIMIT


def sweep(p, R, den, w):
    """Exact maximum and integrated positive excess on (0,LIMIT]."""
    n = len(w)
    last = LIMIT * (R + n) // R
    L = lcm(*range(1, last + 1))
    B = lcm(*range(R, R + n + 1))
    c = p or 1
    d = sum(gcd(c, j) == 1 for j in range(c))
    ONE = d * L * den
    delta = {LIMIT * B: 0}
    carry = w + [0]
    for j in range(n + 1):
        jump = carry[j - 1] - carry[j]
        if not jump:
            continue
        for r in range(1, LIMIT * (R + j) // R + 1):
            if gcd(r, c) > 1:
                continue
            where = (B // (R + j)) * R * r
            delta[where] = delta.get(where, 0) + c * jump * (L // r)
    prev = excess = current = top = 0
    for key in sorted(delta):
        assert 0 < key <= LIMIT * B
        top = max(top, current)
        assert current >= 0
        excess += max(current - ONE, 0) * (key - prev)
        current += delta[key]
        prev = key
    assert prev == LIMIT * B
    return F(top, ONE), F(excess, ONE * B), len(delta)


def main():
    for p, R, den, w in CASES:
        demand, tail = bound_tail(R, den, w)
        top, excess, n = sweep(p, R, den, w)
        scale = F(10, 11) if not p and den == 200 else F(1)
        lower = (demand - excess) * scale
        print(
            f"p={p} bins={len(w)} scale={scale} cuts={n} demand={float(demand):.9f} max={float(top):.9f} tail={float(tail):.9f} excess={float(excess):.9f} lower={float(lower):.9f}"
        )
        assert tail < 1
        if den == 200:
            assert top <= 1 and lower > F(801, 1000)
            assert lower * F(30, 31) > F(774, 1000)
        else:
            assert lower > F(912, 1000)

    test = [
        7,
        10,
        12,
        17,
        18,
        24,
        29,
        30,
        33,
        41,
        45,
        50,
        50,
        56,
        69,
        71,
        73,
        75,
        76,
        78,
        76,
        77,
        71,
        71,
        68,
        67,
        59,
        58,
        48,
        45,
    ]
    demand, tail = bound_tail(2, 100, test, discrepancy=6)
    print(f"pair test demand={float(demand):.9f} tail={float(tail):.9f}")
    assert tail < 1
    taxes = {}
    for p, q in combinations((2, 3, 5, 7, 11, 13, 17, 19, 23, 29), 2):
        for h in (1, p, q, p * q):
            if h not in taxes:
                _, ex, _ = sweep(h, 2, 100, test)
                prob = F(sum(gcd(j, h) == 1 for j in range(h)), h)
                taxes[h] = prob * ex
        lower = demand - sum(taxes[h] for h in (1, p, q, p * q))
        print(f"Q={p * q} lower={float(lower):.9f}")
        assert lower > F(774, 1000)


if __name__ == "__main__":
    main()
