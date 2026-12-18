"""Finite arithmetic for the strip proof. Standard Python 3, exact comparisons."""

import argparse
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions for this check")

P = [p for p in range(3, 10001) if all(p % i for i in range(2, isqrt(p) + 1))]
c = F(1, 1000)
delta = F(".00111")
a4, a7, a9 = F(".4"), F(".70"), F(".90")
scale = 10**30


def updiv(a, b):
    return (a + b - 1) // b


def display(value, upper=True):
    # Round upper estimates upward and lower estimates downward for the log.
    num = 10**10 * value.numerator
    den = value.denominator
    parts = updiv(num, den) if upper else num // den
    return f"{parts // 10**10}.{parts % 10**10:010d}"


def tail(cutoff, i=1, shift=0):
    # Sum 1/(p^i*(p-shift)) for primes p>cutoff, rounded upward.
    main = sum(updiv(scale, p**i * (p - shift)) for p in P if p > cutoff)
    # Remaining terms <= sum_{n>10000-shift} n^{-i-1}.
    return F(main + updiv(scale, i * (10000 - shift) ** i), scale)


def small_risk(primes, a, moment, shift=0):
    # Independent divisor probabilities 1/(p-shift) through the cutoff.
    total = 0
    for bits in product(range(2), repeat=len(primes)):
        weight = prod(
            F(1 if i else p - shift - 1, p - shift) for i, p in zip(bits, primes)
        )
        phi = prod(F(p - 1, p) for i, p in zip(bits, primes) if i)
        upper, power = moment
        risk = 1 if phi <= a else min(1, upper / (1 - a / phi) ** power)
        total += weight * risk
    return total


def column_bounds(reflection):
    rates = {}
    for line in (reflection / "ordinary.txt").read_text().splitlines():
        base, h, k, t = map(int, line.split())
        assert k > h > 0 and t >= 0
        current = F(t, base * h + t)
        assert current < (F(".213") if base == 11 else F(".30"))
        if base not in rates:
            rates[base] = current
    assert sorted(rates) == [p for p in P if 11 <= p <= 67] + [97, 131, 263]
    assert min(rates.values()) >= F(".2")
    print("First-row minimum", min(rates.values()), "and all rate caps pass")
    bound = F(".011") ** 16 / (1 - F(64, 1000))
    bound *= prod(1 + (F(p, p - 2) ** 16 - 1) / p for p in P if p <= 1000)
    assert F(".0305") * F(".011") > F("1.001") * c / 3
    assert bound < F("1e-10")
    assert c * a9 * (2 + a9 ** (-5)) / 3 + F("1e-9") < delta
    print("Simultaneous absence exception below", display(bound))


def risks(start, thresholds, forced=0, shift=0, additive=False):
    """Upper risks from reciprocal divisor sums and ten moments.

    Force 11 or 13 by deleting its original factor. For any larger
    forced prime use the ordinary product times 16/17.
    """
    head = [p for p in P if start < p <= 61 and (p != forced or forced >= 17)]
    den = prod(p - shift for p in head)
    moments = [1]
    terms = [None] + [tail(61, i, shift) for i in range(1, 11)]
    for k in range(1, 11):
        val = sum(
            comb(k - 1, i - 1) * moments[k - i] * terms[i] for i in range(1, k + 1)
        )
        moments.append(F(updiv(val.numerator * scale, val.denominator), scale))
    scaled = [int(m * scale) for m in moments]
    assert all(m * scale == n for m, n in zip(moments, scaled))
    numerators = [0] * len(thresholds)
    for bits in product(range(2), repeat=len(head)):
        weight = 1
        if additive:
            assert not forced
            a, b = 0, 1
        else:
            a, b = (forced - 1 if forced else 1), forced or 1
        for bit, p in zip(bits, head):
            if bit:
                a = a * p + b if additive else a * (p - 1)
                b *= p
            else:
                weight *= p - shift - 1
        for j, threshold in enumerate(thresholds):
            top, bot = threshold.numerator, threshold.denominator
            if additive:
                r, s = top * b - bot * a, bot * b
            else:
                r, s = bot * a - top * b, bot * a
            bound = scale
            if r > 0:
                for i in range(1, 11):
                    bound = min(bound, updiv(scaled[i] * s**i, r**i))
            numerators[j] += weight * bound
    return [F(n, den * scale) for n in numerators]


def compact_bounds():
    odds = [p for p in P if p <= 19]
    risk4 = small_risk(odds, a4, (tail(19) ** 2 + tail(19, 2), 2))
    risk7 = small_risk(odds[1:], a7, (tail(19), 1))
    assert risk4 < F(".003") and risk7 < F(".09")
    print("Basic Haar risk bounds", display(risk4), display(risk7))
    double = prod(1 - F(1, (p - 1) ** 2) for p in P if p <= 200) * (1 - F(1, 199))
    assert double > F(".65")
    for j, p, exponent, goal in (
        (2, 11, "2.12", ".799"),
        (3, 11, "3.5", ".69"),
        (5, 11, "6.5", ".50"),
        (6, 13, "7.75", ".426"),
        (6, 101, "6.2", "0"),
    ):
        h, k = F(exponent).as_integer_ratio()
        assert F(p - j, p) ** k >= F(p - 1, p) ** h
        if p == 101:
            assert F(".99") ** h * F(5, 11) ** k > F(".426") ** k
        else:
            assert a9**h > F(goal) ** k
    # log(1-4/16) + 4.9/17 is positive and exp(-4.9*.062) > .737.
    x = F("4.9") / 17
    assert 1 + x + x**2 / 2 + x**3 / 6 + x**4 / 24 > F(4, 3)
    x = F("4.9") * F(".062")
    assert 1 - x + x**2 / 2 - x**3 / 6 > F(".737")
    bad = small_risk(odds[1:], a7, (tail(19, shift=1), 1), shift=1)
    unit = prod(F(p - 1, p) for p in P if p <= 47)
    eligible = unit / 2 * (1 - bad - tail(47) / F(".024"))
    assert eligible > F(".10")
    print("Auxiliary proportion before the factor .90", display(eligible, False))
    a43, a49, a50 = risks(2, [F(".43"), F(".49"), F(".50")])
    (a89,) = risks(17, [F(".89")])
    (h62,) = risks(17, [F(".062")], shift=1, additive=True)
    print("Additional risk bounds", *(display(x) for x in (a43, a49, a50, a89, h62)))
    assert a43 + a89 < F(".004")
    assert a49 < F(".020") and a50 < F(".025")
    assert h62 < F(".047")
    base = prod(1 - F(2, p) for p in odds[:-1]) * F(".799") * F(".89") * F(".906") / 2
    print("Starting measure per unit width above", display(base, False))
    assert base > F(".028")


def main_budgets():
    for length, modulus, index, admissibility, multiplicity in (
        (".14", 4, ".50", 1 - 4 * F(".062"), 10),
        (".12", 8, ".426", a7 - 4 * F(".024"), 3),
        (".053", 12, ".90", 1 - 2 * F(".09"), 1),
        (".12", 4, ".426", F(".50") - 4 * F(".024"), 4),
        (".024", 4, "1", F(".799") * a4 - 2 * F(".025"), 1),
        (".44", 4, "1", F(".799") * a4 - 2 * F(".025"), 4),
        (".052", 4, ".90", F(".10"), 1),
        (".075", 4, ".50", 1 - 4 * F(".062"), 5),
        (".166", 8, ".426", a7 * F(".737"), 4),
        (".08", 1, "1", F(".028"), 2),
        (".04", 1, "1", F(".028"), 1),
        (".00728", 2, "1", F(".79") * F(".43") - F(".024"), 1),
        (".0264", 2, "1", F(".69") * F(".65") * F(".43") * F(".49") - F(".008"), 1),
        (".009", 2, "1", F(".79") * F(".43") - F(".008"), 1),
    ):
        assert F(length) / modulus * F(index) * admissibility > multiplicity * delta
    high = F(".018") / 2 + F(".982") * F(".025") / 2
    low2 = F(".026") / 4 + F(".487") * (F(".10") + F(".025")) / 2 + delta
    short = F(".05") + F(".95") * F(".004")
    assert high + low2 + short / 4 < F(".10")
    assert short < F(".075")
    print(
        "All overlap budgets pass. P2 and P1 missing mass below",
        display(high + low2 + short / 4),
        display(short),
    )


def interval_bounds():
    # Breaks of the width expressions in (7).
    for x in map(F, [".008", ".098", ".2665", ".39"]):
        assert min(F(".465"), F(".998") - 2 * x) - max(F(".082"), F(".18") - x) > F(
            ".12"
        )
    for x in (F(".39"), F(".54"), F(".645"), F("2.010") / 3, F(".93"), F(".99")):
        lower = max(F(".082"), min(2 * x - F(".998"), F("1.012") - x))
        assert min(F(".465"), x - F(".18")) - lower > F(".12")
    for s in (0, F(".022"), F("1.026") / 3, F(".5")):
        forbidden = max(0, min(F(".99") - s, F("1.012") - 2 * s) - (F(".998") - s) / 2)
        assert F(".974") - s - forbidden > F(".44")
    for row in (
        (".08", ".23", ".077", ".168", ".669", ".999"),
        (".23", ".28", ".04", ".12", ".64", ".84"),
        (".28", ".37", ".04", ".12", ".64", ".84"),
    ):
        lo, hi, x, y, a, b = map(F, row)
        assert (y - x) * lo >= F(".00728") and (b - a) * lo >= F(".0264")
        assert min(x, a, 1 + 2 * x - b) * lo > F(".006")
        assert max(y, b, 1 + 2 * y - a) * lo < lo - F(".00005")
        assert 1 + 2 * y - a <= a and (1 + 2 * b) * hi < F(".998")
        assert 2 * (1 + y) * hi < F(".99") and (1 + b) * hi < F(".99")
        assert (3 + 4 * y - a) * hi < F(".998") or (3 + a + 2 * x) * lo > F("1.012")
    print("Width and induction endpoints pass")


def final_bounds():
    ordinary, eleven, thirteen, later = [
        risks(10, [a9], active)[0] for active in (0, 11, 13, 17)
    ]
    print(
        "Tail loss bounds", *(display(x) for x in (ordinary, eleven, thirteen, later))
    )
    assert ordinary < F(".081") and eleven < F(".561")
    assert max(thirteen, later) < F(".37")
    assert F(".787") * F(".081") + F(".213") * F(".561") < F(".19")
    assert F(".70") * F(".081") + F(".30") * F(".37") < F(".19")
    assert F(".081") + F(1, 11) < F(".19")
    alpha = F(24, 35)
    assert alpha / 2 * (1 - F(".081")) > F(".31")
    assert F(3, 14) + F(2, 35) > F(".27")
    assert alpha / 3 * F(".81") - F(3, 14) * F(".19") > F(".144")
    gamma = F(7, 13)
    assert (F(".856") / alpha - 1) / gamma < F(".462")
    assert 1 - (1 - F(".462")) / F("1.19") < F(".55")
    k = F("1.19") - alpha
    assert k - 1 + alpha * F(".55") < 0
    assert tail(10) < F(".033")
    assert F(".033") * (F(".27") / F(".586") + (alpha - F(".27")) / k) < F(".044")
    bound = 1 + F(".27") - F(".27") * F(".044") - (F(".54") - gamma)
    assert bound > F("1.256") > F("1.249") > F(".856") / alpha
    print(
        "Final lower bound",
        display(bound, False),
        "exceeds",
        display(F(".856") / alpha),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--reflection",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "reflection",
    )
    args = parser.parse_args()
    column_bounds(args.reflection)
    compact_bounds()
    main_budgets()
    interval_bounds()
    final_bounds()
