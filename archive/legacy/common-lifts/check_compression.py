"""Exact hit, interval and arithmetic checks for compression.md."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import pairwise
from math import gcd, isqrt, lcm


def is_prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p) + 1))


def usable(d, x, y):
    result = 1
    for p in range(2, d + 1):
        if is_prime(p) and not d % p and d % (p * p) and x * y % p:
            result *= p
    return result


def cross(x, y, z, i, j, l):
    g = gcd(x, y, z)
    return ((y * l - z * j) // g, (z * i - x * l) // g, (x * j - y * i) // g)


def hits(speeds, n, num, den):
    raw = {}
    win = {}
    for v in speeds:
        m = (2 * v * num + den) // (2 * den)
        if n * abs(v * num - den * m) <= den:
            raw[v] = m
            if all(u * m % v for u in speeds if u < v):
                win[v] = m
    return raw, win


def adjacent(speeds, x, y, z, a, b, e, original_z, stats):
    g = gcd(x, y)
    u = g // gcd(g, z)
    c = e // u
    xx, yy = x // g, y // g
    h = max(xx, yy)
    for sign in (-1, 1):
        i = (-sign * pow(yy, -1, xx)) % xx
        j = (sign + yy * i) // xx
        assert xx * j - yy * i == sign
        t = gcd(a, b)
        assert original_z % t == z % t == 0 and gcd(t, e) == 1
        accepted = 0
        for shift in range(g):
            m, n = i + shift * xx, j + shift * yy
            ell = a * m + b * n
            assert gcd(ell, c * (z // gcd(g, z))) == t
            stats["CRT lifts"] += 1
            if gcd(ell, z) != t or (gcd(m, x) > 1 and gcd(n, y) > 1):
                continue
            accepted += 1
            reduced = gcd(ell, e)
            q, l = e // reduced, ell // reduced
            assert gcd(l, q) == 1 and not original_z % gcd(l, z)
            assert all(v * l % z for v in speeds if v < z)
            assert a * (q * m) + b * (q * n) == e * l
            assert x * l != z * q * m and y * l != z * q * n
            assert gcd(*cross(x, y, z, q * m, q * n, l)) == q // c
            stats["preserved adjacent winners"] += 1
        lower = Fraction(g, 2)
        for p in range(3, g + 1):
            if not g % p and is_prime(p):
                lower *= Fraction(p - 2, p)
        assert accepted >= lower
        # Two lifts with deliberately different signs of their offset.
        for change in (-1, 2):
            m, n = i + change * xx, j + change * yy
            ell = a * m + b * n
            q = e // gcd(e, ell)
            assert gcd(ell, c) == 1 and q % c == 0 and e // q <= u
            num, den = (m, x) if x >= y else (n, y)
            assert h * abs(z * num * e - den * ell) <= (abs(a) + abs(b)) * den
            stats["adjacent lifts"] += 1
            stats["reduced denominators"] += q < e


def test_third(speeds, n, snum, sden, x, y, z, w, i, j, l, d, stats):
    """Check all identities on the adjusted lift of the target numerators."""
    old = cross(x, y, z, w * i, w * j, l)
    k = gcd(*old)
    sign = -1 if old[2] > 0 else 1
    a, b, ne = (sign * v // k for v in old)
    e = -ne
    g = gcd(x, y)
    u = g // gcd(g, z)
    assert a * x + b * y == e * z and a and b and e > 0
    assert gcd(a, b, e) == 1
    assert e % u == 0 and k * (e // u) == d
    assert 0 < k * max(abs(a), abs(b), e) * n <= 2 * (max(x, y, z) // gcd(g, z))
    r = gcd(w, k)
    q = w // r
    assert gcd(r, q) == gcd(k, q) == 1 and (e // u) % q == 0
    assert l % r == 0
    m = l // r
    assert gcd(m, q) == 1
    raw, win = hits(speeds, n * r, q * snum, sden)
    assert raw[x] == q * i and win[y] == q * j and win[z] == m
    assert w * n * abs(z * q * snum - m * sden) <= q * sden
    assert cross(x, y, z, raw[x], win[y], win[z]) == tuple(v // r for v in old)
    assert a * i + b * j == (e // q) * m
    assert (k // r) * (e // (q * u)) == d // w
    adjacent(speeds, x, y, z, a, b, e, l, stats)
    stats["triples"] += 1
    stats["both factors nontrivial"] += min(r, q) > 1
    stats["nontrivial cofactor"] += e > q
    stats["common prime left"] += k > r
    stats["discarded first label"] += x not in win


def check(n, speeds, stats):
    assert len(speeds) <= n
    unit = n * lcm(*speeds)
    points = {0, unit}
    for v in speeds:
        for i in range(v):
            for side in (-1, 1):
                points.add(((n * i + side) * (unit // (n * v))) % unit)
    mass = Counter()
    bounds = defaultdict(lambda: Fraction(1))
    changes = defaultdict(Counter)
    for lo, hi in pairwise(sorted(points)):
        stats["cells"] += 1
        num, den = lo + hi, 2 * unit
        raw, win = hits(speeds, n, num, den)
        if len(win) < 3:
            continue
        for x, mx in raw.items():
            for y, my in win.items():
                if x * my == y * mx:
                    continue
                third = [z for z in win if z != y and x * win[z] != z * mx]
                assert len(third) == len(win) - 2
                # Put score 1/(X-2) on each of these completions.
                g = gcd(x, y)
                h = max(x, y) // g
                d = abs(x * my - y * mx) // g
                assert 1 <= d and d * n <= 2 * h
                w = usable(d, x, y)
                (t,) = [
                    t for t in range(w) if not (mx + t * x) % w and not (my + t * y) % w
                ]
                snum, sden = num + t * den, w * den
                i, j = (mx + t * x) // w, (my + t * y) // w
                sr, sw = hits(speeds, n * w, snum, sden)
                assert sr[x] == i and sw[y] == j and (x in win) == (x in sw)
                assert abs(x * j - y * i) == g * (d // w)
                for z in third:
                    test_third(
                        speeds,
                        n,
                        snum,
                        sden,
                        x,
                        y,
                        z,
                        w,
                        i,
                        j,
                        win[z] + t * z,
                        d,
                        stats,
                    )
                mass[x, y] += hi - lo
                bounds[x, y] = max(bounds[x, y], Fraction(h, n * w), Fraction(d, w))
                changes[x, y][Fraction(lo + t * unit, w * unit), w] += 1
                changes[x, y][Fraction(hi + t * unit, w * unit), w] -= 1
                stats["pair lifts"] += 1
                stats["nonzero lift index"] += bool(t)
                stats["compressed to one"] += d == w and d > 1

    for x, y in mass:
        h = max(x, y) // gcd(x, y)
        scale = Fraction(h, n)
        price = Fraction(n**2 * mass[x, y], unit)
        bound = bounds[x, y]
        assert 0 < price <= 4
        level = price * scale / (16 * bound**2)
        active = Counter()
        prev = hit_time = weighted = lifted = good = Fraction(0)
        for s, w in sorted(changes[x, y]):
            values = [v for v, count in active.items() if count]
            width = s - prev
            if values and width:
                midpoint = (prev + s) / 2
                for v in values:
                    # Recheck at a new point using only the projected time.
                    tr, tw = hits(
                        speeds, n, v * midpoint.numerator, midpoint.denominator
                    )
                    assert x in tr and y in tw and len(tw) >= 3
                    d = abs(x * tw[y] - y * tr[x]) // gcd(x, y)
                    assert d and usable(d, x, y) == v
                hit_time += width
                lifted += width * len(values)
                weighted += width * sum(values)
                good += width * (len(values) >= level)
                stats["source cells"] += 1
                stats["overlapping sources"] += len(values) > 1
            active[w] += changes[x, y][s, w]
            assert active[w] in (0, 1)
            prev = s
        assert not any(active.values())
        assert weighted == Fraction(mass[x, y], unit)
        assert hit_time * h**2 <= 4 * bound**2
        assert lifted * (2 * h**2) >= price * scale
        assert good * (8 * h**2) >= price
        stats["pair integrals"] += 1


if __name__ == "__main__":
    stats = Counter()
    check(13, (5, 13, 26, 51, 71, 91, 143, 157, 171, 191, 199, 241, 311), stats)
    check(17, (17, 52, 53, 82, 113, 173, 193, 219, 226, 303, 357, 429, 537, 563), stats)
    check(11, (15, 41, 55, 61, 101, 121, 151, 155, 211, 271, 331), stats)
    assert all(count > 0 for count in stats.values())
    for field in sorted(stats):
        print(field, stats[field])
