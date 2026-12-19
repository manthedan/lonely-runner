"""Exact cap, election, Bonferroni and correction inequalities."""

from fractions import Fraction
from itertools import pairwise, product
from random import Random

if not __debug__:
    raise RuntimeError("Use assertions")


def weight(count, cap):
    return min(1, Fraction(cap, max(1, count - 2))) if count >= 3 else 0


def cap_checks():
    count = 0
    for x in range(1, 65):
        for z in range(64):
            first = 3 * (x - 1) * (x - 2 + 2 * z) * weight(x + z, 2)
            assert first >= 6 * (x - 2 + min(z, 1))
            second = 3 * x * (x - 1) * min(1, Fraction(2, x))
            assert second == 6 * (x - 1)
            for b in (1, 2, 4, 8):
                clipped = second if z <= b * x else 0
                assert (second - clipped) * b <= 6 * z
                if clipped:
                    assert z * min(1, Fraction(2, x)) <= 2 * b
                count += 1
    for u in range(80):
        for k in (1, 2, 8, 10, 16):
            triples = u * (u - 1) * (u - 2)
            capped = u * (u - 1) * min(max(0, u - 2), k)
            assert triples * weight(u, k) == capped
            for t in range(u + 1):
                surviving = t * (t - 1) * (t - 2) * weight(u, k)
                assert surviving <= t * (t - 1) * min(max(0, t - 2), k) <= capped
                count += 1
    return count


def group_checks():
    # A pair can appear in several enlarged masks at one and the same center.
    options = [
        (winner, {i for i in range(3) if mask & (1 << i)})
        for winner in range(-1, 3)
        for mask in range(8)
        if winner == -1 or mask & (1 << winner)
    ]
    count = 0
    for states in product(options, repeat=3):
        winner, relaxed = zip(*states)
        groups = [winner.count(i) for i in range(3)]
        pairs = {
            (i, j)
            for a, b in product(range(3), repeat=2)
            if a != b
            for i in relaxed[a]
            for j in relaxed[b]
            if i < j
        }
        active = sum(t > 0 for t in groups)
        assert (sum(groups) > 0) >= active - len(pairs)
        distinct = sum(
            len(relaxed[a]) * len(relaxed[b])
            for a, b in product(range(3), repeat=2)
            if a != b
        )
        assert sum(t * (t - 1) for t in groups) + 2 * len(pairs) <= distinct
        assert 2 * active >= sum(2 * t - t * (t - 1) for t in groups)
        count += 1
    return count


def phi(m, unit):
    return m**2 - 2 * unit * max(0, m - unit)


def correction(m, r, unit):
    return 3 * phi(m, unit) * r + 3 * m * r**2 + r**3


def linear(s, x, r, unit):
    return 3 * s * ((x + r) ** 2 - 2 * unit * max(0, x - unit))


def local_checks():
    count = 0
    for unit in range(1, 15):
        for x in range(2 * unit + 1):
            for r in range(2 * unit - x + 1):
                for a in range(2 * unit - x - r + 1):
                    for s in range(2 * unit - x - r - a + 1):
                        w = x + r
                        expanded = (
                            w**3
                            + 3 * w**2 * (a + s)
                            - 6 * unit * r * max(0, x + a - unit)
                            + 3 * r * a**2
                            - 6 * unit * s * max(0, x - unit)
                        )
                        local = (
                            x**3
                            + 3 * x**2 * a
                            + correction(x + a, r, unit)
                            + linear(s, x, r, unit)
                        )
                        assert expanded == local
                        assert local >= 0
                        assert linear(s, x, r, unit) >= 0
                        axis = a**3 + 3 * a**2 * x + correction(a, s, unit)
                        assert local + axis <= (a + x) ** 3 + correction(
                            a + x, r + s, unit
                        )
                        count += 1
    return count


def several_axes():
    count = 0
    rng = Random(1731)
    for _ in range(15000):
        unit = rng.randint(10, 1000)
        size = rng.randint(1, 12)
        groups = rng.randint(1, 5)
        cuts = [0] + sorted(rng.choices(range(2 * unit + 1), k=2 * (size + groups)))
        values = [b - a for a, b in pairwise(cuts)]
        x, r = values[:size], values[size : 2 * size]
        a, s = values[2 * size : 2 * size + groups], values[2 * size + groups :]
        t = [rng.randint(0, n) for n in a]
        h = [rng.randint(0, n) for n in s]
        m, total = sum(x) + sum(a), sum(r) + sum(s)
        assert sum(phi(v, unit) for v in x + t) <= phi(m, unit)
        extra = sum(correction(v, d, unit) for v, d in zip(t, h))
        for v, d in zip(x, r):
            j = rng.randrange(groups)
            extra += correction(v + a[j], d, unit) + linear(s[j], v, d, unit)
        assert extra <= correction(m, total, unit)
        count += 1
    return count


if __name__ == "__main__":
    print("pointwise bounds", cap_checks())
    print("group inequalities", group_checks())
    print("one plane", local_checks())
    print("several planes", several_axes())
