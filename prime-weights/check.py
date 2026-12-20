"""Finite checks for the weighted active-prime score. Python 3.10+."""

from fractions import Fraction as F
from itertools import product
from math import prod


def local_images(p, u):
    # Modulo Z_p in a and p Z_p in l. Unnormalized H_0, H_1 at v=p*u.
    sites = list(product(range(p), repeat=2))

    def mean(values):
        return {
            (x, l): sum(values[(x + i) % p, (l + i * u) % p] for i in range(p))
            * F(1, p)
            for x, l in sites
        }

    def dot(a, b):
        return sum(a[s] * b[s] for s in sites) * F(1, p)

    heads = []
    for j in (0, 1):
        h = {(x, l): int(bool(x) == bool(j)) for x, l in sites}
        e = mean(h)
        f = {s: (h[s] - e[s]) * (s[1] == 0) for s in sites}
        ef = mean(f)
        d = {s: (f[s] - ef[s]) * F(p, p - bool(u)) for s in sites}
        n = {s: h[s] - e[s] - d[s] for s in sites}
        assert all(dot(a, b) == 0 for a, b in ((d, n), (d, e), (e, n)))
        # Pullback by 1/p. Here e is constant in the displayed box.
        a = {s: int(s == (0, 0)) * p * e[0, 0] for s in sites}
        assert dot(a, a) == dot(e, e)
        heads.append((a, d, n))

    a0, d0, n0 = heads[0]
    a1, d1, n1 = heads[1]
    assert all(a1[s] == (p - 1) * a0[s] for s in sites)
    assert all(d1[s] == -d0[s] and n1[s] == -n0[s] for s in sites)
    mu = F(p - (u == 0), p * p)
    assert dot(d0, d0) == mu
    assert F(1, p) - F(2, p * p) <= dot(a0, d0) <= F(1, p)
    return [
        [
            tuple(dot(a, b) for a, b in ((a, aa), (a, dd), (d, aa), (d, dd), (n, nn)))
            for aa, dd, nn in heads
        ]
        for a, d, n in heads
    ]


def compression():
    tests = sites = 0
    for p in (2, 3, 5, 7, 11, 13):
        for u in range(p):
            gram = local_images(p, u)
            sites += p * p
            for v, t in product((-1, 0, 1), range(17)):
                # v=-1 tests the algebra beyond the small negative range.
                lo, hi = F(1, 6) ** v, F(11, 6) ** v
                m, d = (hi + lo) / 2, (hi - lo) / 2
                c = F(t, 8) - 1

                def entry(i, j, gram=gram, m=m, d=d, c=c):
                    a, ad, da, dd, n = gram[i][j]
                    real = n + m * (a + dd) + d * c * (ad + da)
                    # Imaginary coefficient of sin((c-tau)log p).
                    return real, d * (ad - da)

                a00, i00 = entry(0, 0)
                a11, i11 = entry(1, 1)
                x, y = entry(0, 1)
                assert entry(1, 0) == (x, -y)
                assert i00 == i11 == 0
                sq = x * x + (1 - c * c) * y * y
                assert sq < a00 * a11
                if v == 0:
                    assert (a00, a11, x, y) == (1, p - 1, 0, 0)
                # Compression bounds after division by m on the high shell.
                target = 1 + 2 * (m - 1 + d * c) / p
                assert abs(a00 - target) * p**2 <= abs(m - 1) + 4 * abs(d)
                assert abs(a11 / (m * (p - 1)) - 1) <= F(4, p)
                if v == 1:
                    assert sq / (p - 1) <= F(1, p)
                tests += 1
    return sites, tests


def geometric():
    # Raise AM-GM for weights 5/6,1/6 to the sixth power.
    cases = 0
    for a, b in product(range(1, 65), repeat=2):
        assert 6**6 * a**5 * b <= (5 * a + b) ** 6
        cases += 1
    # High shell damping. Test the squared multiplier on every mask.
    damping = 0
    for v, size in product((-1, 0, 1), range(1, 8)):
        m = (F(1, 6) ** v + F(11, 6) ** v) / 2
        for mask in product((0, 1), repeat=size):
            for b in range(sum(mask), size + 1):
                assert prod(m**j for j in mask) / m**b <= 1
                damping += 1
    return cases, damping


def thresholds():
    def log_bounds(x):
        z = (x - 1) / (x + 1)
        assert 0 < z < 1
        j = 32
        partial = 2 * sum(z**i / i for i in range(1, 2 * j, 2))
        return partial, partial + 2 * z ** (2 * j + 1) / ((2 * j + 1) * (1 - z * z))

    y, z = log_bounds(F(11, 6))
    l, u = log_bounds(F(36, 11))
    assert F(357, 1000) < (4 * y - 2) / u <= (4 * z - 2) / l < F(359, 1000)
    assert 2 * y - F(35, 200) * u > F(1004, 1000)
    _, upper = log_bounds(F(11, 3))
    assert F(5, 8) > F(48, 100) * upper


if __name__ == "__main__":
    print("projection sites and compressions", *compression())
    print("geometric comparisons and masks", *geometric())
    thresholds()
    print("both strict thresholds verified")
