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

for x, k, target, pairs, weight in [
    (52, 48, F(".09701"), F(".00024"), F(".000001")),
    (60, 56, F(".05155"), F(".00165"), F(".000010")),
    (77, 73, F(".01412"), F(".00283"), F(".000017")),
]:
    ep = F(1, 2**x)
    r = H / 2**k
    c = sum(A[j] * B[k - j] for j in range(k + 1))
    u = sum(A[j] * B[k - j] / 2**j for j in range(k + 1))
    t = r / lam + F("3.88") * F("1.782") * H**2 / (lam * p0) * (eh * ah / 2) ** k * (
        c + F("1.84") * ep / r * u
    )
    assert 32 * t < target

    gap = F(13, 124) - F(32, 2**20) - target
    assert gap > 96 * 27 * 2 * weight and gap > 32 * pairs
    print(f"epsilon 2^-{x}, K {k}, 32T <= {upper(32 * t)} < {target}")
    print(f"ordered pair constant {pairs}, weighted triple constant {weight}")
