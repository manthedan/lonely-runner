"""Verify the short schedules, reciprocal lengths and marked displacement expansion."""

from fractions import Fraction as F
from math import gcd


def log_majorant(x, degree):
    assert x > 1 and degree % 2 == 1
    return sum((-1) ** (j + 1) * (x - 1) ** j / j for j in range(1, degree + 1))


def schedules():
    b1, b2 = F("2.6987"), F("2.69898")
    c6, c7, c8 = (
        F(611844975235, 205569990094),
        F(56309911777265, 19901404710906),
        F(296633, 108417),
    )
    f6, f7, f8 = map(F, ("2.973012", "2.820075", "2.71739"))
    assert F(5, 2) < b1 < b2 < f8 < c8 < f7 < c7 < f6 < c6 < 3
    assert c6 > F(374, 127) and 5 < c6 + c7 < 5 + 4 * c8
    assert f6 + f7 < 6
    tests = (
        6 + c6 + c7 - 4 * b1 + (5 - c6 - c7) * (1 - b1 / c8),
        6 + c6 - 3 * b1 + (4 - c6) * (1 - b1 / c6),
        9 - 3 * b1,
        6 + f6 + f7 - 4 * b2 + (6 - f6 - f7) * (1 - b2 / c8),
    )
    assert all(t < 1 for t in tests)
    assert log_majorant(c8 / b1, 3) < F(".0138")
    assert log_majorant(f8 / b2, 3) < F(".00685")
    assert log_majorant(F(4, 3), 5) < F(".288")
    print("Schedule margins", *(1 - t for t in tests))


def margins():
    assert 8 * F(".00168") / 32 == F(".00042")
    assert 8 * F(".016") / 32 == F(".004")
    x = F(".00168") - F(".0000288") - F(".0002") * F("1.65") ** 2
    assert x > F(".0008") * 4 * F(".288")
    print("Pair weight before final division", x)


def divisors(v):
    return [d for d in range(1, v + 1) if v % d == 0]


def masks(v, k):
    bad = [d for d in divisors(v) if d > 1 and (d + k) % 7 < 3]
    keep = lambda n: all(n % d for d in bad)
    out = {}
    for d in divisors(v):
        value = int(keep(d)) - sum(c for e, c in out.items() if d % e == 0)
        if value:
            out[d] = value
    actual = [n for n in range(v) if keep(n)]
    assert len(actual) == sum((v // d) * c for d, c in out.items())
    return actual, out


def pairs():
    den = 17
    trials = nonzero = terms = 0
    for x in range(7, 50):
        for y in range(4, x):
            g = gcd(x, y)
            xx, a = masks(x, y)
            yy, b = masks(y, x)
            r = y * (1 + (2 * x + y) % 5)
            s = x * (1 + (x + 2 * y) % 5)

            def length(u, r=r, s=s):
                return max(0, min(2 * r, 2 * s, r + s - abs(u) * den))

            for p in (2, 3, 5, 7):
                if x * y % p == 0:
                    continue
                direct = zero = 0
                for i in xx:
                    for j in yy:
                        diff = (x * j - y * i + x * y // 2) % (x * y) - x * y // 2
                        if diff % (g * p) == 0:
                            direct += length(diff)
                            if diff == 0:
                                zero += length(0)

                # Compare expanded mesh terms, including the common center.
                total = 0
                for e, ce in a.items():
                    for f, cf in b.items():
                        h = gcd(x // e, y // f)
                        assert h <= g and g % h == 0
                        assert (e * f * h) % g == 0 and (e * f) % (e * f * h // g) == 0
                        step = e * f * h * p
                        bound = (r + s) // (den * step)
                        mesh = h * sum(
                            length(step * j) for j in range(-bound, bound + 1)
                        )
                        assert (
                            abs(mesh * den * e * f * p - 4 * r * s)
                            <= 4 * h * min(r, s) * den * e * f * p
                        )
                        total += ce * cf * mesh
                        terms += 1
                assert direct == total
                nonzero += direct > zero
                trials += 1
    assert nonzero > 0
    print("Marked meshes", trials, "with nonzero displacement", nonzero, "terms", terms)


if __name__ == "__main__":
    schedules()
    margins()
    pairs()
