"""Exact two-edit certificates for the outliers draft."""

import sys
from pathlib import Path
from fractions import Fraction
from itertools import combinations
from math import gcd
from bisect import bisect_left

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(ok, data):
    if not ok:
        raise ValueError(data)


def rows(n, q):
    return [(f, (-pow(f, -1, q)) % q) for f in range(n - q, n) if gcd(f, q) == 1]


def residual(n, q, w, tests):
    # x scaled by 2fw. Hits by w have centers e*n/w, e = -wU mod q.
    for f, u in tests:
        scale = 2 * f * w
        start = f * w if 2 * q < n else 0
        end = 2 * w * (n - q)
        e = (-w * u) % q
        while 2 * f * (n * e - q) < end:
            left, right = 2 * f * (n * e - q), 2 * f * (n * e + q)
            if left > start:
                yield u, start, left, scale
            start = max(start, right)
            e += q
        if start < end:
            yield u, start, end, scale


def covers(n, q, w, arc):
    u, low, high, scale = arc
    e = (-w * u) % q
    # For a connected interval, use the last center whose left end is <=low.
    e += q * ((w * low + q * scale - n * scale * e) // (q * n * scale))
    return w * high <= (n * e + q) * scale


def paired(n, q, w):
    return w % q == 0 and 2 * (w // q) * (n - q) < n


def integral_candidates(n, q, tests):
    f = tests[0][0]
    R = 2 * (n - q) - (f if 2 * q < n else 0)
    limit = (8 * n * q * f) // ((n - 4) * R)
    for w in range(n, limit + 1):
        if paired(n, q, w):
            continue
        arc = next(residual(n, q, w, tests), None)
        check(arc is not None, ("one unpaired", n, q, w))
        _, lo, hi, scale = arc
        limit2 = 2 * q * scale // (hi - lo)
        if limit2 <= w:
            continue
        step = q if 2 * q >= n and w % q != 0 else 1
        for z in range((w // step + 1) * step, limit2 + 1, step):
            if paired(n, q, z) or not covers(n, q, z, arc):
                continue
            if all(covers(n, q, z, p) for p in residual(n, q, w, tests)):
                yield w, z


def half_candidates(n, q, tests):
    # a is odd, relative speed a/2. The nearest integer to ay must stay fixed on each row.
    c = int(2 * q < n)
    d = n - q
    f = tests[0][0]
    possible = []
    for a in range(1, 1 + 8 * q * f // (2 * d - c * f), 2):
        parities = []
        for f, u in tests:
            z = (a * (2 * n * u + c) + n * q) // (2 * n * q)
            error = n * (a * u - q * z)
            if abs(2 * error + c * a) > 4 * q or abs(f * error + a * d) > 2 * q * f:
                break
            parities.append(z % 2)
        else:
            possible.append((a, parities))
    for (a, x), (b, y) in combinations(possible, 2):
        if all(i != j for i, j in zip(x, y)):
            yield a, b


def exceptions():
    for q in range(1, 2048):
        units = [f for f in range(1, 2048) if gcd(f, q) == 1]
        for n in range(max(q + 1, 9), 2048):
            d = n - q
            hi = min(n - 1, 3 * max(n, 4 * d) // 8)
            count = bisect_left(units, hi + 1) - bisect_left(units, d)
            if n < 19 or n * count <= 16 * q:
                yield n, q


def small():
    total = highest = count = 0
    half = {}
    for n, q in exceptions():
        total += 1
        highest = max(highest, n)
        tests = rows(n, q)
        for w, z in integral_candidates(n, q, tests):
            count += 1
            for j in range(1, n):
                if j != q:
                    check(
                        not all(
                            covers(n, j, z, p) for p in residual(n, j, w, rows(n, j))
                        ),
                        ("two holes integral", n, q, j, w, z),
                    )
        for a, b in half_candidates(n, q, tests):
            check((n, a, b) not in half, ("two holes half", n, q, a, b))
            half[n, a, b] = q
    check((total, highest, count) == (4152, 440, 103), (total, highest, count))
    check(
        half == {(9, 11, 13): 2, (9, 1, 5): 6, (10, 13, 15): 2, (14, 63, 69): 6}, half
    )
    print(
        "exceptional n,q",
        total,
        "largest n",
        highest,
        "integral single-hole survivors",
        count,
    )
    print(
        "half survivors n,q,a,b", sorted((n, q, a, b) for (n, a, b), q in half.items())
    )


def prime_cover():
    increments = [j - j // 2 - j // 3 - j // 5 + j // 30 for j in range(30)]
    check(set(increments) == {0, 1} and increments[1:6] == [1] * 5, increments)
    cutoff = 2**16
    bound = 3 * cutoff
    prime = bytearray([1]) * bound
    powers = []
    for p in range(2, bound):
        if not prime[p]:
            continue
        for m in range(p * p, bound, p):
            prime[m] = 0
        if p != 2:
            r = p
            while r < bound:
                powers.append(r)
                r *= p
    powers.sort()
    for x, y in zip(powers, powers[1:]):
        check(y < 2 * x, ("interior ratio", x, y))
    for d in range(2, cutoff):
        i, j = bisect_left(powers, d), bisect_left(powers, 3 * d)
        check(i < j and 3 * powers[i] < 2 * powers[j - 1], ("wrap", d))
    print("odd prime powers", len(powers), "cyclic intervals", cutoff - 2)


def controls():
    # Two half-integer substitutions that pass all the rows at one hole.
    for a, b in [(1, 5), (11, 13)]:
        speeds = [2 * j for j in range(1, 9) if j not in (2, 6)] + [a, b]
        check(oracle.exact_p_N(speeds, 9) > 0, ("two halves", a, b))
    bad = [1, 4, 5, 6, 7, 11, 13]
    check(oracle.exact_L(bad)[0] == Fraction(1, 8), "lower endpoint")
    print("n=8 unpaired equality", oracle.exact_L(bad)[0])
    for n, q, r, a, b, g, equal in [
        (74, 72, 70, 2, 2, 1, True),
        (74, 72, 70, 2, 2, 3, True),
        (74, 72, 70, 3, 2, 1, False),
        (92, 90, 76, 3, 2, 1, False),
    ]:
        speeds = [g * j for j in range(1, n) if j not in (q, r)] + [
            g * a * q,
            g * b * r,
        ]
        p = oracle.exact_p_N(speeds, n)
        check((p == 0) == equal and all(w % (g * n) for w in speeds), speeds)
        print("n,q,r,a,b,g", n, q, r, a, b, g, "strict measure", p)
    # The larger hole can really block a whole unit interval at the smaller one.
    n, q, r, a, b = 92, 90, 76, 3, 2
    for f, blocked in [(21, True), (27, False)]:
        u = (-pow(f, -1, r)) % r
        left, right = Fraction(1, b), Fraction(n - r, f)
        check(
            covers(
                n,
                r,
                a * q,
                (
                    u,
                    left.numerator * right.denominator,
                    right.numerator * left.denominator,
                    left.denominator * right.denominator,
                ),
            )
            == blocked,
            ("cross-block", f),
        )
    ds = [(2, 3), (8, 2)]
    check(
        all(
            all(gcd(2582 - d, f) > 1 for f in range(d, d * k)) and 2 * k * d < 2582
            for d, k in ds
        ),
        "unequal positive gap control",
    )
    print("n=92 unit 21 fully blocked, unit 27 not fully blocked")
    print("n=2582 mixed gap control passed")


if __name__ == "__main__":
    controls()
    prime_cover()
    small()
