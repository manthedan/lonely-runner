"""Check the signed affine transfer in both coordinates by exact integration."""

from collections import Counter
from fractions import Fraction as Frac
from itertools import pairwise, permutations
from math import ceil, floor, gcd, lcm


def hits(speeds, n, t):
    raw = {}
    top, bot = t.numerator, t.denominator
    for v in speeds:
        m = (2 * v * top + bot) // (2 * bot)
        if n * abs(v * top - m * bot) <= bot:
            raw[v] = m
    winners = {v: m for v, m in raw.items() if all(u * m % v for u in speeds if u < v)}
    return raw, winners


def tests(x, y, winners):
    signed = min(13, 2 * max(len(winners) - 2, 0)) - 4
    return (
        1,
        signed * int(x in winners and y in winners),
        int(y in winners and len(winners) >= 3),
    )


def ordinary(speeds, n, stats):
    """Use only original target breakpoints, with an integer common denominator."""
    unit = n * lcm(*speeds)
    cuts = {0, unit}
    for v in speeds:
        for index in range(v):
            for side in (-1, 1):
                cuts.add(((index * n + side) * (unit // (n * v))) % unit)
    result = Counter()
    for a, b in pairwise(sorted(cuts)):
        raw, winners = hits(speeds, n, Frac(a + b, 2 * unit))
        stats["target cells"] += 1
        for x, y in permutations(raw, 2):
            g = gcd(x, y)
            d = (x * raw[y] - y * raw[x]) // g
            if 4 * n * abs(d) < max(x, y) // g:
                continue
            for index, value in enumerate(tests(x, y, winners)):
                result[x, y, d, index] += (b - a) * value
    return {key: Frac(val, unit) for key, val in result.items() if val}


def verify_third(x, y, z, i, j, lift, d, raw, n, source, stats):
    """Test (7) against the numerators of an actual triple at the target."""
    g = gcd(x, y)
    core = gcd(g, z)
    ax = (y * raw[z] - z * raw[y]) // core
    by = (z * raw[x] - x * raw[z]) // core
    cz = (x * raw[y] - y * raw[x]) // core
    k = gcd(ax, by, cz)
    signed = k if cz < 0 else -k
    a, b, e = ax // signed, by // signed, -cz // signed
    assert a and b and e > 0 and a * x + b * y == e * z
    assert a * raw[x] + b * raw[y] == e * raw[z]
    u = g // core
    assert e % u == 0 and (e // u) * k == d
    low = a * i + b * j
    assert gcd(e // u, low) == 1
    phase = Frac(low, e)
    assert phase == Frac(g * raw[z] - lift * z, g * d)
    q = phase.denominator
    assert not e % q and not q % (e // u) and not u % (e // q)
    assert n * d * abs(z * source - phase) <= 1
    stats["triple identities"] += 1
    stats["nonintegral shift"] += bool((lift * z) % g)
    stats["reduced cofactor"] += q != e


def transformed(speeds, n, stats):
    """Independently partition xi using all hitting endpoints on a fixed branch."""
    result = Counter()
    for x, y in permutations(speeds, 2):
        g = gcd(x, y)
        xx, yy = x // g, y // g
        height, big = max(xx, yy), max(x, y)
        ratio = Frac(min(xx, yy), height)
        r = Frac(height, n)
        for sign in (-1, 1):
            i = (-sign * pow(yy, -1, xx)) % xx
            j = (sign + yy * i) // xx
            correction = -sign if x > y else sign
            center = Frac(i, x) if x > y else Frac(j, y)
            for d in range(ceil(r / 4), floor(2 * r) + 1):
                left = max(-r / d, (-r / d - correction) / ratio)
                right = min(r / d, (r / d - correction) / ratio)
                if left >= right:
                    continue
                assert -4 <= left < right <= 4
                factor = Frac(d, big * height)
                for lift in range(g):
                    base = d * center + Frac(lift, g)
                    lo, hi = base + left * factor, base + right * factor
                    cuts = {left, right}
                    for v in speeds:
                        for m in range(floor(v * lo), ceil(v * hi) + 1):
                            for side in (-1, 1):
                                xi = (Frac(n * m + side, n * v) - base) / factor
                                if left < xi < right:
                                    cuts.add(xi)
                    for a, b in pairwise(sorted(cuts)):
                        xi = (a + b) / 2
                        s = center + xi / (big * height)
                        t = d * s + Frac(lift, g)
                        raw, winners = hits(speeds, n, t)
                        assert raw[x] == d * i + lift * xx
                        assert raw[y] == d * j + lift * yy
                        assert xx * raw[y] - yy * raw[x] == sign * d
                        assert d * max(abs(xi), abs(xi * ratio + correction)) <= r
                        for index, val in enumerate(tests(x, y, winners)):
                            result[x, y, sign * d, index] += (b - a) * factor * val
                            if index == 1:
                                stats["positive test cells"] += val > 0
                                stats["negative test cells"] += val < 0
                        stats["affine cells"] += 1
                        if y not in winners:
                            continue
                        for z in winners:
                            if z != y and x * raw[z] != z * raw[x]:
                                verify_third(x, y, z, i, j, lift, d, raw, n, s, stats)
    return {key: val for key, val in result.items() if val}


def test_permutations(speeds, n, stats):
    """The translate average is invariant even when individual means change."""
    for x, y in permutations(speeds, 2):
        g = gcd(x, y)
        xx, yy = x // g, y // g
        h, big = max(xx, yy), max(x, y)
        if g < 2 or h < 6 * n:
            continue
        for sign in (-1, 1):
            i = (-sign * pow(yy, -1, xx)) % xx
            j = (sign + yy * i) // xx
            center = Frac(i, x) if x > y else Frac(j, y)
            for xi in (Frac(-1, 3), Frac(0), Frac(1, 3)):
                source = center + xi / (h * big)
                rows = {}
                first = []
                for move in range(g):
                    sums = [0] * g
                    for d in range(ceil(Frac(h, 4 * n)), ceil(Frac(h, 2 * n))):
                        values = []
                        for lift in range(g):
                            t = d * (source + Frac(move, g)) + Frac(lift, g)
                            raw, winners = hits(speeds, n, t)
                            assert x in raw and y in raw
                            value = tests(x, y, winners)[1]
                            values.append(value)
                            sums[lift] += value
                            if move:
                                assert value == rows[d][(lift + d * move) % g]
                                stats["translate permutations"] += 1
                        if not move:
                            rows[d] = values
                    if move:
                        assert sum(sums) == sum(first)
                        stats["changed individual sums"] += sums != first
                    else:
                        first = sums


if __name__ == "__main__":
    stats = Counter()
    for n, speeds in (
        (11, (3, 6, 14, 18, 21, 27, 41, 53, 72, 102, 147)),
        (13, (16, 28, 29, 47, 54, 76, 93, 123, 151, 202, 219, 267)),
        (17, (11, 21, 44, 69, 83, 101, 114, 133, 169, 189, 202, 241, 257, 322)),
    ):
        expected = ordinary(speeds, n, stats)
        actual = transformed(speeds, n, stats)
        assert actual == expected
        stats["nonzero integral entries"] += len(actual)
        stats["nonzero entries of signed test"] += sum(key[-1] == 1 for key in actual)
        test_permutations(speeds, n, stats)
    assert all(value > 0 for value in stats.values())
    for field in sorted(stats):
        print(field, stats[field])
