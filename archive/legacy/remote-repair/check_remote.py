"""Finite tests for the change of frame and the arithmetic exceptions."""

from fractions import Fraction as Q
from math import factorial, gcd, isqrt


def mass():
    limit = 2048
    phi = list(range(limit + 1))
    for p in range(2, limit + 1):
        if phi[p] == p:
            for a in range(p, limit + 1, p):
                phi[a] -= phi[a] // p
    for n in range(1, limit + 1):
        ds = {d for d in range(1, isqrt(n) + 1) if n % d == 0}
        ds |= {n // d for d in ds}
        # Psi(n/g) / g = phi(n/g) / n.
        assert sum(phi[n // g] for g in ds) == n
    return limit


def residues():
    kernels = lifts = chains = 0
    for d in range(1, 26):
        for a in range(d):
            for b in range(d):
                if gcd(a, b, d) > 1:
                    continue
                points = [
                    (x, y)
                    for x in range(d)
                    for y in range(d)
                    if (a * x + b * y) % d == 0
                ]
                assert len(points) == d
                assert set(points) == {(t * b % d, -t * a % d) for t in range(d)}
                kernels += 1
        for p in range(1, d + 1):
            modulus = factorial(p)
            e = gcd(d, modulus)
            for v in range(d):
                count = sum((v + modulus * t) % d == 0 for t in range(d))
                assert count == (e if v % e == 0 else 0)
                lifts += 1
    for d in range(2, 513):
        values = [gcd(d, factorial(p)) for p in range(1, d + 1)]
        for j in range(d.bit_length()):
            h = 1 << j
            if d <= h:
                continue
            first = next(e for e in values if e * e >= d * h)
            for e in set(values):
                if e * e >= d * h:
                    assert e % first == 0
                else:
                    assert (e + h) ** 2 <= 4 * d * h
                chains += 1
    return kernels, lifts, chains


def scales():
    checked = 0
    for t in (1, 2, 4, 8, 16, 32):
        # tau=1/t. Short vectors at scales tau and tau/2 would have
        # determinant less than (sqrt(2)+1/sqrt(2))/16 < 1.
        assert Q(9, 2) < 16**2
        for h in (1, 2, 4, 8, 16):
            for g in range(1, 12):
                # Test rational shears of the integer lattice. Only check the
                # packing implication where the shortest-vector test passes.
                for n in range(4):
                    # (x,y) = (i, n*i/4 + j)
                    small = False
                    points = 0
                    for i in range(-h, h + 1):
                        for j in range(-2 * h, 2 * h + 1):
                            if i == j == 0:
                                continue
                            z = n * i + 4 * j
                            if 16 * i * i < t and t * z * z < 1:
                                small = True
                            if abs(i) * g <= h and abs(z) * t * g <= 4 * h:
                                points += 1
                    if not small:
                        # Radius R=h/(g sqrt(t)); N<= (8R+1)^2<= (12R)^2
                        # for nonempty boxes at minimum distance 1/4.
                        assert points * t * g * g <= 144 * h * h
                        checked += 1
    return checked


def forced():
    checked = 0
    # Each profile is uniform on its support of binary words of length four.
    # Test every nonempty support of words with at least one selection.
    for support in range(1, 1 << 15):
        words = [v for v in range(1, 16) if support & (1 << (v - 1))]
        first = min(k for k in range(1, 5) if all(v % (1 << k) for v in words))
        # First forced prefix and the divisor-majorant inequality.
        total = sum(12 // k for v in words for k in range(1, 5) if (v >> (k - 1)) & 1)
        assert total * first >= 12 * len(words)
        checked += 1
    return checked


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("Content sums", mass())
    print("Primitive kernels, residue lifts and divisor thresholds", *residues())
    print("Short-vector packing tests", scales())
    print("First forced prefixes", forced())
