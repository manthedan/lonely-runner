"""Independent finite stress tests of the endpoint divisibility and local charges."""

from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run checks with assertions enabled")


def endpoint():
    count = shared = forced = 0
    for modulus in range(2, 25):
        for start, end in product(range(1, modulus + 1), repeat=2):
            # Include signed products, and allow nonunits at both endpoints.
            paths = []
            for s, r in product((-3, -1, 1, 3), (-2, -1, 1, 2)):
                # The smallest admissible interior product divides every other one.
                factor = modulus // gcd(modulus, start * s - end * r)
                paths.append((s, r, factor))
            for (s, r, f), (t, w, g) in product(paths, repeat=2):
                det = s * w - t * r
                lower = modulus // gcd(modulus, start * f * g)
                assert det % lower == 0
                count += 1
                shared += int(gcd(modulus, f * g * start) > 1 and lower > 1)
                if abs(s * w) + abs(t * r) < lower:
                    assert not det
                    forced += 1
    assert shared and forced
    print(
        f"{count} endpoint pairs, {shared} partial cancellations, {forced} unique ratios"
    )


def updates():
    amount = 0
    for x, y, u, v in product(range(20), repeat=4):
        # old products have valuations x,y. Incoming pair has valuations u,v.
        gain = min(x + u, y + v) - min(x, y)
        assert gain <= min(u, v) + min(x + y, u) + min(x + y, v)
        amount += 1
    print(f"{amount} valuation updates")


def factors():
    amount = 0
    for levels in product(range(8), repeat=3):
        s = list(levels)
        for median in range(8):
            for i in range(3):
                j, k = (i + 1) % 3, (i + 2) % 3
                value = min(s[j], s[k]) - min(s)
                assert value == max(0, min(s[j], s[k]) - s[i])
                if value and s[i] >= median:
                    assert s[j] > median and s[k] > median
                if min(s[j], s[k]) > median:
                    assert min(s) > median or value > 0
                amount += 1
    print(f"{amount} median and factor checks")


if __name__ == "__main__":
    endpoint()
    updates()
    factors()
