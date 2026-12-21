"""Rational arithmetic in the partner bounds and the lower shift."""

from fractions import Fraction as F
from math import isqrt, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

c, W = F(1, 3), F(24, 35)
k, beta = F(3, 2), F(1, 2)
epsilon, gamma = F(1, 30), F(7, 13)
primes = [p for p in range(11, 10001) if all(p % q for q in range(2, isqrt(p) + 1))]
R = prod(1 + F(1, p * (p - 1)) for p in primes) / (1 - F(1, 10000))
assert R < 1 + epsilon
assert beta == W - F(13, 70)
assert F(17, 11) * 22 == 24 + 6 + 4
assert W * (1 - F(11, 816)) == F(23, 34)
assert c - 2 * F(6, 17) * F(2, 9) == F(3, 17)
assert F(1, 70) / (4 * W) == F(1, 192)
assert F(1, 18 * 70) == F(1, 1260)
assert k > beta and beta - W / 3 < k - 1
x = gamma / (beta * (2 - gamma * epsilon))
assert x == F(420, 773) < 1 / k
assert beta * (2 - gamma * epsilon) - gamma / x == 0
B = (1 + gamma - beta * x) / k
assert B == F(25460, 30147)
assert W * B == F(40736, 70343)
assert c / (1 + W * B / 3) == F(70343, 251765)
print("Shift", x, "and lower coefficients", B, W * B)
print("Partner and tail constants passed")

# The two reflected intervals. Divide lengths and prices by the original D.
C0, C1 = F(8, 5), F(5, 3)
assert c / C0 == F(5, 24) and c / C1 == F(1, 5)
assert c / (3 * C1) == F(1, 15)
assert C0 - F(1, 3) == F(19, 15)
mu = [F(a, 35) for a in (24, 6, 4, 1)]
rho = [1, F(4, 5), F(6, 7), W]
b = sum(m / (1 + 100 * max(0, F(19, 15) * t - 1)) for m, t in zip(mu, rho))
assert b == F(189061, 1362445) < F(1, 7)
cost = F(1, 2 * 7 * 6)
assert cost == F(1, 84)
beta = W - max(1 - F(1, 6), 13 - F(35, 6)) / 70
delta = 1 - (k + cost - beta)
assert beta == F(7, 12) and delta == F(1, 14)
r = W / 3
sigma = F(18, 125)
cut = 1 - delta - (beta - r) * epsilon - sigma * r
base = sigma * (C1 - 1 - r)
assert cut > beta
assert (base - delta) / (cut - beta) == -F(2628, 94657) < 0
w = F(3, 40)
assert base / cut == F(19872, 278407) < w
P = 1 + r * (1 - w)
P7 = P - F(3, 4) * (C1 - P)
assert P == F(212, 175) and P7 == F(87, 100)

r5, r7 = F(2, 7), F(4, 15)
k7 = k - F(2, 5)
assert k7 == F(11, 10)
assert k7 / 2 + r7 < P7
u = (sigma * (C1 - P7) + r7 / 2 * (1 + epsilon) * w) / k7
assert u == F(9379, 82500) < F(1, 8)
print("Missing width bounds", w, "and", F(1, 8))

P2 = P + mu[2] * F(3, 8) / 3
P25 = P2 - F(3, 2) * (C1 - P2)
P27 = P2 - F(3, 4) * (C1 - P2)
assert (P2, P25, P27) == (F(429, 350), F(79, 140), F(179, 200))


def phi(h, a, v):
    assert a + v <= F(1, 3) and gamma >= F(1, 2)
    return h + a * max(0, 1 - h) + v * max(0, F(1, 2) - h)


h0, h5, h7 = P2, F(107, 280), F(377, 440)
assert phi(h0, r, mu[2] / 3) == P2
assert phi(h5, r5, F(1, 21)) == P25
assert phi(h7, r7, 0) == P27
bound = W * (h0 + h5 / 4 + h7 / 6)
assert bound == F(38651, 38500) > 1
print("Two-interval lower bound on H/D", bound)
