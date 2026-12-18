"""Exact checks for the incidence and inversion formulas and the selection of a speed range."""

from fractions import Fraction as Q
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def mu(n):
    ans = 1
    for p in range(2, n + 1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            ans *= -1
    return ans


def layers():
    # A dual primitive point imposes the congruence layer n.
    # Count the available residues in the D-1 transverse coordinates.
    total = 0
    for D, n in product((3, 4, 5), range(1, 19)):
        density = sum(Q(mu(a), a ** (D - 1)) for a in range(1, n + 1) if n % a == 0)
        count = sum(gcd(*x, n) == 1 for x in product(range(n), repeat=D - 1))
        total += n ** (D - 1)
        assert count == density * n ** (D - 1)
    return total


def inversion():
    # Restrict a compact test to positive integer multiples of a nonzero point.
    # The coefficient at j survives a finite Mobius sieve exactly when (j,M)=1.
    checks = 0
    for size in (7, 32, 60, 137):
        indices = range(1, size + 1)
        f = {j: Q((-1) ** j * (size + 1 - j), size) for j in indices}
        h = {a: sum(f[b] for b in indices if b % a == 0) for a in indices}
        for M in (1, 2, 6, 30, 210, 2310, 30030):
            for a in indices:
                lhs = sum(
                    mu(b) * h[a * b] for b in range(1, size // a + 1) if M % b == 0
                )
                rhs = sum(f[a * j] for j in range(1, size // a + 1) if gcd(j, M) == 1)
                assert lhs == rhs
                checks += 1
        for a in indices:
            assert f[a] == sum(mu(b) * h[a * b] for b in range(1, size // a + 1))
    return checks


def dual_points():
    # A nondiagonal horizontal basis B has entries 1/a,1/(ab),0,1/b.
    # Its speed row times B is (7,19). Check the primal-dual pairing
    # after vertically rescaling by reciprocal factors 1/T and T.
    total = 0
    vectors = list(product(range(-2, 3), repeat=3))
    for a, b, T in product((3, 7), (2, 11), (1, 5)):
        N = a * b
        t = Q(13, 37)
        for u, v, n in vectors:
            x, y = Q(u, a) + Q(v, N), Q(v, b)
            z = N * ((7 * u + 19 * v) * t + n) / T
            for i, j, k in vectors:
                if gcd(i, j, k) != 1:
                    continue
                xi = a * i - k * t * (7 * a)
                eta = b * j - i - k * t * (19 * b - 7)
                tau = Q(T * k, N)
                assert x * xi + y * eta + z * tau == u * i + v * j + n * k
                total += 1
    return total


def bands():
    # The constant (2k+3) is deliberately loose in the general argument.
    tests = 0
    speeds = (1, 2, 4, 5, 7, 8, 12, 16, 21, 35, 60, 113)
    H = 4
    endpoint = {v: 1 << (v.bit_length() - 1) for v in speeds if v >= H}
    for mask in range(1, 1 << len(speeds)):
        labels = [v for j, v in enumerate(speeds) if mask >> j & 1]
        ranks = sorted(
            set(endpoint.values()),
            key=lambda a: (-sum(a <= v < 2 * a for v in labels), a),
        )
        for k in (1, 2):
            partners = [
                (v, w)
                for v, w in product(labels, repeat=2)
                if min(v, w) * 2**k > max(v, w, H)
            ]
            for J in (1, 2, 4):
                chosen = {H, *ranks[:J]}
                missed = 0
                for v, w in partners:
                    a = H if v < H else endpoint[v]
                    assert (
                        min(v, w) * 2 ** (k + 1) >= a and max(v, w) <= 2 ** (k + 1) * a
                    )
                    missed += a not in chosen
                assert missed * J <= (2 * k + 3) * len(labels) ** 2
                tests += 1
    return tests


if __name__ == "__main__":
    print("Transverse residues", layers())
    print("Finite Mobius sieves", inversion())
    print("Primal and dual pairings", dual_points())
    print("Speed band selections", bands())
