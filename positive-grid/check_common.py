"""Integer and rational checks for the single-displacement certificate."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import pairwise, product
from math import comb
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

D, SCALE = 1000, 100000000


@lru_cache(None)
def states():
    def vals(x, i, j):
        y = i + j
        X = x * (x - 1)
        J = j * (j - 1)
        return [
            1,
            x,
            X,
            j,
            J,
            J * (j - 2),
            x * j,
            x * J,
            i,
            i * j,
            i * J,
            x * i,
            x * i * j,
            -X * (x - 2),
            -X * y,
            int(y == 0),
            -SCALE * int(x + y == 0),
        ]

    rows = []
    for a in range(4):
        for b in range(4 - a):
            for x, i, j in product(
                [8] if a else range(9), (0, 1), [12] if b else range(13)
            ):
                row = [0] * 17
                for k, l in product(range(a + 1), range(b + 1)):
                    coeff = (-1) ** (a + b - k - l) * comb(a, k) * comb(b, l)
                    row = [s + coeff * t for s, t in zip(row, vals(x + k, i, j + l))]
                rows.append(row)
    return rows


def local(z, v):
    assert len(v) == 13
    c = list(v) + list(z[18:]) + [1]
    for row in states():
        assert sum(x * y for x, y in zip(row, c)) <= 0, (row, c)


def subst(box, z, v):
    # Bernstein controls in h, with an overall factor D^2.
    a, b = box[:2]
    ans = []
    for k, (A, B) in enumerate(((a, a), (a, b), (b, b))):
        h = (A + B) * D // 2
        T = D**2
        t = [i * T for i in v]
        ans.append(
            (
                t[0] + v[1] * h + v[2] * A * B,
                t[8] + h * v[11],
                t[3] + h * v[6],
                t[9] + h * v[12],
                t[4] + h * v[7],
                t[10],
                t[5],
                *(x * T for x in z[6 * k : 6 * k + 6]),
            )
        )
    return ans


@lru_cache(None)
def powers(lo, hi, d, rev):
    # Controls of powers on [lo/T,hi/T], scaled by 12*T^d.
    T = 1 << 22
    result = []
    for i in [0, d] + list(range(1, d)):
        out = []
        for j in range(d + 1):
            w = sum(
                comb(i, k) * comb(d - i, j - k) * hi**k * lo ** (j - k)
                for k in range(j + 1)
            )
            out.append((12 // comb(d, j)) * T ** (d - j) * w)
        result.append((out[::-1] if rev else out) + [0] * (4 - d))
    return result


def coefficients(row, P, R, by_p):
    a, b, c, d, e, f, g, z0, z1, z2, z3, z4, z5 = row
    B, p, pp, ppp, _ = P
    S, r, rr, rrr, rrrr = R
    A0 = (
        S * (B * (a - z0) + p * (b - z1) + pp * (z4 - z3))
        + r * (B * (c - z1) + p * (d - 2 * z2) - pp * z4)
        + rr * (B * (e - z2) + p * f)
        + rrr * B * g
    )
    u = -e + z2 - z3 + z4
    w = -f - z4
    v = -3 * g - z4
    l = 2 * g + z4
    if by_p:
        return (
            A0,
            r * (p * u + pp * w - 2 * ppp * z5) + rr * p * v,
            r * pp * l,
            r * ppp * z5,
            -rr * pp * z5,
        )
    return (
        A0,
        rr * (B * u + p * w - 2 * pp * z5) + rrr * B * v,
        rrr * B * l,
        rrrr * B * z5,
        -rrrr * B * z5,
    )


def cubic(a, b, c, d, depth=0):
    if min(a, d) < 0:
        return False
    if min(b, c) >= 0:
        return True
    if depth >= 24:
        return False
    h = a + 3 * b + 3 * c + d
    return cubic(8 * a, 4 * (a + b), 2 * (a + 2 * b + c), h, depth + 1) and cubic(
        h, 2 * (b + 2 * c + d), 4 * (c + d), 8 * d, depth + 1
    )


def positive(a, b, c, d, H):
    # Test a+b E[X]+c E[X^2]+d E[X^3]+H E[X]^2 for all X in [0,1].
    assert d <= 0 and H >= 0
    if min(a, a + b + c + d + H) < 0:
        return False
    if b >= 0 and c + d >= 0:
        return True
    if d == 0:
        num, den = int(c >= 0), 1
    else:
        den = -2 * d
        num = min(den, max(0, c + d))
    if num:
        # Follow the cubic up to s=num/den. Scale by 3*den^3.
        A = 3 * a * den**3
        B = b * num * den**2
        C = (c + H) * num**2 * den
        if not cubic(A, A + B, A + 2 * B + C, A + 3 * (B + C + d * num**3)):
            return False
    if num == den:
        return True
    # Chord from s to one plus H times the squared mean.
    k = den**2
    slope = b * k + c * (den + num) * den + d * (k + den * num + num**2)
    if slope + 2 * H * num * den >= 0 or slope + 2 * H * k <= 0:
        return True
    return 4 * H * k * ((a + b + c + d) * k - slope) >= slope * slope


def profile(box, z, vs):
    T = 1 << 22
    data = [subst(box, z, v) for v in vs]
    for v in vs:
        local(z, v)

    def tile(pl, ph, rl, rh, rev):
        by_p = rev or ph <= rh
        PD = powers(pl, ph, 3, False)
        RD = powers(rl, rh, 2 if rev else 3 if by_p else 4, rev)

        def works(t):
            return (not rev or t[0][6] == 0) and all(
                positive(*coefficients(row, P, R, by_p))
                for P in PD
                for R in RD
                for row in t
            )

        if any(map(works, data)):
            return 1
        if max(ph - pl, rh - rl) <= 1:
            raise ValueError(("profile gap", Q(pl, T), Q(rl, T), rev))
        if ph - pl >= rh - rl:
            m = (ph + pl) // 2
            return tile(pl, m, rl, rh, rev) + tile(m, ph, rl, rh, rev)
        m = (rh + rl) // 2
        return tile(pl, ph, rl, m, rev) + tile(pl, ph, m, rh, rev)

    return tile(0, T, 0, 8 * T, False) + tile(0, T, 0, T // 8, True)


@lru_cache(None)
def interpolation(n, i, j):
    # Control i of the cardinal polynomial at j/n in degree n.
    out = [Q(1)]
    for m in range(n + 1):
        if m != j:
            out = [
                (x * (n - m) - y * m) / (j - m)
                for x, y in zip([Q(0)] + out, out + [Q(0)])
            ]
    return out[i] / comb(n, i)


def global_test(box, z):
    assert len(z) == 21 and min(z[18:]) >= 0
    a, b, q0, q1, u0, u1 = (Q(x, D) for x in box)
    K = Q(15, 8)
    A, B, W = (Q(v, SCALE) for v in z[18:])
    shape = 4, 3, 2
    points = list(product(*(range(d + 1) for d in shape)))
    vals = {}
    for pt in points:
        x, y, v = [Q(j, d) for j, d in zip(pt, shape)]
        h = a + x * (b - a)
        u = u0 + y * (u1 - u0)
        t = Q(1, 2) + u * (K - h - Q(1, 2))
        g = t * (q0 + v * (q1 - q0))
        U = [1, t, t * t, g, (t - 1) * g, g * g]
        score = (
            sum(
                z[j + 6 * k] * s * B0
                for k, B0 in enumerate(((1 - x) ** 2, 2 * x * (1 - x), x**2))
                for j, s in enumerate(U)
            )
            / SCALE
        )
        vals[pt] = (
            score + W * (Q(5, 8) - t / 2) - A * (K - t) ** 3 - B * h * h * t - Q(1, 128)
        )
    for k, n in enumerate(shape):
        vals = {
            pt: sum(
                interpolation(n, pt[k], j) * vals[pt[:k] + (j,) + pt[k + 1 :]]
                for j in range(n + 1)
            )
            for pt in points
        }
    margin = min(vals.values())
    assert margin > 0, (box, margin)
    return margin


def coverage(boxes):
    ranges = [(875, 1375), (0, 1000), (0, 1000)]
    cells = []
    for j, (lo, hi) in zip((0, 2, 4), ranges):
        grid = {lo, hi}
        for box in boxes:
            a, b = box[j : j + 2]
            assert lo <= a < b <= hi
            grid.update((a, b))
        grid = sorted(grid)
        cells.append(list(pairwise(grid)))
    for cell in product(*cells):
        assert any(
            all(box[j] <= a and b <= box[j + 1] for j, (a, b) in zip((0, 2, 4), cell))
            for box in boxes
        )


def main():
    with Path(__file__).with_name("common.txt").open(encoding="ascii") as f:

        def row():
            return list(map(int, f.readline().split()))

        boxes = []
        total = tiles = 0
        margins = []
        for i in range(int(f.readline())):
            box = row()
            assert len(box) == 6
            boxes.append(box)
            z = row()
            count = int(f.readline())
            assert count > 0
            vs = [row() for _ in range(count)]
            margins.append(global_test(box, z))
            tiles += profile(box, z, vs)
            total += count
        assert not f.read().strip()
    coverage(boxes)
    print(f"{len(boxes)} boxes, {total} selectors, {tiles} profile rectangles")
    print(
        f"{len(states())} integer tests per selector, {60 * len(boxes)} global controls"
    )
    print(f"minimum global control {min(margins)}")


if __name__ == "__main__":
    main()
