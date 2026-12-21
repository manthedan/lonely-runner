"""Finite identities for rational shifts, pair lifts and shifted layers."""

from collections import Counter
from itertools import product
from math import gcd, lcm, prod
from random import Random


def projected_shifts():
    tests = 0
    for d in range(1, 50):
        divisors = [l for l in range(1, d + 1) if d % l == 0]
        for L, m in product(divisors, (1, 2, 3, 6, 11)):
            c = m * d // L
            series = (2, 4, 8, 11, 17, 19, 23, 41)
            small = sum(any((j * m * v) % L == 0 for v in series) for j in range(L))
            large = sum(any((j * v) % d == 0 for v in series) for j in range(d))
            assert d * small <= c * L * large
            for v in series:
                A = d // gcd(d, m)
                assert A // gcd(A, v) == d // gcd(d, m * v)
                if (m * v) % d == 0:
                    # No prime away from d can change the numerator gcd.
                    w = v
                    while gcd(d, w) > 1:
                        w //= gcd(d, w)
                    assert (m * v // d) % w == 0
                tests += 1
    return tests


def displacement_mesh():
    tests = 0
    for v, w, Q in product(range(1, 13), range(1, 11), range(1, 10)):
        m = 6
        g = gcd(v, w)
        L = lcm(v, w)
        q = Q // gcd(Q, m * L)
        den = L * q
        counts = Counter()
        zeros = 0
        brute = 0
        for j in range(Q):
            grid = den * m * j
            assert grid % Q == 0
            for i, k in product(range(v), range(w)):
                z = (den * i // v - den * k // w + grid // Q) % den
                counts[z] += 1
                if z == 0 and gcd(i, v) * gcd(k, w) <= 3:
                    zeros += 1
            for i in range(v):
                # Unique aligned partner if the shifted coordinate is a w-grid point.
                s = den * i // v + grid // Q
                if (s * w) % den == 0:
                    k = s * w // den % w
                    brute += gcd(i, v) * gcd(k, w) <= 3
        assert zeros == brute
        assert len(counts) == den
        assert set(counts.values()) == {g * Q // q}
        # A decreasing discrete function at mesh points against its inner sums.
        for r in (2, 3, 7):
            f = lambda j: max(0, 19 - abs(j))
            assert r * sum(f(r * j) for j in range(1, 20)) <= sum(
                f(j) for j in range(19)
            )
        tests += 1
    return tests


def prime_lifts():
    tests = 0
    adjusted = 0
    rng = Random(5541)
    for p in (2, 3, 5, 7):
        m = p + 1
        for b in range(3):
            g0 = p**b
            for a, c in ((1, 1), (2, 3), (3, 2), (1, p), (p, 2 * p + 1)):
                v, w = g0 * a, g0 * c
                g = gcd(v, w)
                assert g == g0
                for n, l in product(range(p), repeat=2):
                    D = (v * l - w * n) // g
                    multiplicity = 0
                    for u, j in product(range(g0), range(p)):
                        shift = m * (u + g0 * j)
                        if (n + a * shift) % p or (l + c * shift) % p:
                            continue
                        multiplicity += 1
                        for z, t in ((v, n), (w, l)):
                            src = (t + (z // g0) * shift) // p
                            part = z
                            while part % p == 0:
                                part //= p
                            assert gcd(src, part) == gcd(t, part)
                            assert (p * src - t) * g0 == z * shift
                    assert multiplicity == (D % p == 0) * g0
                    tests += 1
                    for Q in (3, 4, 5, 11):
                        if Q % p == 0:
                            continue
                        mN = m * p
                        j = rng.randrange(Q)
                        u, jprime = divmod(p * j, Q)
                        lprime = l + w * u * mN
                        Dprime = (v * lprime - w * n) // g
                        assert (Dprime - D) % p == 0
                        assert p * mN * j == mN * jprime + u * mN * Q
                        assert (mN * u) % m == 0
                        adjusted += 1
    return tests, adjusted


def cusp_tests():
    """Exact projections for diagonal period lattices and integral refinements."""
    checks = 0
    for dim, side, radius in product((2, 3, 4), (5, 8, 11), (1, 2)):
        long = side
        T = side ** (dim - 1)
        # Short period 1/T. Each transverse coordinate has period 'side'.
        assert long ** (dim - 1) == T
        projected = sum(
            sum(min(x, long - x) ** 2 for x in v) <= radius**2
            for v in product(range(long), repeat=dim - 1)
        )
        assert projected * T <= prod([2 * radius + 1] * (dim - 1)) * long ** (dim - 1)
        for p in (2, 3, 5, 7):
            for i in range(dim):
                for k in (-2, -1, 1, 2):
                    # The ith basis vector is divided by p in the superlattice.
                    basis_index = tuple(range(-1, dim - 1))
                    offset = tuple((3 * t + 1) for t in range(dim))
                    target_index = tuple(
                        x * (p if j == i else 1) for j, x in enumerate(basis_index)
                    )
                    for j in range(dim):
                        b = p if j == i else 1
                        assert target_index[j] + b * k * offset[j] == b * (
                            basis_index[j] + k * offset[j]
                        )
                    checks += 1
    return checks


if __name__ == "__main__":
    print("projected shifts", projected_shifts())
    print("displacement meshes", displacement_mesh())
    print("prime lifts and changes of representative", prime_lifts())
    print("projected layers and inclusions", cusp_tests())
