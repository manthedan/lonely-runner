"""Test the rational-box lower construction with exact integer arithmetic."""

from fractions import Fraction as F
from math import gcd, isqrt

boxes = 0
directions = 0
for L in (24, 48, 96):
    D = L**16
    N = L**2
    B = (L + 1) * D
    radius = F(1, 4 * L * N)
    for q in range(2, isqrt(L) + 1):
        for r in range(1, q):
            if gcd(r, q) > 1:
                continue
            for s in range(q):
                x = F(r, q)
                y = F(s, q)
                t = (int(D * (x + radius / 2)) + y) / D
                assert radius / 3 < t - x < radius and (D * t) % 1 == y
                centers = set()
                for a in range(1, L + 1):
                    for b in range(L + 1, 2 * L + 1):
                        if gcd(a, b) > 1 or (a * r + b * s) % q:
                            continue
                        v = a + D * b
                        assert B <= v <= 2 * B
                        n = (v * t + F(1, 2)) // 1
                        assert abs(v * t - n) <= F(1, N)
                        z = F(n, v)
                        assert z not in centers
                        assert z.denominator > 2 * L * L
                        centers.add(z)
                assert 8 * q * len(centers) >= N
                boxes += 1
                directions += len(centers)

print("rational boxes", boxes, directions)
