"""Rational bounds and finite checks for the divisor estimate."""

from fractions import Fraction as F
from math import factorial as fac

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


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
H, lam, p0, R = F(".1356"), F(".7289"), F(".8644"), F(".730")
width, rough = F("7.75"), F("3.623")
assert R / H > 3 and 1 + ah + F(".57") * (R / H - 2) < rough

a0, b0 = F(66, 23), F(82418, 29689)
beta = (8 + a0 + b0) / 5
eps = F(1, 2**13)
slope = 5 / (a0 + b0 - 5)
assert slope == F(3414235, 440853) < F("7.745")
assert beta - eps > F(2416, 893)
assert 3 * (3 - beta + eps) + 3 * (1 - (beta - eps) / a0) < F(".96")
assert 7 * (3 - beta + eps) / 2 < F(".95")
assert (beta - eps - 1) / 2 > p0 and (3 - beta + eps) / 2 < H
assert 1 - 2 * slope * eps > p0 and slope * eps < H
assert beta - eps - 2 > lam and beta - 2 + F("6.745") * eps < R
print("Endpoint", beta, "coefficient slope", slope)


def lower(x):
    return -upper(-x)


def bounds(e, a, denom, round_out):
    # Use lower e,a in positive terms for the upper bound and
    # upper e,a in the subtracted term. Reverse for lower bounds.
    b = 1 / (2 * a)
    kap = 2 / (e * a)
    A, B = [F(1)], [F(1)]
    de, da = denom
    for n in range(1, 72):
        A.append(round_out(kap * A[-1] - F(n ** (n - 1), fac(n)) / (de**n * da)))
        terms = sum(
            F((h + 1) * (n + 1) ** (n - h), fac(n - h)) * b**h for h in range(n + 1)
        )
        B.append(round_out(terms / (e**n * (n + 1))))
    assert min(A + B) > 0
    return A, B


au, bu = bounds(el, al, (eh, ah), upper)
ad, bd = bounds(eh, ah, (el, al), lower)
assert all(x <= y for x, y in zip(ad + bd, au + bu))


def walk(k, w, A, B):
    return sum(A[j] * B[k - j] * (1 + w / 2**j) for j in range(k + 1))


def tail(x, k, correct=True):
    r = H / 2**k
    w = width / (2**x * r)
    main = walk(k, w, au, bu)
    if correct:
        for d, q in ((1, F(1)), (2, F(1, 2)), (3, F(2, 3))):
            main -= q / (2 * eh) ** d * walk(k - d, w, ad, bd)
    assert main > 0
    return r / lam + rough * F("1.782") * H**2 / (lam * p0) * (eh * ah / 2) ** k * main


for x, k, target, pairs, weight in [
    (52, 46, F(".09708"), F(".00024"), F(".000001")),
    (60, 54, F(".05139"), F(".00165"), F(".000010")),
    (77, 71, F(".01400"), F(".00283"), F(".000017")),
]:
    score = 32 * tail(x, k)
    assert score < target
    gap = F(13, 124) - F(32, 2**20) - target
    assert gap > 96 * 27 * 2 * weight and gap > 32 * pairs
    print(f"epsilon 2^-{x}, K {k}, 32T <= {upper(score)} < {target}")
    print(f"ordered pair constant {pairs}, weighted triple constant {weight}")

# Uniform estimate. The walk estimates are those of height-frontier.
assert al * exp_bounds(1 - F(".913") * ah)[0] > 1
assert H**1913 < F(".0221") ** 1000
assert H > F(1, 8) and ah**3 < F(".578") ** 2
assert 2**261 < F("1.2") ** 1000 and 2**174 < F("3.4") ** 100
assert tail(13, 10, False) < F(".251")
assert (F(".251") * F("3.4")) ** 2 * (20 * ah) ** 3 < 45**2
assert (8 / F(2**18) / lam) ** 2 * (20 * ah) ** 3 < F(".01") ** 2
for v, shift in ((F(1, 2), 1), (F(1), 0)):
    main = (
        rough
        * F("1.782")
        * F(".0221")
        * F(".578")
        * F("1.2")
        / (lam * p0)
        * (192 + 32 * width / (8 * v))
    )
    ratio = F(20, 16 + shift)
    assert main**2 * ratio**3 < F("50.98") ** 2
print("Uniform tail constant 51")
