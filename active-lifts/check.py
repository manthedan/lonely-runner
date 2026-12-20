"""Finite checks for mixed lifted edges and prime-residue paths."""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import gcd, lcm
from random import Random


def floor(x):
    return x.numerator // x.denominator


def residue(x, p):
    assert x.denominator % p
    return x.numerator * pow(x.denominator, -1, p) % p


def lifts():
    rng = Random(297)
    count = aligned = 0
    for r1, r2, q in permutations((3, 5, 7, 11, 13, 17), 3):
        sigma = r1 * r2
        for _ in range(32):
            y = F(rng.randrange(1, 1009), 1009)
            k1, k2 = rng.randrange(r1), rng.randrange(r2)
            m = k1 + r1 * ((k2 - k1) * pow(r1, -1, r2) % r2)
            assert m % r1 == k1 and m % r2 == k2 and 0 <= m < sigma
            u = (m + y) / sigma
            I = floor(q * u)
            v = q * u - I
            us = u + F(rng.randrange(-101, 102), 103)
            vs = q * us - I
            f = sigma * us - m
            for K, r, other in ((k1, r1, r2), (k2, r2, r1)):
                x = (y + K) / r
                L = (m - K) // r
                assert other * u - x == L
                i = floor(q * x)
                b = q * x - i
                lp = floor(other * v)
                assert other * v - b == lp
                assert other * I == i + q * L - lp
                xs = other * us - L
                bs = other * vs - lp
                assert q * xs - bs == i and r * xs - K == f
                assert residue(vs, q) == -I % q
                assert residue(bs, q) == -i % q
                if xs.denominator % r:
                    assert residue(f, r) == -K % r
                    aligned += 1
                count += 1
    projected = 0
    for b in range(1, 90):
        for r in (2, 3, 5, 7, 11):
            hist = Counter()
            for a in range(b):
                if gcd(a, b) == 1:
                    x = F(a * r % b, b)
                    assert x.denominator == b // gcd(b, r)
                    hist[x] += 1
                    projected += 1
            assert max(hist.values()) <= gcd(b, r)
    return count, aligned, projected


def legs():
    stats = [0, 0, 0]
    for q1, q2, h1, h2 in permutations((2, 3, 5, 7, 11), 4):
        for u in (F(1, 13), F(5, 17), F(1, h1), F(1, h1 * h2)):
            i1, i2 = floor(q1 * u), floor(q2 * u)
            b = u.denominator
            for j1 in range(h1):
                for j2 in range(h2):
                    x1 = (q1 * u - i1 + j1) / h1
                    x2 = (q2 * u - i2 + j2) / h2
                    m = lcm(x1.denominator, x2.denominator)
                    assert m % b == 0
                    assert q2 * h1 * x1 - q1 * h2 * x2 == q1 * (i2 - j2) - q2 * (
                        i1 - j1
                    )
                    assert gcd(q2 * h1, q1 * h2) == 1
                    bad = 0
                    for q, h, x, z, i, j in (
                        (q1, h1, x1, x2, i1, j1),
                        (q2, h2, x2, x1, i2, j2),
                    ):
                        assert (h * x + i - j) / q == u
                        if m // b % h:
                            assert m % h
                            assert residue(q * u - i, h) == -j % h
                        else:
                            assert x.denominator % h == 0
                            assert (m // h) % z.denominator == 0
                            bad += 1
                    stats[bad] += 1
    assert min(stats) > 0
    return stats


def square():
    rng = Random(102)
    checks = 0
    for _ in range(160):
        n, m, j = rng.randrange(3, 16), rng.randrange(3, 14), rng.randrange(5, 20)
        a = [{i for i in range(m) if rng.randrange(3)} for _ in range(n)]
        u = [{i for i in range(j) if rng.randrange(3) == 0} for _ in range(n)]
        pairs = sum(
            len(a[x] & a[y]) * len(u[x] & u[y]) for x in range(n) for y in range(n)
        )
        lower = 0
        total = 0
        for c in range(m):
            degree = [sum(c in a[x] and d in u[x] for x in range(n)) for d in range(j)]
            lower += sum(degree) ** 2
            total += sum(t * t for t in degree)
        assert total == pairs and j * pairs >= lower
        checks += 1
    return checks


def compose(f, g):
    return f[0] * g[0], f[0] * g[1] + f[1]


def inverse(f):
    return 1 / f[0], -f[1] / f[0]


def evaluate(f, x):
    return f[0] * x + f[1]


def path(primes, rng):
    f = (F(1), F(0))
    steps = []
    for i, q in enumerate(primes):
        carry = rng.randrange(q)
        edge = (F(q), F(-carry))
        f = compose(edge if i % 2 else inverse(edge), f)
        steps.append((q, carry))
    return f, steps


def loop(primes, rng):
    n = len(primes) // 2
    f, a = path(primes[:n], rng)
    g, b = path(primes[n:], rng)
    return compose(inverse(g), f), a, b


def loops():
    rng = Random(105)
    primes = [p for p in range(3, 490) if all(p % d for d in range(2, p))]
    start = matched = intersections = 0
    for l in range(5, 11):
        for _ in range(45):
            p = rng.sample(primes, 8 * l)
            p1, p2 = p[: 4 * l], p[4 * l :]
            loops = [loop(p1, rng), loop(p2, rng)]
            f, g = loops[0][0], loops[1][0]
            assert f[0] != g[0]
            x = (g[1] - f[1]) / (f[0] - g[0])
            y = evaluate(f, x)
            assert y == evaluate(g, x)
            for h in (503, 509, 521, 523):
                if residue(f[0], h) == residue(g[0], h):
                    continue
                assert x.denominator % h and y.denominator % h
                assert (
                    residue(x, h)
                    == (residue(g[1] - f[1], h) * pow(residue(f[0] - g[0], h), -1, h))
                    % h
                )
                intersections += 1
                for _, a, b in loops:
                    for steps, value in ((a, x), (b, y)):
                        d = residue(value, h)
                        for j, (q, I) in enumerate(steps):
                            d = ((q * d - I) if j % 2 else (d + I) * pow(q, -1, h)) % h
                        if steps is a:
                            last = d
                        else:
                            assert d == last
                            matched += 1
            for _, a, _ in loops:
                q, I = a[0]
                if x.denominator % q and y.denominator % q:
                    assert residue(x, q) == -I % q
                    start += 1
    assert start > 100
    return intersections, matched, start


def margins():
    dense = limiting = mixed = 0
    for k in (F(2), F(5, 2), F(3), F(301, 100)):
        for beta in (F(1, 4), F(251, 1000)):
            for t in (F(0), F(1, 50), F(1, 20)):
                zeta = beta - 2 * t
                j = 1 - 2 * t
                rho = 1 - zeta
                g = 2 * (j + rho) - k
                resolution = k + 3 - beta
                assert g > max(0, 6 - resolution)
                assert 2 * (4 - g) - resolution == k - 3 + 5 * beta <= F(127, 100)
                assert rho >= F(749, 1000) > F(74, 100)
                assert 2 * (F(26, 100) + t) < 1
                assert 3 * t < 1
                dense += 1
    for t0 in range(5, 26):
        t = F(t0, 100)
        for delta in [F(0), t / 2, t]:
            rho = delta if delta else max(0, F(1, 4) - 2 * t)
            w = min(rho, t)
            first = 1 - 4 * (t + rho) - 2 * w + 8 * delta
            second = 2 - 1 - 2 * t - 3 * rho - 2 * w + 7 * delta
            assert first > 0 or (t == F(1, 4) and not rho)
            assert second > 0
            limiting += 1
    all_u = equal = 0
    a = F(1, 4)
    for k in (F(2), F(5, 2), F(3)):
        for ci in range(2, 9):
            c = F(ci, 8)
            for Di in range(9 - ci):
                D = F(Di, 8)
                for ei in range(Di + 1):
                    e = F(ei, 8)
                    d = D - e
                    rho = a + c + D
                    r = k - 1 + c + e
                    t = k + 3 - a
                    assert k - 2 * a - d + rho == r + 3 * a
                    assert rho <= 1 + a
                    if d >= 2 * a:
                        g = 2 * (3 * a + rho) - r
                        assert g == 3 - k + c + 2 * D - e >= 4 - k + c
                        assert 4 - g <= k - c and 2 * (4 - g) < t
                        assert g > 6 - t
                        w = 1 + a - rho
                        assert w == 1 - c - D and 2 * w < 1 - c
                        all_u += 1
                    else:
                        for f in (0, a / 2, a):
                            j = 2 * a - d + f
                            s = k - f
                            assert j > 0
                            assert s + j + rho == r + 3 * a + 1
                            g = s + 2 * (j + rho) - 2 * r
                            assert g == 3 + 2 * a - k + f and g > 6 - t
                            assert 2 * (4 - g) - t == k - 7 * a - 2 * f
                            omega = max(0, k - 11 * a - 2 * f)
                            if rho <= 2 * omega:
                                assert k == 3 and rho == j == 2 * a and c == a
                                assert not D and not f
                                equal += 1
                            mixed += 1
    return dense, limiting, all_u, mixed, equal


if __name__ == "__main__":
    print("Lifts", *lifts())
    print("Paths", *legs())
    print("Neighbors", square())
    print("Loops", *loops())
    print("Margins", *margins())
