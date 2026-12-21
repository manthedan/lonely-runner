"""Exact minimum costs for sets of multiples in each short smooth fiber."""

from fractions import Fraction as F
from functools import cache

if not __debug__:
    raise RuntimeError("Enable assertions")

H = 48


def smooth(d):
    for p in (2, 3, 5, 7):
        while d % p == 0:
            d //= p
    return d == 1


def cutoff(x):
    n = int(4 / x)
    return min(n, int(x * n / (1 - x)))


@cache
def minimum(masks):
    if not masks:
        return 0
    return 1 + min(
        minimum(tuple(row for row in masks if candidate not in row))
        for candidate in masks[-1]
    )


def main():
    ds = [d for d in range(1, H + 1) if smooth(d)]
    cuts = {F(1, H), F(1)}
    for d in ds:
        cuts.add(F(1, d))
        for n in range(4, 21):
            cuts.add(F(4, d * n))
            cuts.update(F(m, d * (m + n)) for m in range(4, 9))
    cells = total = 0
    a = F(1, H)
    for b in sorted(c for c in cuts if a < c <= 1):
        x = (a + b) / 2
        masks = []
        for d in ds:
            if d * x < 1:
                count = cutoff(d * x)
                assert 4 <= count <= 7
                masks.append(tuple(d * m for m in range(1, count + 1)))
        total += (b - a) * minimum(tuple(masks))
        a = b
        cells += 1
    result = F(8, 35) * total
    print(f"{len(ds)} smooth multipliers, {cells} open cells")
    print(f"cost {result} > 2/5")
    assert result > F(2, 5)


if __name__ == "__main__":
    main()
