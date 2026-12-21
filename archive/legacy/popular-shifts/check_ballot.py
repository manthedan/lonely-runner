"""Exact filtration counts, leading-term checks and threshold comparisons."""

from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")

# Ordinary slots, caps D and E, degree, multiplicity, clipped sum.
# The last column is verified independently in check_clip.cpp.
SHAPES = (
    (5, 220, 462, 692, 372, 43328403042169),
    (6, 180, 348, 640, 378, 1885980939762957),
    (7, 60, 114, 242, 150, 46482925895431),
    (8, 20, 38, 89, 57, 148351071231),
)


def multiply(seq, cap):
    out = []
    v = 0
    for j in range(len(seq) + cap):
        if j < len(seq):
            v += seq[j]
        if j > cap:
            v -= seq[j - cap - 1]
        out.append(v)
    return out


def layer(caps):
    seq = [1]
    for cap in caps:
        seq = multiply(seq, cap)
    return seq


def counts(j, d, e, m, h):
    caps = [e] + [d] * j
    seq = layer(caps)
    assert 0 < h <= m and m + h - 1 < sum(caps)
    n = seq[m] - seq[h - 1]
    assert n > 0
    w = sum(max(n - seq[q], 0) for q in range(m))

    def omega(i):
        return sum(
            reduced[m - a] - reduced[h - 1]
            for a in range(1, min(m - h, caps[i]) + 1)
            for reduced in [layer(caps[:i] + [caps[i] - a] + caps[i + 1 :])]
        )

    return n, w, omega(0), omega(1)


def small():
    """Exact jet ranks over the rationals, checked by direct elimination."""
    from itertools import product
    from math import comb

    total = 0
    for j, d, e, m, h in [
        (2, 4, 3, 6, 3),
        (3, 2, 4, 5, 2),
        (4, 2, 2, 6, 3),
        (3, 4, 3, 8, 4),
    ]:
        caps = [e] + [d] * j
        indices = list(product(*(range(c + 1) for c in caps)))
        mons = [a for a in indices if sum(a) == m]
        jets = [a for a in indices if sum(a) < h]
        expected, _, scalar_sum, ordinary_sum = counts(j, d, e, m, h)
        for i, cap in enumerate(caps):
            # Sorted by decreasing order. Nonpivots count kernel dimension
            # on every prefix and hence also on all coordinate filtrations.
            pivots = {}
            dim = mult = 0
            for a in sorted(mons, key=lambda a: (-a[i], *(-v for v in a))):
                row = []
                for b in jets:
                    v = 1
                    for r, s in zip(a, b):
                        v *= comb(r, s)
                    row.append(F(v))
                for t in range(len(jets)):
                    if not row[t]:
                        continue
                    if t in pivots:
                        row = [x - row[t] * y for x, y in zip(row, pivots[t])]
                    else:
                        pivots[t] = [x / row[t] for x in row]
                        break
                else:
                    if i == 0:
                        # Descending lexicographic scan. Every dependent row
                        # is a possible leading term of a vanishing form.
                        lead = 0
                        for v, cap_i in zip(a, caps):
                            assert lead + v <= m - h
                            lead += 2 * v - cap_i
                    dim += 1
                    mult += a[i]
            assert dim == expected
            assert mult == (ordinary_sum if i else scalar_sum)
            total += cap + 1
    print("Direct jet and filtration counts", total)


def thresholds(t, compressed):
    if compressed:
        return [
            F(".350") - F(".2") * t,
            F(".2179"),
            F(".0819") + F(".02") * t,
            F(".08") * t,
            F(0),
        ]
    return [
        F(".350") - 3 * t,
        F(".2179") - F("2.6") * t,
        F(".0819") - F("2.4") * t,
        F(0),
        F(0),
    ]


def determinant(shape):
    j, d, _e, m, h, c = shape
    n, w, s, y = counts(*shape[:-1])
    pilot = (d + 1) * sum(i ** (j - 1) for i in range(1, d + 1))
    assert 0 < pilot < c < w
    tests = 0
    for compressed in (False, True):
        vertices = [(F(0), F("1.650")), (F(0), F("1.754"))]
        if compressed:
            vertices += [(F(".123"), F("1.754")), (F(".175"), F("1.650"))]
        else:
            vertices += [(F(".052"), F("1.754"))]
        for t, b in vertices:
            k = 1 - t
            ell = t if compressed else F(0)
            p = thresholds(t, compressed)[j - 4]
            sigma = 2 * k - b
            assert 0 <= sigma < k
            gamma = b + k - ell
            base = (gamma * m + j * d * ell - b * h) * n - gamma * s - b * j * y
            pilot_cut = (F(".99999") * k - sigma) / (j + 1)
            regular_cut = F(".49999") * k - sigma / 2
            assert (j + 1) * pilot_cut + sigma < k
            assert 2 * regular_cut + sigma < k
            for size, a in [(pilot, pilot_cut), (c, regular_cut)]:
                assert a > 0
                assert b + p > k + ell + a
                assert base + (b - k - ell - a) * size < p * (w - size)
                tests += 1
    print(f"j {j} n {n} W {w} w0 {s} w1 {y} clip {c} pilot {pilot} tests {tests}")


def schedule():
    switch = F(".0819") / F("2.4")
    for compressed in (False, True):
        for t in (F(0), F(".175")) if compressed else (F(0), switch, F(".052")):
            p4, p5, p6, p7, p8 = thresholds(t, compressed)
            ell = t if compressed else F(0)
            assert p4 >= 1 + (1 - t) - F("1.650") - 2 * (t - ell) - ell
            assert p4 > p5 > max(0, p6)
            assert p7 >= p8 == 0
            if compressed:
                assert p6 > p7
                cost = 2 * p4 + p5 + p6 + p7
                assert cost <= F(".9998")
                print("Progression", t, cost)
            else:
                assert p7 == 0
                if p6 >= 0:
                    cost = 10 * t + 2 * p4 + p5 + p6
                    assert cost <= F(".9998")
                    print("Ten fixed", t, cost)
                if p6 <= 0:
                    cost = 8 * t + 2 * p4 + p5
                    assert cost <= F(".9179")
                    print("Eight fixed", t, cost)


if __name__ == "__main__":
    small()
    for sh in SHAPES:
        determinant(sh)
    schedule()
