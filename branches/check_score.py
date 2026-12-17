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
H, lam, p0, R = F(".1431"), F(".7138"), F(".8569"), F(".7142")
width, rough = F("1.95"), F("3.400")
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
beta = (8 + a0 + b0) / 5
eps = F(1, 2**13)
mu = beta - eps
slope = 5 / (a0 + b0 - 3)
assert slope < F("1.946")
assert mu > F(2416, 893)
assert 3 * (3 - mu) + 3 * (1 - mu / a0) < F(".985")
assert 3 * (3 - mu) + 2 * (1 - mu / F(66, 23)) < F(".967")
assert 3 * (3 - mu) + (1 - mu / F(374, 127)) < F(".937")
assert 3 * (3 - mu) < F(".859")
assert a0 - mu < F(".119") < F(".167") < 3 - a0
assert (mu - 1) / 2 > p0 and (3 - mu) / 2 < H
assert 1 - 2 * slope * eps > p0 and slope * eps < H
assert mu - 2 > lam and beta - 2 + F(".946") * eps < R
print("Endpoint", beta, "coefficient slope", slope)

for x, k, target, pairs, weight in [
    (51, 47, F(".09588"), F(".00027"), F(".0000017")),
    (59, 55, F(".05088"), F(".00168"), F(".0000100")),
    (76, 72, F(".01391"), F(".00284"), F(".0000175")),
    (80, 76, F(".01033"), F(".00295"), F(".0000182")),
]:
    score = 32 * tail(x, k)
    assert score < target
    gap = F(13, 124) - F(32, 2**20) - target
    assert gap > 96 * 27 * 2 * weight and gap > 32 * pairs
    print(f"epsilon 2^-{x}, K {k}, 32T <= {upper(score)} < {target}")
    print(f"ordered pair constant {pairs}, weighted triple constant {weight}")

# Uniform estimate, using the walk bounds from the earlier displacement calculation.
assert al * exp_bounds(1 - F(".913") * ah)[0] > 1
assert H**1913 < F(".02426") ** 1000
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
        * F(".02426")
        * F(".578")
        * F("1.063")
        / (lam * p0)
        * (192 + 32 * width / (2 * v))
    )
    ratio = F(26, 24 + shift)
    assert main**2 * ratio**3 < F("39.84") ** 2
print("Uniform tail constant 40")
