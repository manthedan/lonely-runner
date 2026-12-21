"""Exact finite examples for splitting events and charging centers."""

from functools import cache
from itertools import product
from math import gcd, lcm


def split_events():
    instances = partitions = 0
    for v in range(1, 41):
        ds = tuple(i for i in range(1, v + 1) if v % i == 0)
        if len(ds) > 8:
            continue
        size = {d: sum(gcd(x, v) == d for x in range(v)) for d in ds}
        for bits in product((0, 1), repeat=len(ds)):
            f = dict(zip(ds, bits, strict=True))
            if not f[1] or any(f[d] > f[e] for d in ds for e in ds if d % e == 0):
                continue
            for mask in product((0, 1), repeat=len(ds) - 1):
                events = [d for d, use in zip(ds[1:], mask, strict=True) if use]
                k = len(events)
                all_bits = (1 << k) - 1
                hist = [0] * (1 << k)
                for d in ds:
                    hits = sum(1 << j for j, e in enumerate(events) if d % e == 0)
                    hist[hits] += f[d] * size[d]
                # zeta[J] is the weight of points whose entire hit set lies in J.
                zeta = hist[:]
                for j in range(k):
                    for i in range(1 << k):
                        if i & (1 << j):
                            zeta[i] += zeta[i ^ (1 << j)]
                total = zeta[all_bits]
                pairs = [a * zeta[all_bits ^ i] for i, a in enumerate(zeta)]
                assert max(pairs) <= v * hist[0]
                direct = sum(
                    a * b * (1 << (k - (i | j).bit_count()))
                    for i, a in enumerate(hist)
                    if a
                    for j, b in enumerate(hist)
                    if b and not i & j
                )
                assert sum(pairs) == direct
                two = sum(a << (k - i.bit_count()) for i, a in enumerate(hist))
                four = sum(a << (2 * (k - i.bit_count())) for i, a in enumerate(hist))
                assert (direct << (2 * k)) >= two * four
                cost = sum(a * i.bit_count() for i, a in enumerate(hist))
                # Raise Jensen's lower bound to the integer total.
                assert (v * hist[0]) ** total << (3 * cost) >= total ** (2 * total)
                instances += 1
                partitions += 1 << k
    print("event systems", instances, "partitions", partitions)


@cache
def inequality(i, j, b2, scale):
    # M=2i/scale, C=2j/scale, b=b2/2, scale is even.
    if i == 0:
        return True
    return (j * scale) ** i << (3 * b2 * scale // 2) >= i ** (2 * i)


def systems():
    speeds = (2, 3, 4, 6, 9, 12, 18, 36)
    N = len(speeds)
    L = lcm(*speeds)
    at = [tuple(v for v in speeds if n % (L // v) == 0) for n in range(L)]
    checked = repeated = 0
    for pattern in product(range(3), repeat=N):
        label = dict(zip(speeds, pattern, strict=True))
        A = {v for v in speeds if label[v] == 1}
        S = {v for v in speeds if label[v] == 2}
        for b2 in (2, 3, 4, 6, 12):
            if any(w % v == 0 and 2 * w <= b2 * v for w in S for v in A):
                continue
            mass = charge = load = local = 0
            for rows in at:
                if not rows:
                    continue
                competitors = [v for v in rows if v in S]
                if not competitors or 2 * competitors[0] > b2 * rows[0]:
                    charge += L // rows[0]
                v = next((v for v in rows if v in A), None)
                if v is None:
                    continue
                h = sum(2 * w <= b2 * v for w in competitors)
                mass += L // v
                load += h * (L // v)
                local += (h == 0) * (L // v)
                repeated += h >= 2
            assert 2 * load <= b2 * L * len(S)
            assert local <= charge
            assert inequality(mass, charge, b2, N * L)
            checked += 1
    print("center systems", checked, "center cases with multiple competitors", repeated)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    split_events()
    systems()
