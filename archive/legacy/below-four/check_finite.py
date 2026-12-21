"""Exact checks of the interval counts and the finite exponent inequalities."""

from collections import Counter
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run Python with assertions enabled.")


def overlaps():
    # The circle is scaled to W, so every endpoint is integral.
    # On each component we compare the squared multiplicity integral
    # with the sum from the ordered pairs of distinct near fractions.
    families = [tuple(r for r in range(1, 17) if r % m != 0) for m in range(2, 18)]
    families.extend(tuple(range(lo, hi)) for hi in range(2, 13) for lo in range(1, hi))
    bands = near = 0
    for moduli in families:
        w = 240 * lcm(*moduli)
        points = [(w // r * b, r) for r in moduli for b in range(r) if gcd(b, r) == 1]
        for radius in (w // 1200, w // 480, w // 240, w // 80):
            if radius == 0:
                continue
            bad = set()
            pairs = Counter()
            for i, (a, r) in enumerate(points):
                for b, s in points:
                    diff = abs(a - b)
                    if a != b and min(diff, w - diff) <= 4 * radius:
                        bad.add(i)
                        pairs[r, s] += 1
            for (r, s), count in pairs.items():
                assert w * count <= 8 * radius * r * s
            events = Counter({0: 0, w: 0})
            for i in bad:
                a = points[i][0]
                for j in (-1, 0, 1):
                    left = max(0, a + w * j - radius)
                    right = min(w, a + w * j + radius)
                    if left < right:
                        events[left] += 1
                        events[right] -= 1
            square = mass = last = active = 0
            for x in sorted(events):
                mass += active * (x - last)
                square += active**2 * (x - last)
                active += events[x]
                last = x
            num = sum(pairs.values())
            assert active == 0 and mass == len(bad) * 2 * radius
            assert square <= 4 * radius * num
            assert square * w <= 32 * radius**2 * sum(moduli) ** 2
            near += num
            bands += 1
    print("Overlap tests", bands, "ordered near pairs", near)


def exponents(scale=128):
    # All exponents use units 1/scale. Test the closed endpoint too.
    cases = equal = 0
    for c in range(scale // 4 + 1):
        for alpha in range(c + 1):
            for j in range(c - alpha + 1):
                omega = c - alpha - j
                for w in range(j + 1):
                    p = scale - alpha - w
                    assert p > 3 * omega
                    # At f=0, (9) gives C >= low. A positive f costs
                    # 3 f here and another 4 f in the second inequality.
                    low = 3 * (p - omega)
                    dt = low - 2 * scale + alpha + j + w
                    # The physical inequality at the smallest allowed
                    # t - xi_0 and smallest allowed C is the easiest.
                    gap = 4 * p - (2 * low - 3 * dt + omega)
                    assert gap == scale - 4 * c - 4 * w + 7 * j
                    assert gap >= 0
                    if gap == 0:
                        assert c == scale // 4 and j == w == 0
                        equal += 1
                    cases += 1
    print("Exponent tests", cases, "endpoint equalities", equal)


if __name__ == "__main__":
    overlaps()
    exponents()
