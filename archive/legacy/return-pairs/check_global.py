"""Exact global price and domain checks. Python 3.10+, standard library."""

import argparse
import re
from fractions import Fraction
from itertools import combinations_with_replacement, pairwise
from math import comb, lcm, prod
from pathlib import Path

D = 10**8
PI_UPPER = 9869605  # upper bound on 10^6 pi^2
ANG = 12 * 200**3 * 10**6
GAMMA = (5, 8, 11, 14, 17, 20, 24, 30, 40, 50, 60, 80, 100)  # divided by 200
DEG = (4, 3, 2, 3)  # m,b,d,Delta

# Inverses of evaluation in the Bernstein basis at i/n, each scaled
# by its top left entry. Verified below, independently of the input.
INVERSE = {
    2: [[2, 0, 0], [-1, 4, -1], [0, 0, 2]],
    3: [[6, 0, 0, 0], [-5, 18, -9, 2], [2, -9, 18, -5], [0, 0, 0, 6]],
    4: [
        [36, 0, 0, 0, 0],
        [-39, 144, -108, 48, -9],
        [26, -128, 240, -128, 26],
        [-9, 48, -108, 144, -39],
        [0, 0, 0, 0, 36],
    ],
}


def check_constants():
    # Machin's formula pi = 16 arctan(1/5) - 4 arctan(1/239).
    def part(q, n):
        return sum(
            Fraction((-1) ** j, (2 * j + 1) * q ** (2 * j + 1)) for j in range(n)
        )

    assert 10**6 * (16 * part(5, 7) - 4 * part(239, 2)) ** 2 < PI_UPPER
    for n, inverse in INVERSE.items():
        for i, row in enumerate(inverse):
            for j in range(n + 1):
                entry = sum(
                    c * comb(n, j) * k**j * (n - k) ** (n - j)
                    for k, c in enumerate(row)
                )
                assert entry == n**n * inverse[0][0] * (i == j)


def terms():
    swap = (0, 2, 1, 3, 5, 4)
    for k in range(4):
        for indices in combinations_with_replacement(range(6), k):
            if k == 3 and not (indices[0] < 3 <= indices[-1]):
                continue
            if indices <= tuple(sorted(swap[i] for i in indices)):
                yield indices


TERMS = list(terms())
assert len(TERMS) == 38


def multiply(values, axis, matrix):
    """Apply a matrix on one axis of a flat tensor (last index fastest)."""
    step = prod(n + 1 for n in DEG[axis + 1 :])
    block = step * (DEG[axis] + 1)
    result = [0] * len(values)
    for start in range(0, len(values), block):
        for offset in range(start, start + step):
            old = values[offset : offset + block : step]
            for i, row in enumerate(matrix):
                result[offset + i * step] = sum(
                    x * y for x, y in zip(row, old, strict=True)
                )
    return result


def controls(box, knots, ref, vectors, scores):
    """Return tensor Bernstein controls for (18) minus W3 and common scale."""
    mlim, blim, _, _ = box
    (b0, s0), (b1, s1) = knots
    F = lcm(12 * D * (b1 - b0), 48, ANG)
    a = scores[0]
    w = scores[1:39]
    neg_c = scores[60]
    angular = sum(c * g**3 for c, g in zip(scores[61:74], GAMMA, strict=True))
    impulse = 25 * scores[74] + 34 * scores[75]  # times 50
    mesh = scores[76]
    assert all(c <= 0 for c in scores[60:])
    ref *= F // D
    grid = [
        [(lo * n + (hi - lo) * i) * (F // (n * D)) for i in range(n + 1)]
        for n, (lo, hi) in zip(DEG, box, strict=True)
    ]
    values = []
    for i, m in enumerate(grid[0]):
        x = i if mlim[0] != mlim[1] else 0
        for j, b in enumerate(grid[1]):
            y = j if blim[0] != blim[1] else 0
            # At x/4,y/3 weights have common denominator 48.
            weights = [
                h * k
                for h in ((4 - x) ** 2, 2 * x * (4 - x), x * x)
                for k in (3 - y, y)
            ]
            z = [
                sum(c * row[k] for c, row in zip(weights, vectors, strict=True))
                * (F // 48)
                for k in range(6)
            ]
            u = s0 * (F // D) + (b - b0 * (F // D)) * (s1 - s0) // (b1 - b0) - b
            # Substitution in (18), all terms scaled by D*F^3.
            subtotal = []
            for delta in grid[3]:
                t = 2 * F - m - delta
                mu = (m - b, b, b, t - u, u, u)
                dynamic = sum(
                    c * prod(mu[k] for k in indices) * F ** (3 - len(indices))
                    for c, indices in zip(w, TERMS, strict=True)
                )
                subtotal.append(
                    z[0] * F**2
                    + z[1] * t * F
                    + z[2] * t**2
                    + a * m * m * t
                    + dynamic
                    + neg_c * (2 * F - m) ** 3
                    + angular * PI_UPPER * t * t * (F // ANG)
                    + impulse * b * u * (F // 50)
                    + mesh * (b + u) ** 2 * (F // 2)
                    - D * ((2 * F - t) ** 3 - 6 * (m - F) * delta * F)
                )
            for d in grid[2]:
                for q, delta in zip(subtotal, grid[3], strict=True):
                    t = 2 * F - m - delta
                    values.append(q + d * (z[3] * F + z[4] * (t - ref) + z[5] * d))
    scale = D * F**3
    for axis, n in enumerate(DEG):
        values = multiply(values, axis, INVERSE[n])
        scale *= INVERSE[n][0][0]
    return values, scale


def misses(box):
    """Use lower endpoints because the two oblique constraints are decreasing."""
    (m, _), _, (d, _), (delta, _) = box
    return 9 * (m + delta) > 13 * D or m + delta + d > 2 * D


def replace(box, axis, pair):
    return box[:axis] + (pair,) + box[axis + 1 :]


def restrict(values, axis, right):
    # Bernstein subdivision at 1/2, scaled by 2^n.
    n = DEG[axis]
    left = [[comb(i, j) << (n - i) for j in range(n + 1)] for i in range(n + 1)]
    matrix = [row[::-1] for row in left[::-1]] if right else left
    return multiply(values, axis, matrix)


def verify(box, values, scale, depth=0):
    """Use subdivision only if controls on the original box do not suffice."""
    if misses(box):
        return []
    if min(values) > 0:
        return [Fraction(min(values), scale)]
    if depth >= 52 or max(values) <= 0 or values[0] <= 0:
        raise ValueError(
            f"Nonpositive or unresolved margin near {box}, "
            f"lower control {float(Fraction(min(values), scale))}"
        )
    axis = max(range(4), key=lambda k: box[k][1] - box[k][0])
    lo, hi = box[axis]
    mid = (lo + hi) * Fraction(1, 2)
    result = []
    for right, pair in enumerate(((lo, mid), (mid, hi))):
        sub = replace(box, axis, pair)
        result.extend(
            verify(sub, restrict(values, axis, right), scale << DEG[axis], depth + 1)
        )
    return result


def covers(boxes, target):
    """Recursively partition at box faces. Boundary follows by closedness."""
    (m, _), _, (d, _), (delta, _) = target
    if 9 * (m + delta) >= 13 * D or m + delta + d >= 2 * D:
        return 0
    cuts = [[] for _ in range(4)]
    relevant = []
    for box in boxes:
        if any(
            c >= b or a >= e or c == e
            for (a, b), (c, e) in zip(target, box, strict=True)
        ):
            continue
        contains = True
        for k, ((a, b), (c, e)) in enumerate(zip(target, box, strict=True)):
            for x in (c, e):
                if a < x < b:
                    cuts[k].append(x)
                    contains = False
        if contains:
            return 1
        relevant.append(box)
    if not relevant:
        # Offset strictly into the cell by a fraction of a lattice unit.
        point = tuple(Fraction(100 * a + 1, 100 * D) for a, _ in target)
        raise ValueError(f"Uncovered cell {target}, witness {point}")
    axis = max(range(4), key=lambda k: len(cuts[k]))
    mid = sorted(cuts[axis])[len(cuts[axis]) // 2]
    lo, hi = target[axis]
    return sum(
        covers(relevant, replace(target, axis, pair)) for pair in ((lo, mid), (mid, hi))
    )


def integers(filename):
    with Path(filename).open("r", encoding="ascii") as stream:
        for line in stream:
            for word in line.split():
                assert re.fullmatch(r"[+-]?[0-9]+", word), word
                value = int(word)
                assert -(1 << 63) <= value < (1 << 63)
                yield value


def check(filename, partial=False):
    if not __debug__:
        raise RuntimeError("Do not use -O")
    check_constants()
    data = integers(filename)

    def take(n):
        return tuple(next(data) for _ in range(n))

    k = next(data)
    assert 2 <= k <= D
    knots = [take(2) for _ in range(k)]
    assert knots[0][0] == 0 and knots[-1][0] == knots[-1][1]
    assert all(0 < 5 * s <= D and 0 <= b <= s for b, s in knots)
    assert all(x[0] < y[0] for x, y in pairwise(knots))
    count = next(data)
    assert 1 <= count <= D
    boxes = []
    margins = []
    for number in range(1, count + 1):
        cap, tail, n = take(3)
        assert 3 <= cap <= 256 and 4 <= tail <= 256 and 1 <= n <= D
        box = tuple(take(2) for _ in range(4))
        assert all(a <= b for a, b in box)
        ref = next(data)
        vectors = [take(6) for _ in range(6)]
        scores = take(77)
        for _ in range(n):
            take(19)
        lo, hi = box[1]
        segment = next((a, b) for a, b in pairwise(knots) if a[0] <= lo <= hi <= b[0])
        try:
            margins.extend(verify(box, *controls(box, segment, ref, vectors, scores)))
        except ValueError as exc:
            raise ValueError(f"Box {number}: {exc}") from exc
        boxes.append(box)
    assert next(data, None) is None

    print("Global price boxes", count, "positive subboxes", len(margins))
    if margins:
        print(
            "Minimum certified margin rounded down in units of 10^-10",
            int(min(margins) * 10**10),
        )
    if partial:
        print("Partial check only. No coverage claim.")
    else:
        h = (4 * D + 8) // 9
        target = ((D, D + h), (0, knots[-1][0]), (0, D), (0, h))
        print("Covered parameter cells", covers(boxes, target))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("filename", nargs="?", default="certificate.txt")
    parser.add_argument(
        "--partial", action="store_true", help="omit global domain coverage"
    )
    args = parser.parse_args()
    check(args.filename, args.partial)
