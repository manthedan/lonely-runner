"""Finite arithmetic tests for unequal anchor levels."""

from fractions import Fraction
from itertools import pairwise, product
from math import gcd
from random import Random


def paired_mass(assignments, bands):
    """All densities are integer multiples of 1/size."""
    n = len(assignments)
    projs = []
    for m, mask in enumerate(bands):
        sums = [
            sum(
                1
                for w, b in enumerate(assignments)
                if b == m and (w & mask) == (v & mask)
            )
            for v in range(n)
        ]
        size = sum(1 for w in range(n) if w & mask == 0)
        projs.append([s * (n // size) for s in sums])
    a = sum(
        n * projs[m][v]
        for v, t in enumerate(assignments)
        for m in range(len(bands))
        if m <= t
    )
    b = sum(sum(row) ** 2 + sum(u * u for u in row) for row in zip(*projs))
    assert 2 * a == b
    return a


def nesting():
    rng = Random(20261220)
    cases = nonzero = strict = 0
    for _ in range(178):
        d = rng.randrange(2, 7)
        masks = [(1 << j) - 1 for j in range(d + 1)]
        assignments = [rng.randrange(-1, d + 1) for _ in range(1 << d)]
        a = paired_mass(assignments, masks)
        for q in [2, 3, 5, 7]:
            colors = [rng.randrange(q) for _ in assignments]
            b = sum(
                paired_mass(
                    [m if i == c else -1 for m, i in zip(assignments, colors)], masks
                )
                for c in range(q)
            )
            assert a <= q * b and b <= a
            cases += 1
            nonzero += a != 0
            strict += 0 < b < a
    print("pairings, nonzero, off color", cases, nonzero, strict)


def ordp(a, p):
    assert a != 0
    h = 0
    while a % p == 0:
        a //= p
        h += 1
    return h


def restored(l0, gamma, u):
    for r in range(gamma):
        if all(
            (r - (u // p ** ordp(u, p)) * l0) % p ** ordp(gamma, p) == 0
            for p in [2, 3, 5, 7, 11]
            if gamma % p == 0
        ):
            return r
    raise AssertionError


def rank(v, d):
    assert v % d == 0
    return sum(1 for a in range(1, v + 1) if a % d == 0 and (a % 4 != 1 or a == v))


def recovery():
    p, q = 2, 3
    states = admitted = loss = rankrise = base = 0
    for high in range(6, 61, 6):
        for low in range(1, 16):
            if gcd(high, low) > 1:
                continue
            c0 = pow(-low, -1, high)
            c1 = (1 + low * c0) // high
            for gamma in range(1, 12):
                a, b = high * gamma, low * gamma
                for l0 in range(gamma):
                    for s, r, h, sgn in product([1, 11], [3, 5], [2, 7], [-1, 1]):
                        i, j, k = sgn * r * p, h * q, p * q

                        def nums(
                            u, l0=l0, gamma=gamma, c0=c0, c1=c1, s=s, high=high, low=low
                        ):
                            ell = restored(l0, gamma, u)
                            return (
                                s * u * c0 + high * ell,
                                s * u * c1 + low * ell,
                                ell,
                            )

                        n, m, ell = nums(i)
                        nj, mj, _ = nums(j)
                        states += 1
                        if gcd(b, mj) % q == 0:
                            continue
                        if gcd(a, nj) % (q * q) == 0:
                            continue
                        if gamma % r == 0 and (
                            (s * i // r * c0 + high * ell) % r == 0
                            or (s * i // r * c1 + low * ell) % r == 0
                        ):
                            continue

                        u, v, _ = nums(k)
                        d = a // gcd(a, u)
                        f = b // gcd(b, v)
                        d0 = a // gcd(a, n)
                        f0 = b // gcd(b, m)
                        assert a * v - b * u == s * k * gamma
                        assert a % (q * d) == 0 and q * d % d0 == 0 and f % f0 == 0
                        assert rank(a, q * d) <= rank(a, d0)
                        assert rank(b, f) <= rank(b, f0)
                        admitted += 1
                        loss += d % d0 != 0
                        rankrise += rank(a, d) > rank(a, d0)
                        base += r == q
    print(
        "states, admitted, changed, higher rank, present",
        states,
        admitted,
        loss,
        rankrise,
        base,
    )


def disp(a, b):
    x, m = a
    y, n = b
    return (x * n - y * m) // gcd(x, y)


def centers():
    agree = matched = up = exception = 0
    for q in [2, 3, 5, 7, 11]:
        points = []
        for d in range(1, 15):
            for i in range(d):
                if gcd(i, d) == 1:
                    points.append([(d * j, i * j) for j in range(1, 33 // d + 1)])
        for bs, zs in product(points, repeat=2):
            if bs == zs:
                continue
            b = bs[0]
            z = zs[0]
            if disp(b, z) % q != 0:
                continue
            agree += 1
            clean = [v for v in bs if gcd(*v) % q]
            other = [v for v in zs if gcd(*v) % q]
            for low, third in product(clean, other):
                assert ordp(low[0], q) == ordp(third[0], q)
                assert disp(low, third) % q == 0
                matched += 1
            for a in [(q**2, q), (q**3, 2 * q), (q**2, 0)]:
                if ordp(a[0], q) <= ordp(b[0], q):
                    continue

                if disp(a, z) * disp(a, b) == 0:
                    continue
                assert disp(a, b) % q == 0 and disp(a, z) % q == 0
                up += 1
        for bs, zs in product(points, repeat=2):
            if zs == bs or disp(bs[0], zs[0]) % q == 0:
                continue
            for w in zs[1:]:
                exception += disp(bs[0], w) % q == 0
    print(
        "agreements, choices, higher anchor, exceptions", agree, matched, up, exception
    )


def tails():
    intervals = nonzero = one = extreme = 0
    for n in [8, 12, 16]:
        for width in [Fraction(1, 3), Fraction(3, 2), Fraction(7, 6)]:
            delta = width / n
            ends = {Fraction(0), Fraction(1)}
            for v in range(7, 7 + 13 * n, 13):
                for k in range(v):
                    ends.update([((k + delta) / v) % 1, ((k - delta) / v) % 1])
            ends = sorted(ends)
            sums = {q: [0, 0, 0] for q in (2, 3, 5, 7, 11)}
            for l, r in pairwise(ends):
                t = (l + r) / 2
                hits = []
                for v in range(7, 7 + 13 * n, 13):
                    k = (2 * t.numerator * v + t.denominator) // (2 * t.denominator)
                    if (
                        abs(t.numerator * v - k * t.denominator) * delta.denominator
                        < delta.numerator * t.denominator
                    ):
                        hits.append((v, k))
                x = len({Fraction(k, v) for v, k in hits})
                for q, weights in sums.items():
                    d = len({Fraction(k, v) for v, k in hits if gcd(k, v) % q == 0})
                    if d >= 2:
                        weights[0] += (r - l) * d * d
                        weights[1] += (r - l) * x * x
                        weights[2] += (r - l) * d * x
                        extreme += x > d
                    one += d == 1 and x >= 3
                intervals += 1

            for q, (a, b, c) in sums.items():
                assert a <= 8 * width * width / (q * q)
                assert c * c <= a * b
                nonzero += a > 0
    print("intervals, nonzero, one center, excess", intervals, nonzero, one, extreme)


if __name__ == "__main__":
    nesting()
    recovery()
    centers()
    tails()
