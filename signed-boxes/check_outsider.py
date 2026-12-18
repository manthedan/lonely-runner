"""Exact checks for small ratios, Fourier projection and shifted hits."""

from collections import Counter
from fractions import Fraction as Q
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def divisors(n):
    return 2 * sum(n % j == 0 for j in range(1, isqrt(n) + 1)) - int(isqrt(n) ** 2 == n)


def height(a, b):
    return max(a, b) // gcd(a, b)


def ratios():
    boxes = [
        {abs(i + 41 * j) for i in range(-4, 5) for j in range(-5, 6)} - {0},
        {
            abs(3 * i - 7 * j + 101 * k)
            for i in range(-2, 3)
            for j in range(-3, 4)
            for k in range(-2, 3)
        }
        - {0},
        {2**i * 3**j for i in range(6) for j in range(5)},
    ]
    outsiders = [
        set(range(1, 31)),
        {12 * i for i in range(1, 25)},
        {i * i for i in range(1, 30)},
        {k * 2**57 * 3**50 + 1 for k in range(1, 18)},
    ]
    total = 0
    bound_checks = 0
    sum_checks = 0
    for Y in range(2, 23):
        fracs = [
            (a, b) for a in range(1, Y + 1) for b in range(1, Y + 1) if gcd(a, b) == 1
        ]
        counts = Counter()
        for a, b in fracs:
            for u, v in fracs:
                g = gcd(u * b, a * v)
                counts[u * b // g, a * v // g] += 1
                total += 1
        for (u, v), value in counts.items():
            assert value * max(u, v) <= Y * Y * divisors(u) * divisors(v)
            bound_checks += 1
        cut = max(k for k in range(1, Y + 1) if k**5 <= Y * Y)
        for S in boxes:
            high = sum(
                counts[x // gcd(x, y), y // gcd(x, y)]
                for x in S
                for y in S
                if height(x, y) > cut
            )
            for W in outsiders:
                ds = [sum(height(s, w) <= Y for s in S) for w in W]
                D = sum(ds)
                sq = sum(z * z for z in ds)
                assert D * D <= len(W) * sq
                assert sq <= cut * cut * D + high
                sum_checks += 1
    print(
        "Fraction pairs, multiplicity bounds and sum bounds",
        total,
        bound_checks,
        sum_checks,
    )


def projection():
    # T(x)=(1/a) sum_k G(w(x+k)/a). Projecting onto the frequencies
    # divisible by w averages T(x+j/w). This must give G_a(wx).
    # Check every endpoint and complementary open cell for each a,w.
    count = 0
    for N in (7, 10, 13, 16):
        for a in range(1, N):
            period = 2 * N * a

            def hit(num, a=a, period=period):
                return (num + 2 * a) % period <= 4 * a

            for w in range(1, 19):
                # x=m/(2Nw), hence every boundary is at even m.
                kernel = [
                    sum(hit(m + 2 * N * j) for j in range(a)) for m in range(period)
                ]
                for m in range(2 * N * w):
                    value = kernel[m % period]
                    direct = sum(
                        hit(m + 2 * N * (w * k + j)) for k in range(a) for j in range(w)
                    )
                    assert direct == w * value
                    assert value <= 2 and (2 * a >= N or value <= 1)
                    count += 1
    print("Endpoint and open-cell projection checks", count)


def phases():
    # Rational phases for a pair of signed rows. Verify that the shifted
    # hypothesis really makes the lifted count vanish at the central rows.
    count = 0
    for N in (100, 120, 200):
        delta = Q(1, 100)
        for L in (2, 3, 5):
            for phi in ((Q(1, 2), Q(0)), (Q(1, 3), Q(1, 4)), (Q(1, 7), Q(3, 8))):
                for a, b in ((1, 0), (0, 1), (-1, L), (L, 1), (-L, 1), (L, -L)):
                    x = a * phi[0] + b * phi[1]
                    for lam in (Q(1, 4), Q(1, 3), Q(1, 2)):
                        if min(x % 1, (-x) % 1) < lam - delta:
                            continue
                        for r in range(1, N):
                            if not lam - 4 * delta <= Q(r, N) <= lam - 3 * delta:
                                continue
                            for i, j in ((-1, -1), (-1, 1), (0, 0), (1, -1), (1, 1)):
                                y = x + (a * i + b * j) * delta / (2 * L)
                                assert min(y % 1, (-y) % 1) > Q(r, N)
                                count += 1
    assert count > 0
    print("Shifted exclusion checks", count)


if __name__ == "__main__":
    ratios()
    projection()
    phases()
