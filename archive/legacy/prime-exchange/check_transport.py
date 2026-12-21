"""Exact branches of the simultaneous lift, including the two gcd tests."""

from fractions import Fraction
from math import gcd, prod


def val(n, p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def inverse():
    tested = branches = 0
    for v in range(1, 18):
        for w in range(1, 18):
            g = gcd(v, w)
            for ps in ((2,), (3,), (5,), (2, 3), (2, 5), (3, 5), (2, 3, 5)):
                q = prod(ps)
                m = prod(p ** val(g, p) for p in ps)
                for n in range(q):
                    for nn in range(q):
                        ok = (v // g * nn - w // g * n) % q == 0
                        lifts = []
                        for j in range(m):
                            for k in range(q):
                                a = n + k * v - j * (v // m)
                                b = nn + k * w - j * (w // m)
                                if a % q == b % q == 0:
                                    assert (
                                        v // g * (b // q) - w // g * (a // q)
                                        == (v // g * nn - w // g * n) // q
                                    )
                                    lifts.append((m * k - j) % (m * q))
                        assert len(lifts) == len(set(lifts)) == m * int(ok)
                        branches += len(lifts)
                        tested += 1
    return tested, branches


def mark(n, v, level):
    d = gcd(n, v)
    return d, n // d % level


def forward():
    cases = lifts = irregular = 0
    for ps in ((2,), (3,), (5,), (2, 5), (5, 11)):
        q = prod(ps)
        for level in (1, 3, 4, 7):
            if gcd(level, q) > 1:
                continue
            for v in range(1, 31):
                for w in range(1, 31):
                    ev = [val(v, p) for p in ps]
                    ew = [val(w, p) for p in ps]
                    strict = all(a > b for a, b in zip(ev, ew))
                    if not strict and ev != ew:
                        continue
                    g = gcd(v, w)
                    m = prod(p**a for p, a in zip(ps, ew))
                    for l, ll in ((1, 1), (1, 7), (-7, 1), (13, -7), (5, -13), (7, 11)):
                        d0 = v // g * ll - w // g * l
                        if gcd(q, d0) > 1 or gcd(gcd(l, v) * gcd(ll, w), q) > 1:
                            continue
                        d, r = mark(l, v, level)
                        e, s = mark(ll, w, level)
                        first = (q * d, r) if strict else (d, q * r % level)
                        second = e, q * s % level
                        bad = 0
                        for j in range(m):
                            n = q * l + j * (level * v // m)
                            nn = q * ll + j * (level * w // m)
                            assert v // g * nn - w // g * n == q * d0
                            if (
                                mark(n, v, level) != first
                                or mark(nn, w, level) != second
                            ):
                                bad += 1
                            lifts += 1
                        assert bad <= 2 * m * sum(Fraction(1, p) for p in ps)
                        irregular += bad
                        cases += 1
    return cases, lifts, irregular


if __name__ == "__main__":
    assert __debug__
    t, b = inverse()
    c, l, i = forward()
    print(f"Inverse tests {t}, compatible lifts {b}")
    print(f"Forward tests {c}, shifts {l}, exceptional prescriptions {i}")
