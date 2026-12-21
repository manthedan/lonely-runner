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
H, lam, p0, R = F(".1451"), F(".7098"), F(".8549"), F(".7101")
width, rough = F("1.410"), F("3.350")
assert R / H > 3 and 1 + ah + F(".57") * (R / H - 2) < rough


def lower(x):
    return -upper(-x)


def bounds(e, a, denom, round_out):
    # Use lower e,a in positive terms for the upper bound and
    # upper e,a in the subtracted term. Reverse for lower bounds.
    b = 1 / (2 * a)
    kap = 2 / (e * a)
    A, B = [F(1)], [F(1)]
    de, da = denom
    for n in range(1, 81):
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


a0 = F(8528094367435635, 3010511040874706)
b0 = F(1019577625654783815, 372499488388604182)
c6 = F(23023254528755, 7725994007874)
beta = (5 + a0 + b0 + c6) / 5
eps = F(1, 2**13)
mu = beta - eps
slope = 5 / (a0 + b0 + c6 - 5)
assert slope < F("1.409")
assert slope < F("1.4095") and F("1.4095") + F(".0005") == width
assert (mu - 1) / 2 > p0 and (3 - mu) / 2 < H
assert 1 - 2 * slope * eps > p0 and slope * eps < H
assert mu - 2 > lam and beta - 2 + F(".409") * eps < R
print("Endpoint", beta, "coefficient slope", slope)

for x, k, target, pairs, weight in [
    (50, 46, F(".1025747"), F(".000069"), F(".00000043")),
    (51, 47, F(".0946540"), F(".000317"), F(".00000195")),
    (59, 55, F(".0502879"), F(".001703"), F(".00001050")),
    (76, 72, F(".0137679"), F(".002845"), F(".00001756")),
    (80, 76, F(".0102268"), F(".002955"), F(".00001824")),
]:
    score = 32 * tail(x, k)
    assert score < target
    gap = F(13, 124) - F(32, 2**20) - target
    assert gap > 96 * 27 * 2 * weight and gap > 32 * pairs
    print(f"epsilon 2^-{x}, K {k}, 32T <= {upper(score)} < {target}")
    print(f"ordered pair constant {pairs}, weighted triple constant {weight}")

# Uniform estimate, using the walk bounds from the earlier displacement calculation.
assert al * exp_bounds(1 - F(".913") * ah)[0] > 1
assert H**1913 < F(".02491") ** 1000
assert H > F(1, 8) and ah**3 < F(".578") ** 2
assert 2**87 < F("1.063") ** 1000
for low, high, k, cap in [(13, 20, 10, F(".134")), (20, 26, 16, F(".059"))]:
    assert tail(low, k, False) < cap
    assert (cap * F("1.063") ** high) ** 2 * (high * ah) ** 3 < 25**2
assert (2 / F(2**23) / lam) ** 2 * (26 * ah) ** 3 < F(".01") ** 2
for v, shift in ((F(1, 2), 1), (F(1), 0)):
    main = (
        rough
        * F("1.782")
        * F(".02491")
        * F(".578")
        * F("1.063")
        / (lam * p0)
        * (192 + 32 * width / (2 * v))
    )
    ratio = F(26, 24 + shift)
    assert main**2 * ratio**3 < F("37.95") ** 2
print("Uniform tail constant 38")
