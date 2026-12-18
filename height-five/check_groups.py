"""An exact minimum for the pressure on multiples."""

from fractions import Fraction as F
from functools import cache

if not __debug__:
    raise RuntimeError("Enable assertions")

C = F(5)


def smooth(d, primes):
    for p in primes:
        while d % p == 0:
            d //= p
    return d == 1


def cutoff(x):
    n = int(C / x)
    return min(n, int(x * n / (1 - x)))


@cache
def minimum(masks):
    if not masks:
        return 0
    return 1 + min(
        minimum(tuple(row for row in masks if candidate not in row))
        for candidate in masks[-1]
    )


def verify():
    h = 48
    ds = [d for d in range(1, h) if smooth(d, (2, 3, 5, 7))]
    cuts = {F(1, h), F(1)}
    for d in ds:
        cuts.add(F(1, d))
        cuts.add(F(1, 6 * d))
        for n in range(5, 31):
            cuts.add(C / (d * n))
            cuts.update(F(m, d * (m + n)) for m in range(5, 11))
    cells = total = 0
    a = F(1, h)
    for b in sorted(c for c in cuts if a < c <= 1):
        x = (a + b) / 2
        masks = []
        for d in ds:
            if d * x < 1:
                count = cutoff(d * x)
                assert 5 <= count <= 9
                masks.append(tuple(d * m for m in range(1, count + 1)))
        total += (b - a) * minimum(tuple(masks))
        a = b
        cells += 1
    result = F(8, 35) * total
    print(f"{len(ds)} smooth multipliers, {cells} open cells")
    print(f"cost {result} > {F(179, 500)}")
    assert result == F(86310817, 240786000) > F(179, 500)


if __name__ == "__main__":
    verify()
