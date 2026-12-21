"""Finite checks for triple-heights. Run python3 -IB check.py with assertions."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, pairwise, product
from math import factorial, floor, gcd, lcm


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def cross(x, y):
    return tuple(x[i - 2] * y[i - 1] - y[i - 2] * x[i - 1] for i in range(3))


def relation_bounds(v, n, counters):
    # Any two distinct pair relations suffice for the search bound.
    x, y, z = (t // gcd(*v) for t in v)
    b = x, y, z
    relations = []
    for a, c in product(range(z + 1), range(-z, z + 1)):
        if a == 0 and c <= 0:
            continue
        d, rem = divmod(-a * x - c * y, z)
        if rem == 0 and abs(d) <= z:
            relations.append((max(a, abs(c), abs(d)), (a, c, d)))
    relations.sort()
    h, u = relations[0]
    h2 = next(d for d, w in relations if any(cross(u, w)))
    assert gcd(*u) == 1
    assert z <= 2 * h * h2 and h * h2 <= 2 * z
    assert 2 * h2 * h <= h * h + 2 * z
    counters["pairs of minima"] += 1
    # Exact intersection test with the fastest numerator fixed up to lifts.
    # At a simultaneous hit, nearest numerators at the fastest center are
    # forced for n > 4. Compare signed endpoints by clearing denominators.
    for r in range(z):
        m = tuple((v_i * r * 2 + z) // (2 * z) for v_i in b)
        a = cross(b, m)
        if 0 in a:
            continue
        if any(
            (n * i - 1) * w > (n * j + 1) * v_i
            for v_i, i in zip(b, m)
            for w, j in zip(b, m)
        ):
            continue
        assert dot(b, a) == 0 and n * h <= n * max(map(abs, a)) <= 2 * z
        assert 4 * h2 >= n
        counters["distinct-center witnesses"] += 1


def prefix(speed, t, n):
    """Integral of the raw hit indicator between zero and t."""
    r, u = divmod(speed * t + F(1, n), 1)
    return (r * F(2, n) + min(u, F(2, n)) - F(1, n)) / speed


def convolution(widths, s):
    # Convolution of the centered interval indicators at displacement s.
    y = s + sum(widths) / 2
    result = F()
    for mask in product((0, 1), repeat=len(widths)):
        result += (-1) ** sum(mask) * max(0, y - dot(widths, mask)) ** (len(widths) - 1)
    return result / factorial(len(widths) - 1)


def sliding(v, w, j, n, counters):
    # Integrate two sliding averages directly by linear interpolation.
    delta = F(1, j)
    u = F(2, n * v)
    t = F(2, n * w)
    cuts = {F(0), F(1)}
    for speed in (v, w):
        for m, sign, shift in product(range(speed), (-1, 1), (0, delta)):
            cuts.add((F(n * m + sign, n * speed) - shift) % 1)

    def value(speed, x):
        return (prefix(speed, x + delta, n) - prefix(speed, x, n)) / delta

    integral = F()
    points = sorted(cuts)
    for a, b in pairwise(points):
        left, right = value(v, a), value(v, b)
        low, high = value(w, a), value(w, b)
        integral += (
            (b - a) * ((left + right) * (low + high) + left * low + right * high) / 6
        )
    g, l = gcd(v, w), lcm(v, w)
    widths = u, t, delta, delta
    vals = [
        convolution(widths, F(i, l)) / delta**2
        for i in range(floor(l * sum(widths) / 2) + 2)
    ]
    assert vals[-1] == 0 and all(a >= b for a, b in pairwise(vals))
    assert vals[0] <= u * t / delta
    assert 2 * g * sum(vals[1:]) <= F(4, n**2)
    assert integral == g * (vals[0] + 2 * sum(vals[1:]))
    assert integral <= F(4, n**2) * (1 + F(g * j, v * w))
    counters["sliding averages"] += 1


def first_crossing(counters):
    # Exponents scaled by the common denominator. The last two columns
    # in the table are the unconditional left side and the path length.
    scale = 64
    for alpha in range(1, scale + 1):
        for p in range(1, alpha + 1):
            for q in range(p + 1):
                s = p + q
                left = alpha
                k = 1
                while left <= scale:
                    k += 1
                    prev = left
                    if k % 2:
                        left += q
                        assert left == alpha + (k // 2) * s
                    else:
                        left += p
                        assert left == alpha - q + (k // 2) * s
                assert prev <= scale < left
                cap = scale + k * s - left
                assert cap <= 2 * scale - 2 * alpha + s + q <= 2 * scale + alpha
                counters["crossing exponents"] += 1


def main():
    counters = Counter()
    for n in (5, 7, 11, 19):
        for v in combinations(range(1, 25), 3):
            relation_bounds(v, n, counters)
    for n, j, v, w in product(
        (5, 11, 17), (2, 11, 31, 83), (1, 3, 12, 17), (2, 3, 6, 12, 19)
    ):
        sliding(v, w, j, n, counters)
    first_crossing(counters)
    print("All height and path checks passed.")
    for k, t in sorted(counters.items()):
        assert t > 0
        print(f"  {k}  {t}")


if __name__ == "__main__":
    main()
