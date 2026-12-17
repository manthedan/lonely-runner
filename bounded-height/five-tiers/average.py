"""Check the union bounds and the rational integral for the windows."""

from fractions import Fraction as F
from itertools import pairwise, product


def check_coefficients():
    count = 0
    for f in product(range(3), repeat=4):
        if sum(f) != 4:
            continue
        for a in (1, 2):
            # First five coefficients of the homogeneous factor at X=1.
            poly = [1, 0, 0, 0, 0]
            for s in (-4, -3, -2, -1, 1, 2, 3, 4):
                for _ in range(f[(4 + a * s) % 5]):
                    for i in range(4, 0, -1):
                        poly[i] = (poly[i] + s * poly[i - 1]) % 5
            assert poly[4] != 0
        count += 1
    assert count == 19
    print("Verified both coefficients for", count, "floor words.")


def check():
    check_coefficients()
    tiers = [(F(78, 125), F(67, 48)), (F(63, 100), F(78, 55)), (F(16, 25), F(13, 9))]
    for ell, (x, t) in enumerate(tiers, 2):
        for v, u in ((1, 1), (2, 2), (3, 1)):
            terms = {
                j * (1 << r)
                for j in range(-4, 5)
                for r in range(ell)
                if (v + j * u * (1 << r)) % 5 != 4
            }
            assert all(s == 0 or s % 5 for s in terms)
            assert 0 in terms
            for d in range(4):
                assert sum((v + s * u) % 5 == d for s in terms) == (
                    1 if d == v else ell + 1
                )
        # The combined number of omissions off v is strictly below (17-25x)M.
        assert (ell + 1) * (17 - 25 * x) <= 5
        assert t / (4 + t) < F(4, 15)
    assert F(78, 55) < F(77, 54) < F(10, 7)
    assert F(67, 48) < F(78, 55)
    assert F(13, 9) < F(16, 11)
    rates = [(F(376, 625), F(1, 4))]
    rates.extend((x, t / (4 + t)) for x, t in tiers)
    rates.extend(
        [
            (F(33, 50), F(4, 15)),
            (F(7, 10), F(3, 11)),
            (F(4, 5), F(1, 3)),
            (F(1), F(1, 3)),
        ]
    )
    gain = F(0)
    for (x, y), (u, v) in pairwise(rates):
        assert x < u and F(1, 5) < y <= v <= F(1, 3)
        gain += (u - x) * (y - F(1, 5))
    print("Integral", gain, "margin", gain - F(1, 25))
    assert gain - F(1, 25) == F(48926, 27857878125)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run the checker with assertions enabled")
    check()
