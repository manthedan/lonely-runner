"""Exact bounded arithmetic for the three elementary prime estimates."""
from fractions import Fraction as F
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

density = F(8, 35)
def wheel(n):
    return sum(gcd(i, 210) == 1 for i in range(1, n + 1))

assert wheel(210) == 210 * density
for j in range(210):
    assert -2 < wheel(j) - density * (j + 1) <= wheel(j) - density * j < 2

primes = [p for p in range(2, 211)
          if all(p % a for a in range(2, isqrt(p) + 1))]
tail = density / 210 + F(4, 210 ** 2)
for q in primes:
    if 3 <= q < 200:
        assert (q - 1) * (sum(F(1, p*p) for p in primes if p > q) + tail) < F(1, 4)
    if 3 <= q < 100:
        assert sum(F(1, p) for p in primes if q < p <= 2*q) <= F(1, 5)
for j in range(6, 30):
    assert (j + 1) * (sum(F(1, p*p) for p in primes if p > j) + tail) < F(3, 8)

assert density + F(4, 200) < F(1, 4)
assert density + F(4, 30) < F(3, 8)
assert density * F(7, 10) + F(4, 100) <= F(1, 5)
print("Prime estimates and discrepancy checked exactly.")
