"""Finite checks of the election change, the two divisor counts and the final lift."""

from collections import Counter
from fractions import Fraction
from math import gcd, lcm
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def winners(speeds):
    """Map each center in [0,1) in lowest terms to its winning speed."""
    elected = {}
    for v in sorted(speeds):
        for n in range(v):
            g = gcd(v, n)
            elected.setdefault((n // g, v // g), v)
    return elected


def reduced(v, g):
    z = gcd(v, g)
    return v // z, g // z


def cut(vs, g, bound, j, stats):
    rows = {v: reduced(v, g) for v in vs}
    keep = [v for v, (_, d) in rows.items() if v <= bound and d <= j]
    assert g in keep
    s = lcm(*(rows[v][1] for v in keep))
    c = g // s
    assert c * s == g
    w = [v // c for v in keep]
    assert all(u * c in vs for u in w)
    old = winners(vs)
    new = winners(keep)
    scaled = winners(w)
    assert all(new[z] == v for z, v in old.items() if v in keep)
    for (n, den), v in new.items():
        # The normalized list uses time multiplied by c.
        assert scaled[reduced(c * n % den, den)] * c == v
        stats["centers"] += 1
        prev = old[n, den]
        if prev == v:
            continue
        assert prev < v and prev <= bound
        b, d = rows[prev]
        a, e = rows[v]
        assert e <= j < d
        q = den // gcd(g, den)
        hv = gcd(n * v // den, a)
        hp = gcd(n * prev // den, b)
        assert q * hv == a and q * hp == b
        assert hp * v * e == hv * prev * d
        if d <= j * j:
            stats["strip"] += 1
        elif j * prev**4 <= v**4:
            stats["small ratio"] += 1
        else:
            assert hp**8 > d**3
            stats["large gcd"] += 1

    for v in keep:
        for vp in keep:
            a, d = rows[v]
            _, dp = rows[vp]
            assert a * dp % (v // gcd(v, vp)) == 0
            for r, t in [(1, 1), (v // c, 3), (6, 5), (5, 6)]:
                if (v // c) % r or gcd(r, t) > 1:
                    continue
                z = (v // c) * t // r
                b = z // gcd(s, z)
                assert z * r == v // c * t and b <= a * t
                assert b * dp % (z // gcd(vp // c, z)) == 0
                stats["box"] += 1


def line(vs, rng, stats):
    """Construct an exact line through a majority, then displace its angle."""
    n = len(vs)
    m = 51 * n // 100 + 1
    b = sorted(vs)[m - 1]
    divisors = [d for d in range(1, max(vs) + 1) if sum(v % d == 0 for v in vs) >= m]
    q, g = lcm(*divisors), max(divisors)
    base = rng.choice(divisors)
    d = rng.randint(1, 5)
    r = Fraction(rng.randint(0, base * d), base * d)
    size = max(vs)
    off = Fraction(rng.randint(-3, 3), 8 * size * n * d)
    theta = r + off
    assert (
        sum((v * d * r).denominator == 1 and abs(v * d * off) * n <= 1 for v in vs) >= m
    )
    assert b * d * abs(off) * n <= 1
    rho = Fraction(1, 4 * n)
    for v in vs:
        limit = d * (q // g) * (g // gcd(g, v))
        assert limit % (v * r).denominator == 0
        if limit * (rho + abs(v * off)) < 1:
            assert (abs(v * theta - round(v * theta)) <= rho) == (
                (v * r).denominator == 1 and abs(v * off) <= rho
            )
            stats["lift"] += 1


def main():
    rng = Random(910038)
    stats = Counter()
    for g in range(10, 81):
        for j in (2, 3, 4, 5):
            for _ in range(3):
                vs = set(rng.sample(range(1, 3 * g), 17)) | {g, 2 * g}
                cut(vs, g, rng.randint(g, 3 * g), j, stats)
                line(vs, rng, stats)
                stats["lists"] += 1
    assert (
        min(stats[k] for k in ["strip", "small ratio", "large gcd", "box", "lift"]) > 0
    )
    for key in ["lists", "centers", "strip", "small ratio", "large gcd", "box", "lift"]:
        print(key, stats[key])


if __name__ == "__main__":
    main()
