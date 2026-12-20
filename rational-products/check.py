"""Finite checks for Products on rational sets. Python 3.10+, assertions enabled."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd

assert __debug__


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mu(n):
    if n == 1:
        return 1
    p = divisors(n)[1]
    return 0 if n % (p * p) == 0 else -mu(n // p)


def projection():
    # First column of r times the orthogonal projection on units.
    entries = idempotent = units = shifts = 0
    for r in range(1, 73):
        d = divisors(r)
        p = [sum(mu(s) * (r // s) for s in d if j % (r // s) == 0) for j in range(r)]
        assert p[0] == sum(gcd(j, r) == 1 for j in range(r))
        entries += r
        for j in range(r):
            assert sum(p[h] * p[(j - h) % r] for h in range(r)) == r * p[j]
            idempotent += 1
            for n in range(r):
                if gcd(n, r) == 1:
                    assert p[j * n % r] == p[j]
                    units += 1
            for s in d[1:]:
                assert sum(p[(j + h * (r // s)) % r] for h in range(s)) == 0
                shifts += 1
    return entries, idempotent, units, shifts


def walks():
    # n/L = n/2. Rounded edges satisfy |j'−nj/2|≤1.
    mod = real = shared = labels = 0
    for r in [5, 7, 11, 12, 16, 21]:
        rows = defaultdict(list)
        xset = list(product(range(r), list(range(5)) + list(range(100, 301, 5))))
        for b, j in xset:
            if j < 100 and r // gcd(r, b) <= 9:
                continue
            for n in range(1, 4):
                if gcd(r, n) != 1:
                    continue
                for jp in range((j * n - 1) // 2, (j * n + 2) // 2 + 1):
                    assert abs(2 * jp - j * n) <= 2

                    rows[(b * n % r, jp)].append(((b, j), n))
                    labels += 1
        paths = defaultdict(list)
        for neighbors in rows.values():
            for (x, n), (z, m) in product(neighbors, repeat=2):
                paths[x, z].append((n, m))
        for ((b, j), z), a in paths.items():
            for (n, m), (k, l) in product(a, repeat=2):
                assert n * l == m * k
                if n != m:
                    shared += 1
                if r // gcd(r, b) > 9:
                    mod += 1
                else:
                    assert j >= 100
                    real += 1
    return labels, mod, real, shared


def pieces():
    origins = ratios = marked = lifted = 0
    tags = (2, 3, 5, 6, 10, 15, 30)
    for q in range(1, 31):
        for m in range(1, 31):
            f = gcd(m, q)
            r = q // f
            for l in divisors(m):
                gp = gcd(q, l)
                assert gcd(m // l, q // gp) == f // gp
                assert gcd(l // gp, q // gp) == 1
                origins += 1
            for m2 in range(1, 31):
                n = m2 // gcd(m2, q)
                h = gcd(m, m2)
                k, l = m2 // h, m // h
                assert (n * r) % k == 0
                ratios += 1
                for d in tags:
                    if m % d:
                        continue
                    delta = sum(mu(b) for b in divisors(d) if m2 % b == 0)
                    assert delta == (gcd(d, m2) == 1)
                    if delta:
                        assert l % d == 0
                    marked += 1
                # m t=s inverse images, second angles form a full coset.
                if q <= 5:
                    for sign in [-1, 1]:
                        s = F(1, q)
                        vals = Counter((m2 * sign * (s + j) / m) % 1 for j in range(m))
                        want = Counter(
                            {(sign * k * s / l + F(i, l)) % 1: h for i in range(l)}
                        )
                        assert vals == want
                        lifted += len(vals)
    return origins, ratios, marked, lifted


def fibers():
    # Exact coset square with rational coefficients and a real phase 1/2.
    cnt = dense = 0
    for l in range(1, 61):
        values = list(range(1, 62))
        coeff = [F((j % 7) - 3, 3) * (-1) ** j for j in values]
        by_class = defaultdict(F)
        for j, c in zip(values, coeff, strict=True):
            by_class[j % l] += c
        expected = sum(x * x for x in by_class.values())
        pairs = sum(
            a * b
            for i, a in enumerate(coeff)
            for j, b in enumerate(coeff)
            if (i - j) % l == 0
        )
        assert pairs == expected
        cnt += 1
        for key in by_class:
            dense += sum(j % l == key for j in values) ** 2
    return cnt, dense


if __name__ == "__main__":
    for check in (projection, walks, pieces, fibers):
        print(check.__name__, check())
