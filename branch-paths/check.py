"""Finite checks for rational branches and alternating paths.
Requires Python 3.10 or later and assertions enabled.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod


def overlaps():
    # An arc is represented as a set of grid points modulo t.
    # Count ordered pairs of distinct reduced approximants.
    systems = hits = zero = 0
    for t in (17, 37, 71, 127):
        family = {}
        for e in range(1, 13):
            for u in (1, 2, 5):
                for a in range(e):
                    if gcd(e, a) != 1:
                        continue
                    points = {
                        x
                        for x in range(t)
                        if min((x * e - t * a) % (t * e), (t * a - x * e) % (t * e))
                        <= e * u
                    }
                    family.setdefault((e, u), []).append((a, points))
        for ((e, u), first), ((f, v), second) in product(family.items(), repeat=2):
            count = sum(
                len(aa & bb) for a, aa in first for b, bb in second if a * f != b * e
            )
            assert count * t <= 12 * e * f * u * v
            if (u + v) * lcm(e, f) < t:
                assert count == 0
                zero += 1
            systems += 1
            hits += count
    return systems, hits, zero


def prime_power(p, n):
    ans = 1
    while n % p == 0:
        n //= p
        ans *= p
    return ans


def branch_lifts():
    systems = nonunits = edges = defects = translations = 0
    for p in product(range(2, 10), repeat=3):
        mods = [1, 1, 1]
        for prime in (2, 3, 5, 7):
            a = [prime_power(prime, v) for v in p]
            mods[a.index(max(a))] *= max(a)
        sigma = prod(p)
        assert prod(mods) == lcm(*p)
        assert (
            prod(gcd(b, c) for i, b in enumerate(p) for c in p[:i]) % (sigma // lcm(*p))
        ) == 0
        for I in product((0, 1), repeat=3):
            j = sum(
                b * (lcm(*p) // r) * pow(lcm(*p) // r, -1, r)
                for b, r in zip(I, mods, strict=True)
            ) % lcm(*p)
            systems += 1
            nonunits += sigma != lcm(*p)
            for i, pi in enumerate(p):
                w = pi // gcd(j - I[i], pi)
                assert (prod(gcd(pi, p[h]) for h in range(3) if h != i) % w) == 0
                translations += w > 1
                # A projection of n/e0 gives a/e. Check d in (5)
                # and the reduced row denominator e*d in (12).
                for e0 in (5, 8, 14, 21, 25, 45):
                    g = gcd(e0, sigma)
                    a, e = sigma // g - j * (e0 // g), e0 // g
                    assert gcd(a, e) == 1
                    num = a + e * I[i]
                    d = pi // gcd(pi, num)
                    assert (g * w) % d == 0
                    assert pi * e // gcd(num, pi * e) == e * d
                    edges += 1
                    defects += d > 1
    return systems, nonunits, translations, edges, defects


def paths():
    systems = solutions = nontrivial = sharp = 0
    for m in (2, 3, 4):
        for edges in product(range(2, 5), repeat=2 * m):
            a, b = edges[::2], edges[1::2]
            # Qv is integral for Q the accumulated even-step product.
            q = 1
            states = Counter({0: 1})
            for r, s in zip(a, b, strict=True):
                nxt = Counter()
                for v, n in states.items():
                    for i in range(s):
                        nxt[((r * v) % q + i * q)] += n
                states = nxt
                q *= s
            h = states[0]
            g = gcd(prod(a), prod(b))
            assert states.total() == q and g % h == 0
            assert set(states.values()) == {h}
            systems += 1
            solutions += h
            nontrivial += h > 1
            sharp += h == g
    return systems, solutions, nontrivial, sharp


def parameters():
    for m in range(4, 257):
        k = 4 * m + 2
        s = Fraction(1, 10**5 * m**4)
        d = 10 * k * k * s
        w = Fraction(1, 25)
        assert 10 * m * m * d <= Fraction(1, 40) < w
        assert 1 + 2 * s + 2 * w < Fraction(3, 2)
        assert m + w < k / 4
        assert (7 * k * k + 6 * k + 2) * s < d
        assert (4 * k * k + 2) * s < d / 2
        assert k * s < d / 2
        assert 4 * m + 1 <= 2 * m * m
        assert m + (12 * m * m + 2) * d < 2 * m
        assert 2 * k * s <= m * m * d
        assert 2 * w + 3 * s < Fraction(1, 2)
        assert 6 * w + s < Fraction(3, 2)
    return 253


if __name__ == "__main__":
    print("Overlap systems, hits, separated cases", *overlaps())
    print(
        "Lift systems, shared powers, nonintegral translations, projections, nontrivial defects",
        *branch_lifts(),
    )
    print("Paths, solutions, nontrivial kernels, sharp bounds", *paths())
    print("Parameter sets", parameters())
