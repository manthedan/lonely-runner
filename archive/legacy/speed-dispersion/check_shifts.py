"""Exact period lift, assigned widths and disjoint shifted centers."""

from itertools import product
from math import gcd, lcm


def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def radius(v, n, M):
    return (n % M + 2 * v + 1) % 5


def check(p, a, M):
    base = [x for x in (1, 2, 3, 4, 6, 7, 10) if vp(x, p) <= 1]
    D = [p**a * x for x in base]
    K0 = 1
    K = K0 + vp(M, p) + 1
    r = p**K
    lifts = p ** (a + K)
    d = lcm(*D)
    original = {}
    for v in D:
        for n in range(M * v):
            z = n * (d // v)
            original[z] = max(original.get(z, 0), radius(v, n, M) * (d // v))
            g = gcd(n, v)
            b = v // g
            reduced = n // g % M
            direct = {w: (n * w // v) % M for w in D if n * w % v == 0}
            read = {w: (w // b) * reduced % M for w in D if w % b == 0}
            assert direct == read
    raw = {z * r: width * r for z, width in original.items()}
    exceptional = coincident = disjoint = 0
    for j in range(lifts):
        shifted = {}
        for v in D:
            offset = M * (v // p**a) * j
            for n in range(M * v):
                nnew = (r * n - offset) % (M * r * v)
                assert (nnew + offset) % r == 0
                nread = (nnew + offset) // r % M
                assert nread == n % M
                z = nnew * (d // v)
                shifted[z] = max(shifted.get(z, 0), r * radius(v, nread, M) * (d // v))
        direct = {
            (z - M * j * (d // p**a)) % (M * r * d): width for z, width in raw.items()
        }
        assert shifted == direct
        common = bool(raw.keys() & shifted.keys())
        special = j % p ** (K - K0 - vp(M, p)) == 0
        assert not common or special
        exceptional += special
        coincident += common
        if not special:
            both = raw | shifted
            assert len(both) == 2 * len(raw)
            assert sum(both.values()) == 2 * sum(raw.values())
            disjoint += 1
    assert exceptional * p ** (K - K0 - vp(M, p)) == lifts
    return lifts, exceptional, coincident, disjoint, M * sum(D) * lifts


results = [
    check(p, a, M)
    for p, a, M in product((2, 3, 5), range(3), range(1, 5))
    if a <= 1 or p == 2
]
print("families, shifts, exceptional, shared, regular, lifted numerators")
print(len(results), *map(sum, zip(*results)))
