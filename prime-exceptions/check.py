"""Exact checks for a block of exceptional valuations. Python 3.10+."""

from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def elections():
    # At a label with p-valuation above d, the local winner condition
    # on a denominator shell is independent of the unit and of d.
    tests = retained = 0
    for p in (2, 3, 5, 7):
        m = 3 if p == 2 else 2
        candidates = sorted(a * p**j for a in (1, m) for j in range(4))
        for bits in range(1, 1 << len(candidates)):
            speeds = [w for i, w in enumerate(candidates) if bits >> i & 1]
            for b, j in product(range(m), range(1, 4)):
                q = p**j
                # a = x/q + b/m. Among speeds making wa integral we take
                # the first, then impose (7) if this speed has level > d.
                w0 = next((w for w in speeds if w % q == w * b % m == 0), 0)
                for x in range(1, q):
                    if x % p == 0:
                        continue
                    num = x * m + b * q
                    w = next((w for w in speeds if w * num % (q * m) == 0), 0)
                    assert w == w0
                    n = w * num // (q * m)
                    assert bool(n % p) == bool(w0 % (p * q))
                    retained += bool(n % p)
                    tests += 1
    return tests, retained


def projections():
    # Coordinates (x / p^3, l) modulo (Z_p, p Z_p). The coefficient
    # modulo p^2 is p*u. We use unnormalized H_j of height one.
    cases = sites = 0
    for p in (2, 3, 5, 7, 11):
        n = p**3
        points = list(product(range(n), range(p)))
        levels = [next(j for j in range(4) if x * p**j % n == 0) for x, _ in points]
        for u in range(p):
            # Group by translation orbits, over which E takes the mean.
            orbits = []
            for x, l in product(range(p**2), range(p)):
                orbits.append([(x + i * p**2) * p + (l + i * u) % p for i in range(p)])
            assert sorted(i for block in orbits for i in block) == list(range(p * n))
            den = p * (p - bool(u))
            for j in range(4):
                values = [int(k == j) for k in levels]
                a, d, z = ([0] * len(points) for _ in range(3))
                for block in orbits:
                    e = sum(values[i] for i in block)
                    f = [(p * values[i] - e) * (i % p == 0) for i in block]
                    efe = sum(f)
                    for i, y in zip(block, f):
                        a[i] = den // p * e
                        d[i] = p * y - efe
                        z[i] = den * values[i] - a[i] - d[i]
                for v, w in combinations((a, d, z), 2):
                    assert sum(x * y for x, y in zip(v, w)) == 0
                if j == 0:
                    a0, d0, z0 = a, d, z
                    assert sum(x * x for x in a) == den**2
                    mass = F(sum(x * x for x in d), p * den**2)
                    assert mass == F(p - (u == 0), p**2)
                    # U_(1/p) E h_0 with phase removed equals Dh_0.
                    err = sum((x - den * (i == 0)) ** 2 for i, x in enumerate(d))
                    assert err * p <= 3 * den**2
                elif j == 1:
                    assert a == [(p - 1) * x for x in a0]
                    assert d == [-x for x in d0] and z == [-x for x in z0]
                else:
                    assert a == [den * x for x in values]
                    assert not any(d) and not any(z)
                cases += 1
                sites += len(points)
    return cases, sites


def damping():
    # Worst case squared off-diagonal bound C0^2 / p with C0=2.
    # Test the determinant criterion on the damped matrix.
    cases = 0
    for p, j, k in product((2, 5, 11, 19, 53, 101), range(8, 33), range(3, 13)):
        a, eta = F(j, 16), F(1, 2**k)
        b_squared = F(4, p) * eta
        d = 2 * eta
        upper = a + 16 * eta / p
        assert upper > d
        assert (upper - a) * (upper - d) >= b_squared
        cases += 1
    return cases


def overlap():
    # For n active primes the squared matrix entries depend only on the
    # mismatch mask. Clear a common denominator 4^n. Use delta=1/16.
    n = 5
    cases = 0
    for k in (0, 1, 2):
        ball = [mask for mask in range(1 << n) if mask.bit_count() <= k]
        mult = [0] * (1 << n)
        for u, v in product(ball, repeat=2):
            mult[u ^ v] += 1
        assert sum(mult) == len(ball) ** 2
        assert all(d.bit_count() <= 2 * k for d, w in enumerate(mult) if w)
        for c in product(range(5), repeat=n):
            scaled = [
                prod(4 - t if d >> i & 1 else t for i, t in enumerate(c))
                for d in range(1 << n)
            ]
            assert sum(scaled) == 4**n
            hs = sum(a * b for a, b in zip(mult, scaled))
            assert hs * 4**n <= len(ball) ** 2 * 16 ** (2 * k) * prod(
                4 * t + 1 for t in c
            )
            if k == 0:
                assert hs == prod(c)
            cases += 1
    return cases


if __name__ == "__main__":
    print("tested centers and retained winners", *elections())
    print("local projections and sites", *projections())
    print("damping matrices", damping())
    print("orientation bounds", overlap())
