"""Exact replay for the shifted interval bounds, Python 3.10+."""

from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")


def load(u, j):
    return sum(
        (
            F(1, d)
            for d in range(2, 41)
            for e in (-1, 0, 1)
            if (4 + u) * d + e * u <= j < 8 * d + e * u
        ),
        F(0),
    )


def main():
    for u, target in enumerate((F(11, 6), F(1), F(5, 6)), 1):
        assert ((4 + u) * 41 - u) >= 4 * 51
        s = F(u, 4)
        price = max(load(u, j) for j in range(200))
        assert price == target
        r = 2 / (1 + s)
        tail = F(3, 2) * (r - 1 / r) + 6 / (50 - s)
        assert tail < target
        print(f"s={s}, maximum on 200 cells {price}, tail bound {tail}")


if __name__ == "__main__":
    main()
