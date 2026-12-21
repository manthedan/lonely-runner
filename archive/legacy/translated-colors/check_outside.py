"""Arithmetic checks for normalization in the remaining-speed theorem."""

from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions")


def translated():
    cases = 0
    for q, g, h in product(range(1, 21), range(-10, 11), range(-15, 16)):
        if not g:
            continue
        d = gcd(q, g)
        js = [j for j in range(35) if (g * j + h) % q == 0]
        if h % d:
            assert not js
            continue
        assert js == list(range(js[0], 35, q // d))
        values = [(g * j + h) // q for j in js]
        assert values == [values[0] + i * (g // d) for i in range(len(js))]
        for t in (-4, -1, 2, 5):
            r, s = gcd(g, h), gcd(g, t * h)
            assert s % r == 0 and abs(t) * r % s == 0
            # Preimage under (x,y) -> (x,t y) of the original relation.
            x, y = t * h // s, -g // s
            assert gcd(x, y) == 1 and g * x + h * t * y == 0
            assert gcd(x, t * y) == abs(t) * r // s
            cases += 1
    return cases


def layers():
    cases = 0
    for q, a, b, h in product(range(1, 15), range(-4, 5), range(-3, 4), range(-5, 6)):
        ds = [q // gcd(q, z) for z in (a, b)]
        denominator = lcm(*ds)
        assert all(denominator * z % q == 0 for z in (a, b))
        active = []
        lengths = (7, 5)
        for k in (-3, -1, 2, 4):
            points = {
                (i, j)
                for i, j in product(range(lengths[0]), range(lengths[1]))
                if (a * i + b * j + k * h) % q == 0
            }
            if not points:
                continue
            active.append(k)
            for index, d in enumerate(ds):
                fibres = {}
                for point in points:
                    fibres.setdefault(point[1 - index], set()).add(point[index] % d)
                assert all(len(residues) == 1 for residues in fibres.values())
                assert (
                    len(points) <= ((lengths[index] + d - 1) // d) * lengths[1 - index]
                )
            assert denominator * k * h % q == 0
            cases += 1
        assert denominator * gcd(*active) * h % q == 0
    return cases


def shifted():
    # Time is r / modulus. The shift is u / modulus in normalized time.
    modulus = 13
    n = 7
    cases = 0

    def test(selected, outside, d, r, u):
        # Actual denominator d*modulus. Reduce the base time first.
        period = d * modulus
        r %= period

        def avoids(s):
            return all(
                n * min(s * w % period, -s * w % period) > period for w in selected
            )

        hits = []
        for w in outside:
            k = r * w // period
            for m in (k, k + 1):
                error = n * (r * w - m * period)
                if abs(error) > 2 * period:
                    continue
                if any(m * v % w == 0 for v in outside if v < w):
                    continue
                assert error % d == 0
                hits.append((w // d, error // d))
        return avoids(r), avoids(r + u), tuple(hits)

    for mask, prefix, d in product(range(1 << n), (4, 7), (2, 3, 5)):
        selected = [v for v in range(1, prefix + 1) if mask >> (v - 1) & 1]
        outside = [v for v in range(1, prefix + 1) if v not in selected]
        scaled_selected = [d * v for v in selected]
        scaled_outside = [d * v for v in outside]
        for r, u in product(range(d * modulus), (-3, 0, 1)):
            assert test(selected, outside, 1, r, u) == test(
                scaled_selected, scaled_outside, d, r, u
            )
            cases += 1
    return cases


if __name__ == "__main__":
    print("Translated congruence and relation checks", translated())
    print("Surviving layer checks", layers())
    print("Joint shift and winning error checks", shifted())
