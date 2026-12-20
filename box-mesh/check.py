"""Exact finite checks of the slice, determinant, mask and harmonic identities."""

from collections import Counter
from fractions import Fraction as Q
from itertools import pairwise, product
from math import gcd, lcm, prod
from random import Random


def det(z, w):
    return z[0] * w[1] - z[1] * w[0]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cross(x, y):
    return tuple(x[i - 2] * y[i - 1] - x[i - 1] * y[i - 2] for i in range(3))


def minors(z):
    return tuple(det(z[i - 2], z[i - 1]) for i in range(3))


def mul(c, z):
    return tuple(c * x for x in z)


def div(z, c):
    return tuple(Q(x, c) for x in z)


def combine(z, a):
    return tuple(dot(t, a) for t in zip(*z, strict=True))


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def primitive(a):
    b = mul(lcm(*(Q(x).denominator for x in a)), a)
    return tuple(int(x) // gcd(*map(int, b)) for x in b)


def check_planes():
    rng = Random(1479)
    tested, carried, wrap, sign = 0, 0, 0, 0
    for s in [(2, 3), (-5, 4), (5, 1), (1, 0)]:
        candidates = []
        for d in range(1, 7):
            for a in product(range(-5, 9), repeat=2):
                v = dot(s, a)
                if 0 < v <= 32 * d and v % d == 0 and gcd(d, *a) == 1:
                    candidates.append((div(a, d), v // d))
        K = s[1], -s[0]
        for _ in range(800):
            z, v = zip(*rng.sample(candidates, 3), strict=True)
            r0 = minors(z)
            if 0 in r0:
                continue
            r = primitive(r0)
            assert dot(r, v) == 0
            b = tuple(lcm(*(x.denominator for x in row)) for row in z)
            d = tuple(rng.choice(divisors(t)) for t in v)
            a = gcd(*(x * y for x, y in zip(r, d, strict=True)))
            D = lcm(*(x * y for x, y in zip(d, b, strict=True)))
            J = tuple(
                tuple(map(int, mul(D // h, row))) for row, h in zip(z, d, strict=True)
            )
            raw = minors(J)
            index = gcd(*raw)
            rp = primitive(raw)
            assert rp == tuple(x * y // a for x, y in zip(r, d, strict=True))
            vp = tuple(x // y for x, y in zip(v, d, strict=True))
            g, gp = gcd(*v), gcd(*vp)
            lam, rem = divmod(index, D * gp)
            assert not rem
            # Index test via the two-minor criterion for membership of kK.
            period = lcm(*(index // gcd(index, det(K, row)) for row in J))
            assert period == lam
            n = tuple(rng.randrange(-10, 11) for _ in range(3))
            before = tuple(x * y for x, y in zip(n, d, strict=True))
            m = cross(v, before)
            mp = cross(vp, n)
            assert m == tuple(h * prod(d) // f for h, f in zip(mp, d, strict=True))
            k = lam * dot(rp, n)
            assert combine(J, mp) == mul(k * gp, K)
            assert a * dot(rp, n) == dot(r, before)
            assert prod(d) ** 2 == prod(prod(d) // h for h in d)
            w = tuple(primitive(row) for row in z)
            c = tuple(gcd(*(int(t * b[i]) for t in row)) for i, row in enumerate(z))
            h = gcd(b[0] * c[1], b[1] * c[0])
            assert h == gcd(b[0], b[1]) * gcd(c[0], c[1])
            assert det(w[0], w[1])
            assert abs(det(w[0], w[1])) % gcd(det(w[0], w[2]), det(w[1], w[2])) == 0
            carried += a > 1
            wrap += lam > 1
            sign += g != gp
            tested += 1
    return tested, carried, wrap, sign


def check_masks():
    rng = Random(839)
    number = nonconstant = slices = 0
    for V in (4, 6, 8, 10, 12, 15):
        divs = divisors(V)
        for _ in range(55):
            v = tuple(rng.choice(divs) for _ in range(3))
            r = primitive(
                tuple(rng.choice([-1, 1]) * rng.randrange(1, 25) for _ in range(3))
            )
            P = gcd(*(a * t for a, t in zip(r, v, strict=True)))
            bound = prod(gcd(r[i - 1], r[i]) * gcd(v[i - 1], v[i]) for i in range(3))
            assert bound % P == 0 and V % P == 0
            selected = []
            expansions = []
            for speed in v:
                dd = divisors(speed)
                values = {d: rng.randrange(2) for d in dd}
                selected.append([n for n in range(V) if values[gcd(speed, n)]])
                coeff = {}
                for d in dd:
                    coeff[d] = values[d] - sum(
                        t for e, t in coeff.items() if d % e == 0
                    )
                expansions.append([(d, t) for d, t in coeff.items() if t])
            exact = Counter(dot(r, n) % V for n in product(*selected))
            predicted = [0] * V
            for row in product(*expansions):
                d, c = zip(*row, strict=True)
                h = gcd(*(a * t for a, t in zip(r, d, strict=True)))
                value, rem = divmod(V**2 * h, prod(d))
                assert rem == 0
                for i in range(0, V, h):
                    predicted[i] += value * prod(c)
            for i, t in enumerate(predicted):
                assert t == exact[i] == predicted[gcd(i, P) % V]
                slices += 1
            assert sum(predicted) == prod(map(len, selected))
            nonconstant += len(set(predicted)) > 1
            number += 1
    return number, nonconstant, slices


def check_centered():
    # Cross-section of the unit cube centered at zero via inclusion-exclusion.
    count = fail_if_zero = 0
    for lengths in product(range(1, 7), repeat=3):
        numer = [0] * (sum(lengths) + 1)
        for mask in product(range(2), repeat=3):
            start = 2 * dot(lengths, mask) - sum(lengths)
            for j in range(len(numer)):
                numer[j] += (-1) ** sum(mask) * max(0, j - start) ** 2
        # The density for widths 2*lengths is numer/(16*prod(lengths)).
        denom = 16 * prod(lengths)
        assert numer[-1] == 0
        assert all(x >= y for x, y in pairwise(numer))
        for stride in range(1, 11):
            lhs = 2 * stride * sum(numer[stride::stride])
            assert lhs <= denom
            fail_if_zero += lhs + stride * numer[0] > denom
            count += 1
    return count, fail_if_zero


def check_averages():
    # Exact sum of squares over all rational rows, via the orthogonal characters.
    orders = records = 0
    for q in range(1, 26):
        for k in (1, 2, 3, 6):
            phi = sum(gcd(t, q) == 1 for t in range(q))
            bins = Counter()
            M = 2 * q + 1
            for u in range(q):
                if gcd(u, q) != 1:
                    continue
                for m in range(-q, q + 1):
                    bins[(m * u % q, u * k % q)] += 1
                    records += 1
            for r in divisors(q):
                squared = sum(
                    x * x for (v, _), x in bins.items() if q // gcd(v, q) == r
                )
                # q*gcd(k,q) admissible unit pairs at most. Each m is fixed mod q.
                assert squared <= q * gcd(k, q) * r * ((M + q - 1) // q) ** 2
                orders += 1
            assert sum(bins.values()) == phi * M
    return orders, records


def check_hits():
    rng = Random(103)
    count = nonempty = imprimitive = 0
    for _ in range(180):
        s = (1, 4)
        z = tuple((rng.randrange(1, 4), rng.randrange(4)) for i in range(3))
        v = tuple(dot(s, row) for row in z)
        g = gcd(*v)
        N = rng.randrange(5, 12)
        intervals = [(rng.choice([-2, -1, 0]), rng.choice([1, 2])) for _ in v]
        # Direct time measure in [0,1), with both lifts of a boundary center.
        total = 0
        for n in product(*(range(speed + 1) for speed in v)):
            lo = max(0, *(Q(N * n[i] + intervals[i][0], N * v[i]) for i in range(3)))
            hi = min(1, *(Q(N * n[i] + intervals[i][1], N * v[i]) for i in range(3)))
            if lo >= hi or 0 in cross(v, n):
                continue
            if combine(z, cross(v, n)) != (0, 0):
                total += hi - lo
        # Independently enumerate the orthogonal plane and its nonzero twists.
        B = 4 * max(v) // (N * g)
        plane = 0
        for a, b in product(range(-B, B + 1), repeat=2):
            h, remainder = divmod(-a * v[0] - b * v[1], v[2])
            m = (a, b, h)
            if remainder or abs(h) > B or 0 in m or combine(z, m) == (0, 0):
                continue
            y = div(mul(N * g, cross(v, m)), dot(v, v))
            lo = max((intervals[i][0] - y[i]) / (N * v[i]) for i in range(3))
            hi = min((intervals[i][1] - y[i]) / (N * v[i]) for i in range(3))
            plane += g * max(0, hi - lo)
        assert plane == total
        count += 1
        nonempty += total > 0
        imprimitive += g > 1
    return count, nonempty, imprimitive


if __name__ == "__main__":
    for test in (check_planes, check_masks, check_centered, check_averages, check_hits):
        print(test.__name__, *test())
