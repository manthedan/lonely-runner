"""Independent finite checks of strict Farey contact and polygon relaxation."""

from fractions import Fraction as F
from itertools import pairwise, product

if not __debug__:
    raise RuntimeError("Use assertions")


def verify(n, xy, cutoff):
    start, end = xy
    q, r = start.denominator, end.denominator
    a, b = start.numerator, end.numerator
    assert b * q - a * r == 1
    x, y = F(q, n), F(r, n)
    speeds = range(1, int(n * cutoff) + 1)
    times = {start, end}
    for m in speeds:
        for k in range(int(start * m), int(end * m) + 2):
            for sign in (-1, 1):
                t = F(n * k + sign, n * m)
                if start <= t <= end:
                    times.add(t)
    times.update((l + h) / 2 for l, h in pairwise(sorted(times)))
    samples = equalities = contacts = 0
    shrink = 1 - F(1, 1000)
    assert (x + y) * shrink > 1
    for t in sorted(times):
        samples += 1
        hits = set()
        for m in speeds:
            k = round(t * m)
            if abs(t * m - k) * n < 1:
                u, v = b * m - r * k, q * k - a * m
                assert u >= 0 and v >= 0
                hits.add(m)
            if abs(t * m - k) * n == 1:
                equalities += 1
        assert hits
        left, right = [], []
        reconstructed = set()
        s = (t - start) / (end - start)
        lo, hi = F(0), F(1)
        for u in range(1 + int(cutoff / x)):
            for v in range(1 + int(cutoff / y)):
                h = u * x + v * y
                if h > cutoff:
                    assert shrink * h > cutoff
                if h == 0 or h > cutoff:
                    continue
                z = (s * h - v * y) / (x * y)
                if z >= 1:
                    left.append((u, v, h))
                    lo = max(lo, (v * y + x * y * shrink) / h)
                elif z <= -1:
                    right.append((u, v, h))
                    hi = min(hi, (v * y - x * y * shrink) / h)
                else:
                    reconstructed.add(u * q + v * r)
        assert hits == reconstructed
        assert lo < hi
        for (u, v, h), (w, z, j) in product(left, right):
            assert h + j <= u * z - v * w
            contacts += h + j == u * z - v * w
    return samples, equalities, contacts


def main():
    totals = [0, 0, 0]
    for n in range(2, 12):
        fractions = sorted({F(a, b) for b in range(1, n + 1) for a in range(b + 1)})
        for pair in pairwise(fractions):
            for cutoff in (F(1), F(4, 3), F(2), F(5, 2)):
                totals = [
                    a + b for a, b in zip(totals, verify(n, pair, cutoff), strict=True)
                ]
    print(
        "Farey samples, equality points with multiplicity, opposite contacts", *totals
    )
    assert all(totals)


if __name__ == "__main__":
    main()
