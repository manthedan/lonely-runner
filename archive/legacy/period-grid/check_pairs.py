"""Exact examples for the translated pair calculation. Run with Python 3."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import pairwise, product
from math import ceil, floor, gcd, lcm

N = 21
V = (2, 3, 4, 6, 8, 9, 10, 12, 15, 18)
ZERO = F(0)


def keep(v, u):
    return not any(w < v and u * w % v == 0 for w in V)


def positive(x):
    return max(ZERO, x)


def overlap(v, w, x):
    a, b = F(1, N * v), F(1, N * w)
    return positive(min(a, x + b) - max(-a, x - b))


@lru_cache(None)
def drift(v, w, x, length):
    """Overlap averaged over the difference of two uniforms in [0,length]."""
    if not length:
        return overlap(v, w, x)
    lengths = (F(2, N * v), F(2, N * w), length, length)
    y = x + sum(lengths) / 2
    value = ZERO
    for subset in product((0, 1), repeat=4):
        shift = sum(a * b for a, b in zip(lengths, subset))
        value += (-1) ** sum(subset) * positive(y - shift) ** 3
    return value / (6 * length**2)


def integral_on_triangles(v, w, x, length):
    """Independently integrate two linear factors on each piece by Simpson."""
    a, b = F(1, N * v), F(1, N * w)
    cuts = {-length, ZERO, length}
    for s, t in product((-1, 1), repeat=2):
        y = x + s * a + t * b
        if -length < y < length:
            cuts.add(y)
    cuts = sorted(cuts)

    def integrand(y):
        return overlap(v, w, x - y) * (length - abs(y)) / length**2

    return sum(
        (r - l) * (integrand(l) + 4 * integrand((l + r) / 2) + integrand(r)) / 6
        for l, r in pairwise(cuts)
    )


@lru_cache(None)
def reps(v, w, n):
    """Mask-product sum for numerator determinant n."""
    g = gcd(v, w)
    a, b = v // g, w // g
    x = (-pow(b, -1, a)) % a
    z = (1 + b * x) // a
    return sum(keep(v, x * n + a * t) and keep(w, z * n + b * t) for t in range(g))


def pair(v, w, shift, length):
    ell = lcm(v, w)
    radius = (F(1, N * v) + F(1, N * w) + length) * ell
    center = shift * ell
    full = equal = raw = ZERO
    for n in range(ceil(center - radius), floor(center + radius) + 1):
        phi = drift(v, w, F(n, ell) - shift, length)
        contribution = reps(v, w, n) * phi
        full += contribution
        if n == center:
            equal += contribution
        else:
            raw += gcd(v, w) * phi
    return full, equal, raw


def check_geometry():
    counts = [0, 0]
    for v, w in product(V, repeat=2):
        ell = lcm(v, w)
        for sign, j in product((-1, 1), range(4)):
            length = F(j + 1, 73)
            x = F(sign * j, 97)
            assert drift(v, w, x, length) == integral_on_triangles(v, w, x, length)
            counts[0] += 1
        for shift in (F(-2, 7), F(-1, 17), ZERO, F(1, 91), F(1, 3)):
            direct = equal = ZERO
            for u in range(v):
                if not keep(v, u):
                    continue
                y = (F(u, v) + shift) * w
                for n in range(floor(y) - 1, floor(y) + 3):
                    if keep(w, n):
                        contribution = overlap(v, w, (n - y) / w)
                        direct += contribution
                        if n == y:
                            equal += contribution
            assert pair(v, w, shift, ZERO)[:2] == (direct, equal)
            counts[1] += 1
        assert all(reps(v, w, n) == reps(v, w, n + ell) for n in range(ell))
    print("Triangular integrals and lifted pair identities", *counts)


def check_progressions():
    total = 0
    for v, w in product(V, repeat=2):
        ell = lcm(v, w)
        for r, d in product((F(-7, 18), ZERO, F(5, 12), F(3, 20)), range(1, 8)):
            a = (ell * r).numerator
            q = (ell * r).denominator
            g = gcd(q, d)
            step, slope = q // g, a * d // g
            orbit = r.denominator // gcd(r.denominator, d)
            for b in (-12, -3, -1, 1, 2, 6, 10):
                totals = [
                    reps(v, w, (b + a * d * j) // q)
                    for j in range(orbit)
                    if (b + a * d * j) % q == 0
                ]
                if b % g:
                    assert not totals
                    continue
                j0 = (-b // g * pow(slope, -1, step)) % step
                n0 = (b + a * d * j0) // q
                assert gcd(n0, slope) == gcd(b // g, slope)
                assert step * len(totals) == orbit
                avg = F(sum(reps(v, w, n0 + slope * t) for t in range(ell)), ell)
                assert F(sum(totals), orbit) == avg / step
                total += 1
    print("Affine determinant progressions", total)


@lru_cache(None)
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in range(1, n) if n % d == 0)


def check_projections():
    grids = signs = 0
    for r, length in product((F(5, 12), F(-7, 18)), (ZERO, F(1, 100), F(2, 9))):
        s = r.denominator
        totals = []
        for j in range(s):
            totals.append(
                {(v, w): pair(v, w, j * r, length) for v, w in product(V, repeat=2)}
            )
        complete = {}
        excluded = {}
        for d in range(1, s + 1):
            orbit = range(0, s, gcd(s, d))
            complete[d] = excluded[d] = ZERO
            for vw in product(V, repeat=2):
                full, equal, raw = [
                    sum(totals[j][vw][i] for j in orbit) / len(orbit) for i in range(3)
                ]
                assert 0 <= full - equal <= raw <= F(4, N * N)
                complete[d] += full
                excluded[d] += equal
                grids += 1
        previous = (ZERO, ZERO)
        for bound in range(1, s + 1):
            coeff = {
                d: sum(mobius(k) for k in range(1, bound // d + 1))
                for d in range(1, bound + 1)
            }
            for order in range(1, s + 2):
                assert sum(a for d, a in coeff.items() if d % order == 0) == int(
                    order <= bound
                )
            projections = tuple(
                sum(a * values[d] for d, a in coeff.items())
                for values in (complete, excluded)
            )
            assert all(x >= y for x, y in zip(projections, previous))
            if s % bound:
                assert projections == previous
            previous = projections
            signs += 1
        assert previous == (complete[s], excluded[s])
    print("Averaged nonzero grids and signed projections", grids, signs)


if __name__ == "__main__":
    check_geometry()
    check_progressions()
    check_projections()
