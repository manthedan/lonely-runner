"""Finite normalization, incidences, and determinants for slope cells."""

from itertools import product
from math import gcd, lcm


def normalizations():
    count = both = zero = ordered = 0
    choices = tuple(range(-8, 0)) + tuple(range(1, 9))
    for x, y, z in product(range(17, 31), repeat=3):
        for b, c in product(choices, repeat=2):
            if (b * y - c * z) % x:
                continue
            count += 1
            a = (b * y - c * z) // x
            b0, c0 = gcd(x, b), gcd(x, c)
            both += b0 > 1 and c0 > 1
            zero += a == 0
            factor = lcm(b0, c0)
            anchor = x // factor
            s, t = c // c0, b // b0
            v, w = b0 * y, c0 * z
            assert gcd(s * t, anchor) == 1
            assert t * v - s * w == a * anchor * factor
            r = (v * pow(s, -1, anchor)) % anchor
            assert r == (w * pow(t, -1, anchor)) % anchor
            q = (v - r * s) // anchor
            u = (w - r * t) // anchor
            assert t * q - s * u == a * factor
            assert gcd(v, s) == gcd(q, s)
            assert gcd(w, t) == gcd(u, t)
            if a:
                ordered += 2
                assert gcd(a * factor, v) <= gcd(s, v) * gcd(v, w)
                assert gcd(a * factor, w) <= gcd(t, w) * gcd(v, w)
                assert gcd(a * factor, s) <= gcd(s, t) * gcd(s, v)
                assert gcd(a * factor, t) <= gcd(s, t) * gcd(t, w)
    assert count > 0 and both > 0 and zero > 0 and ordered > 0
    return count, both, zero, ordered


def det(v, w):
    return v[0] * w[1] - v[1] * w[0]


def lattice_bounds():
    """Test strip, content, and congruence counts on skew cells."""
    count = proper = large = congruences = 0
    for anchor, height in product((7, 12, 29), (4, 7, 12)):
        for r in range(anchor):
            pts = [
                (s, q)
                for s in range(-height, height + 1)
                for q in range(-height - 1, height + 2)
                if abs(r * s + anchor * q) <= anchor
            ]
            brief = min(
                (max(abs(i) * anchor, height * abs(r * i + anchor * j)), (i, j))
                for i, j in pts
                if (i, j) != (0, 0)
            )[1]
            area = 4 * height
            for d in range(2, height + 1):
                proper += 1
                off_div = [w for w in pts if det(w, brief) and gcd(*w) % d == 0]
                assert len(off_div) * d * d <= 3 * area
                large += len(off_div)
            for v in pts:
                if v[0] <= 0 or gcd(*v) > 3:
                    continue
                for m in (1, 2, 3, 5, 12):
                    count += 1
                    strip = [w for w in pts if abs(det(v, w)) <= m]
                    if any(det(w, v) for w in strip):
                        assert len(strip) * v[0] <= 2 * v[0] + 8 * height * m
                    sub = [w for w in pts if det(v, w) % m == 0]
                    index = m // gcd(m, *v)
                    if any(det(v, w) for w in sub):
                        congruences += 1
                        assert len(sub) * index <= 2 * index + 2 * area
    return count, proper, large, congruences


if __name__ == "__main__":
    print("records, both gcds, zero anchors, changes", *normalizations())
    print("strips, content tests, off-line multiples, lattices", *lattice_bounds())
