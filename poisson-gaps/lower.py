"""Check the finite kernel proof and its constants, with exact arithmetic."""

from fractions import Fraction as Q
from itertools import accumulate, combinations, product

HEIGHTS = (
    3,
    4,
    4,
    3,
    1,
    0,
    -1,
    -3,
    -5,
    -6,
    -6,
    -6,
    -4,
    0,
    3,
    5,
    6,
    5,
    6,
    6,
    5,
    1,
    -2,
    -4,
    -6,
    -6,
    -5,
    -3,
    -2,
    -1,
    0,
    2,
    3,
    4,
    3,
    1,
)
K = [sum(x * y for x, y in zip(HEIGHTS, HEIGHTS[d:])) for d in range(len(HEIGHTS) + 1)]
D = 24 * 174


def check():
    assert K == [
        573,
        515,
        375,
        190,
        -6,
        -189,
        -340,
        -440,
        -474,
        -433,
        -325,
        -171,
        0,
        151,
        249,
        293,
        293,
        261,
        200,
        111,
        13,
        -74,
        -130,
        -151,
        -142,
        -112,
        -74,
        -37,
        -7,
        17,
        35,
        44,
        40,
        28,
        13,
        3,
        0,
    ]
    assert K[12] == 0 and max(K[12:]) == 293
    assert all(K[i] <= 174 * (i - 12) for i in range(12, 37))
    assert all(-K[i] <= 174 * (12 - i) for i in range(7, 13))
    costs = [K[0] + 293 + 2 * max([0] + [-k for k in K[7 + i : 13]]) for i in range(8)]
    assert costs == [1814, 1814, 1732, 1516, 1208, 866, 866, 866]
    assert all(c <= 174 * (12 - i) for i, c in enumerate(costs))
    half = Q(1, 2)
    integral = Q(K[0] + 2 * sum(K[1:12]), 48)
    assert integral == -Q(2023, 48)

    def bound(g):
        return half - integral / D - (g - half) ** 2 / 2

    g = Q(151, 100)
    assert bound(g) > Q(1, 25_000)
    assert bound(Q(151003, 100000)) > Q(1, 100_000)
    root_squared = 1 - 2 * integral / D
    assert root_squared == 1 + Q(2023, 100224)
    assert (Q(151004, 100000) - half) ** 2 < root_squared
    freq = (Q(1, 25000) - Q(1, 50001)) / (50000 - half)
    assert freq > Q(4, 10**10)
    variation = sum(abs(K[i + 1] - K[i]) for i in range(12)) + 2 * D * (g - half)
    assert variation / D < Q(5, 2)
    assert bound(g) - (1 + variation / D) / 10**5 > 0
    print("Verified all 37 kernel values, the marking bounds and the gap constants")


def finite():
    # Supplemental checks of (3). The test is scaled by 2400 in
    # distance. Include distances just above and below the cutoffs.
    def test(t):
        i, j = divmod(t, 100)
        if t < 1200:
            return (100 - j) * K[i] + j * K[i + 1]
        if t <= 3624:
            return 174 * (t - 1200)
        return 0

    count = 0
    for gaps in product(
        (
            1,
            7,
            100,
            299,
            501,
            700,
            701,
            920,
            1199,
            1200,
            1201,
            1560,
            1800,
            1950,
            3624,
            3625,
        ),
        repeat=4,
    ):
        points = list(accumulate(gaps, initial=0))
        lhs = sum(test(v - u) for u, v in combinations(points, 2))
        rhs = 174 * sum(t - 1200 for t in gaps if t <= 3624)
        assert lhs >= rhs
        count += 1
    print(f"Checked the finite pair inequality on {count} lists")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check()
    finite()
