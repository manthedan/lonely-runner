"""Rational bounds and finite checks for the divisor estimate."""

from fractions import Fraction as F
from math import factorial as fac


def upper(x):
    scale = 10**20
    return F(-((-x * scale) // 1), scale)


def exp_bounds(x):
    assert 0 < x < 10
    n = 62
    partial = sum(x**j / fac(j) for j in range(n))
    return partial, partial + x**n / fac(n) / (1 - x / F(n + 1))


# Explicit rational enclosures for e, log 2 and exp(Euler gamma).
el, eh = F("2.7182818284590452"), F("2.7182818284590453")
al, ah = F(".6931471805599453"), F(".6931471805599454")
assert el < exp_bounds(F(1))[0] < exp_bounds(F(1))[1] < eh
assert exp_bounds(al)[1] < 2 < exp_bounds(ah)[0]
harm = upper(sum(F(1, j) for j in range(1, 1001)))
assert exp_bounds(harm)[1] < 1782
assert F(".57") * exp_bounds(F(".57"))[0] > 1
H, lam, p0 = F(".128"), F(".744"), F(".872")
assert 1 + ah + F(".57") * (F(".745") / H - 2) < F("3.88")

t7, t8 = F(28193, 9665), F(1665778, 593469)
beta = (8 + t7 + t8) / 5
eps = F(1, 2**13)
slope = 5 / (t7 + t8 - 3)
assert slope == F(28679389425, 15623782232)
assert beta - eps > F(65383, 23947)
assert beta - eps > F(11, 12) * F(1859, 635)
assert slope < F("1.836")
assert slope * eps < F(1, 128)
assert t8 * F(127, 128) > beta
assert F(".988") + 5 * eps < 1
assert (beta - eps - 1) / 2 > p0 and (3 - beta + eps) / 2 < H
assert 1 - 2 * slope * eps > p0 and slope * eps < H
assert beta - eps - 2 > lam and beta - 2 + F(".836") * eps < F(".745")
print("endpoint", beta, "slope", slope)
# Upper bounds in (7), rounding upwards after each step.
b = 1 / (2 * al)
kap = 2 / (el * al)
A, B = [F(1)], [F(1)]
for n in range(1, 80):
    A.append(upper(kap * A[-1] - F(n ** (n - 1), fac(n)) / (eh**n * ah)))
    terms = sum(
        F((h + 1) * (n + 1) ** (n - h), fac(n - h)) * b**h for h in range(n + 1)
    )
    B.append(upper(terms / (el**n * (n + 1))))
assert min(A + B) > 0
for x, k, target, delta in [
    (77, 73, F(".01412"), F(1, 10**7)),
    (83, 79, F(".00905"), F(1, 10**6)),
]:
    ep = F(1, 2**x)
    r = H / 2**k
    c = sum(A[j] * B[k - j] for j in range(k + 1))
    u = sum(A[j] * B[k - j] / 2**j for j in range(k + 1))
    t = r / lam + F("3.88") * F("1.782") * H**2 / (lam * p0) * (eh * ah / 2) ** k * (
        c + F("1.84") * ep / r * u
    )
    assert 32 * t < target
    assert F(9461, 640000) - F(32, 2**20) - target > 96 * 27 * 2 * delta
    print(f"epsilon 2^-{x}, K {k}, 32T <= {upper(32 * t)} < {target}")

# Uniform bound (8) and subsequent numerical estimates.
pi_lower = F("3.14159")
assert (eh / (1 - b) ** 2) ** 2 < 2 * pi_lower * 14**2
assert (eh * ((1 - b) ** -2 - 2) / (2 / (eh * ah) - 1)) ** 2 < 2 * pi_lower * 192**2
z = F("1.404")
assert z**22 > 12**3 and 14 * z * (1 + (1 - 2 / eh) * z / (2 - z)) < 32
assert al * exp_bounds(1 - F(".913") * ah)[0] > 1
assert H**1913 < F(".0196") ** 1000
assert H**1 > F(1, 2**3)
assert ah**3 < F(".578") ** 2
# For the smooth term use 13(1-theta)>11.86 and 2^11.86>3700.
assert F(3700) ** 50 < 2**593
assert (13 * ah) ** 3 < (F(".01") * lam * 3700) ** 2
for v, shift in [(F(1, 2), 1), (F(1), 0)]:
    main = (
        F("3.88")
        * F("1.782")
        * F(".0196")
        * F(".578")
        / (lam * p0)
        * (192 + 32 * F("1.84") / v)
    )
    ratio = 13 / (15 - F("3.00") + shift)
    assert main**2 * ratio**3 < F("37.9") ** 2
print("uniform bounds C <= 192/(K+2)^(3/2), E <= 32/(K+2)^(3/2), tail constant 38")
