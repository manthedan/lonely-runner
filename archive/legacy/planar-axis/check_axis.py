"""External partner counts in the planar progression."""

from collections import Counter
from math import gcd, isqrt
from random import Random


def divisors(n):
    small = [i for i in range(1, isqrt(n) + 1) if n % i == 0]
    return small + [n // i for i in reversed(small) if i * i < n]


def check(a, b, i, j, v, t, g, counts):
    assert gcd(a, b) == 1 and 1 <= i <= j
    m = max(abs(a) * i, abs(b) * j)
    rows = [
        (x, y, a * x + b * y)
        for x in range(-i, i + 1)
        if x
        for y in range(-j, j + 1)
        if a * x + b * y > 0
    ]
    r = t * g
    small = sum(w <= r for x, y, w in rows)
    assert (small - 2 * i) * m <= 12 * i * j * r
    divs = divisors(v)
    for d in divs:
        h = gcd(d, b)
        divisible = [(x, y) for x, y, w in rows if w % d == 0]
        assert all(x % h == 0 for x, y in divisible)
        assert len(divisible) * d * h <= 2 * i * d + 4 * i * j * h
        counts["divisor tests"] += 1
    hits = [(x, y, w) for x, y, w in rows if max(v, w) <= t * gcd(v, w)]
    if m > 2 * i * j * t * t:
        if hits:
            x0, y0, _ = hits[0]
            assert all(x0 * y == y0 * x for x, y, _ in hits)
            assert len(hits) <= 2 * i
            counts["nonempty high cases"] += 1
    else:
        assert not hits or v <= 4 * i * j * t**3
        bound = (
            2 * i * m * g + 12 * i * j * r * g + len(divs) * (2 * i * g + 4 * i * j) * m
        )
        assert len(hits) * m * g <= bound
    counts["external tests"] += int(all(v != w for x, y, w in rows))
    counts["partner tests"] += len(rows)


def main():
    rng = Random(1031)
    counts = Counter()
    for _ in range(6000):
        i = rng.randint(1, 9)
        j = rng.randint(i, 2 * i + 1)
        a = rng.randint(-70, 70)
        b = rng.randint(-130, 130)
        if gcd(a, b) != 1:
            continue
        v = rng.randint(1, 2500)
        check(a, b, i, j, v, rng.randint(1, 75), rng.randint(1, 70), counts)
    for i in range(1, 10):
        for j in range(i, 3 * i + 2):
            for a, b in ((1, 0), (0, -1), (100_003, -1), (-1, 100_003)):
                check(a, b, i, j, abs(a) or abs(b - 1), 4, 3, counts)
    assert counts["nonempty high cases"] > 0 and counts["external tests"] > 0
    for k, v in sorted(counts.items()):
        print(k, v)


if __name__ == "__main__":
    main()
