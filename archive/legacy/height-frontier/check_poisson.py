"""Rational bounds and finite checks for the divisor estimate."""

from fractions import Fraction as F
from itertools import product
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
H, lam, p0 = F(".113"), F(".774"), F(".887")
assert 1 + ah + F(".57") * (F(".775") / H - 2) < F("4.5")

# Walk identities. A path record gives its first minimum, minimum and endpoint.
paths = 0
for n in range(1, 8):
    for counts in product(range(5), repeat=n):
        v = [0]
        for c in counts:
            v.append(v[-1] + 1 - c)
        if v[n] > 0:
            # Number of cyclic shifts with all partial sums strictly positive.
            good = 0
            for j in range(n):
                w = v[j + 1 :] + [u + v[n] for u in v[1 : j + 1]]
                good += min(w) > v[j]
            assert good == v[n]
        for i in range(1, n + 1):
            added = v[:i] + [u - 1 for u in v[i:]]
            j = added.index(min(added))
            if j >= i:
                assert v[j] == min(v)
                assert min(added) == min(v) - 1
                assert added[-1] - min(added) == v[-1] - min(v)
        paths += 1
print(f"cyclic shifts and inserted counts on {paths} paths")

# Upper bounds in (7), rounding upwards after each step.
b = 1 / (2 * al)
kap = 2 / (el * al)
A, B = [F(1)], [F(1)]
for n in range(1, 78):
    A.append(upper(kap * A[-1] - F(n ** (n - 1), fac(n)) / (eh**n * ah)))
    terms = sum(
        F((h + 1) * (n + 1) ** (n - h), fac(n - h)) * b**h for h in range(n + 1)
    )
    B.append(upper(terms / (el**n * (n + 1))))
assert min(A + B) > 0
for x, k, target in [(74, 71, F(".01450")), (80, 77, F(".00927"))]:
    ep = F(1, 2**x)
    r = H / 2**k
    c = sum(A[j] * B[k - j] for j in range(k + 1))
    u = sum(A[j] * B[k - j] / 2**j for j in range(k + 1))
    t = r / lam + F("4.5") * F("1.782") * H**2 / (lam * p0) * (eh * ah / 2) ** k * (
        c + F("1.07") * ep / r * u
    )
    assert 32 * t < target
    print(f"epsilon 2^-{x}, K {k}, 32T <= {upper(32 * t)} < {target}")

# Uniform bound (8) and subsequent numerical estimates.
pi_lower = F("3.14159")
assert (eh / (1 - b) ** 2) ** 2 < 2 * pi_lower * 14**2
assert (eh * ((1 - b) ** -2 - 2) / (2 / (eh * ah) - 1)) ** 2 < 2 * pi_lower * 192**2
z = F("1.404")
assert z**22 > 12**3 and 14 * z * (1 + (1 - 2 / eh) * z / (2 - z)) < 32
assert al * exp_bounds(1 - F(".913") * ah)[0] > 1
assert H**1913 < F(".0156") ** 1000
assert H**20 > F(1, 2**63)
assert ah**3 < F(".578") ** 2
# For the smooth term use 13(1-theta)>11.86 and 2^11.86>3700.
assert F(3700) ** 50 < 2**593
assert (13 * ah) ** 3 < (F(".01") * lam * 3700) ** 2
for v, shift in [(F(1, 2), 1), (F(1), 0)]:
    main = (
        F("4.5")
        * F("1.782")
        * F(".0156")
        * F(".578")
        / (lam * p0)
        * (192 + 32 * F("1.07") / v)
    )
    ratio = 13 / (15 - F("3.15") + shift)
    assert main**2 * ratio**3 < F("27.92") ** 2
print("uniform bounds C <= 192/(K+2)^(3/2), E <= 32/(K+2)^(3/2), tail constant 28")
