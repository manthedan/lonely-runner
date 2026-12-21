"""Two exact minima for the pressure on multiples."""

from fractions import Fraction as F
from functools import cache

if not __debug__:
    raise RuntimeError("Enable assertions")

C = F(9, 2)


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


def verify(full):
    h, primes, pi, demand = (
        (48, (2, 3, 5, 7), F(8, 35), F(369, 1000))
        if full
        else (96, (2, 3), F(1, 3), F(1, 2))
    )
    ds = [d for d in range(1, h + 1) if smooth(d, primes)]
    cuts = {F(1, h), F(1)}
    for d in ds:
        cuts.add(F(1, d))
        if full:
            cuts.add(F(1, 10 * d))
            for n in range(4, 46):
                cuts.add(C / (d * n))
                cuts.update(F(m, d * (m + n)) for m in range(4, 10))
    cells = total = 0
    a = F(1, h)
    for b in sorted(c for c in cuts if a < c <= 1):
        x = (a + b) / 2
        masks = []
        for d in ds:
            if d * x < 1:
                count = cutoff(d * x) if full else 4
                assert 4 <= count <= 8
                masks.append(tuple(d * m for m in range(1, count + 1)))
        total += (b - a) * minimum(tuple(masks))
        a = b
        cells += 1
    result = pi * total
    print(f"{len(ds)} smooth multipliers, {cells} open cells")
    print(f"cost {result} > {demand}")
    assert result > demand


if __name__ == "__main__":
    verify(full=True)
    verify(full=False)
