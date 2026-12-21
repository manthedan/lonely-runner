"""Small exact checks of the combined discrete and continuous projection."""

from collections import Counter
from itertools import combinations, product
from math import gcd, lcm


def projection():
    """Check (6) counting after both filters, including nonunit multipliers."""
    selections = comparisons = retained = nonunit = 0
    n, radius = 4, 3
    for g in range(1, 16):
        labels = range(3, 187, g % 4 + 1)
        largest = max(
            sum(1 for w in labels if (w - b) % g == 0 and abs(w - b) <= n * g)
            for b in range(min(labels), max(labels) + 1)
        )
        coarse = Counter((v % g, v // (n * g)) for v in labels)
        assert max(coarse.values()) <= largest <= 4 * max(coarse.values())
        for e in (1, 2, 5):
            for v in labels:
                for k in (-6, -4, 1, 3, 7):
                    d = gcd(e * k, g)
                    selections += 1
                    count = 0
                    for w in labels:
                        comparisons += 1
                        f = e * k * (v - w)
                        keep = f % g == 0 and abs(f) <= n * g * radius * abs(e * k)
                        assert keep == (
                            (v - w) % (g // d) == 0 and abs(v - w) <= n * g * radius
                        )
                        if keep:
                            count += 1
                            retained += 1
                            nonunit += d > 1
                    assert count <= d * (radius + 1) * largest
    print("Projection", selections, comparisons, retained, nonunit)


def frequencies():
    """Recover integral relations from collisions and low frequencies."""
    multipliers = (-10, -8, -6, -4, -2, 2, 4, 5, 8, 9, 11)
    pairs = list(product(multipliers, repeat=2))
    equations = congruences = low = separated = nonunit = 0
    cutoff = 5
    for g in (1, 6, 14, 25, 31):
        for a, b in ((11, 12), (103, 912), (1347, 1793), (105, 1)):
            for e, h in ((1, 1), (3, 4), (6, 2)):
                for (k, l), (s, t) in combinations([(0, 0)] + pairs, 2):
                    values = [m for m in (k, l, s, t) if m]
                    p = gcd(*values)
                    if (
                        max(abs(i) // gcd(i, j) for i, j in product(values, repeat=2))
                        > cutoff
                    ):
                        continue
                    equations += 1
                    for i in values:
                        assert abs(i) // p == lcm(
                            *(abs(i) // gcd(i, j) for j in values)
                        )
                        assert abs(i) // p <= cutoff**3
                    f = e * (k - s) * a + h * (l - t) * b
                    if f % g:
                        continue
                    congruences += 1
                    d = gcd(p, g)
                    u = d * e * ((k - s) // p)
                    v = d * h * ((l - t) // p)
                    assert d * f % (p * g) == 0
                    w = -d * f // (p * g)
                    assert u * a + v * b + w * g == 0
                    assert 0 < max(abs(u), abs(v)) <= 2 * max(e, h) * d * cutoff**3
                    nonunit += d > 1
                    if abs(f) <= 100 * g:
                        low += 1
                        assert abs(w) <= 100
                    else:
                        separated += 1
                        assert abs(w) * p > 100 * d
    print("Frequencies", equations, congruences, low, separated, nonunit)


def phases():
    """Check the taper argument before applying it, on a common cyclic mesh."""
    trials = changed = moved = 0
    for g, b, k, e in product((1, 6, 15), (1, 5, 772), (-3, 3, 4), (1, 3)):
        ring = 97 * g
        for x in range(-5, 6):
            v = b + g * x
            for u, j, r in product((2, 6, 17), range(g), (-3, 0, 4)):
                trials += 1
                shift = j * 97 + r
                original = e * k * v * (u + shift)
                phase = e * k * b * shift
                amplitude = e * k * (v * u + (v - b) * r)
                assert (original - phase - amplitude) % ring == 0
                changed += phase % ring != 0
                moved += (e * k * (v - b) * r) % ring != 0
                assert (e * k * g * v * j * 97) % ring == 0
    print("Phases", trials, changed, moved)


if __name__ == "__main__":
    projection()
    frequencies()
    phases()
