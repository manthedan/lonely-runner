"""Exact verification for overlapping grids. Run with assertions enabled."""

from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product

if not __debug__:
    raise RuntimeError("Enable assertions")

D = 30 * 2**38
I = range(3)
L = range(5)
EDGES = tuple(combinations(I, 2))
TAGS = ((-1, -1), (0, 1), (1, 0), (2, 1), (1, 2), (2, 0), (0, 2))
WEIGHTS = (
    (8, 8, 8),
    (12, 12, 0),
    (12, 9, 3),
    (9, 9, 6),
    (12, 6, 6),
    (12, 3, 9),
    (12, 0, 12),
    (9, 12, 3),
    (9, 6, 9),
    (6, 12, 6),
    (6, 9, 9),
    (6, 6, 12),
    (0, 12, 12),
)


def add(points):
    return tuple(map(sum, zip(*points, strict=True)))


@lru_cache(maxsize=40000)
def evaluate(B, point):
    H, s = point[:3], point[3:]
    d = sum(H + s) // 2

    def u(x):
        return (6 * d * d - 3 * d * x + x * x) * x

    U = list(map(u, H))
    A = [12 * d] * 3
    C = [0] * 3
    base = 72 * d**4
    for b, (i, j) in zip(B, EDGES, strict=True):
        A[i] -= b * H[j]
        A[j] -= b * H[j]
        C[j] += b * (6 * d * d * H[j] - U[i])
        base += b * (
            U[i] * H[j]
            + U[j] * H[i]
            - 6 * d * d * H[i] * H[j]
            - (H[i] - H[j]) * H[j] ** 3
        )
    out = []
    for i in I:
        h, r, a = H[i], s[i], A[i]
        R = sum(s[i + 1 :])
        f = u(h + r) - U[i]
        base -= 12 * d * U[i] + 36 * d * d * r * r + 12 * R * f
        out.extend(
            (
                a * h**3,
                (6 * d * a * (d - h) + C[i]) * h,
                (3 * d * a * (2 * d - h) + C[i]) * h,
                12 * R * (6 * d * d * r - f),
                12 * R * h**3,
                72 * d * R * r * h,
            )
        )
    for r, k in TAGS[1:]:
        out.extend(
            (d * (12 * H[max(r, k)] * s[r] ** 2 - H[k] ** 3), 12 * d * s[r] ** 2 * H[k])
        )
    return base, *out


@lru_cache(maxsize=35000)
def polar(B, vertices):
    v = [0] * 31
    for n in range(1, 5):
        for part in combinations(vertices, n):
            c = evaluate(B, add(part))
            if n % 2:
                v = [x - y for x, y in zip(v, c, strict=True)]
            else:
                v = [x + y for x, y in zip(v, c, strict=True)]
    return v


def positive(v, tag, flags):
    b = v[0]
    k = TAGS[tag][1]
    if tag:
        b += v[17 + 2 * tag]
    if b <= 0:
        return False
    for i, on in enumerate(flags):
        r = 1 + i * 6
        e, x, y, p, l, z = v[r : r + 6]
        shift = v[18 + 2 * tag] if i == k else 0
        if on:
            e -= l
            shift += z
        else:
            b -= p
        b += min(0, e) + min(0, x - shift, y - shift)
    return b > 0


def verify(points, depth=0):
    if any(min(p[i] + p[3 + i] for p in points) > D for i in I):
        return 1
    assert depth < 38, (depth, [[x / D for x in p] for p in points])
    cells = list(combinations_with_replacement(points, 4))
    cells.sort(key=lambda t: len(set(t)))
    for B in WEIGHTS:
        choices = list(product(range(len(TAGS)), product((0, 1), (0, 1), (1,))))
        for t in cells:
            v = polar(B, t)
            choices = [
                (tag, flags) for tag, flags in choices if positive(v, tag, flags)
            ]
            if not choices:
                break
        if choices:
            return 1
    i, j = max(
        combinations(L, 2),
        key=lambda ij: sum(
            (u - v) ** 2 for u, v in zip(points[ij[0]], points[ij[1]], strict=True)
        ),
    )
    totals = add((points[i], points[j]))
    assert all(t % 2 == 0 for t in totals)
    mid = tuple(t // 2 for t in totals)
    return sum(
        verify(sorted([mid if r == k else p for r, p in enumerate(points)]), depth + 1)
        for k in (i, j)
    )


def test():
    H = [(30, 18, 0), (24, 24, 0), (16, 16, 16), (30, 9, 9)]
    R = [(12, 0, 0), (0, 12, 0), (0, 0, 12)]
    total = 0
    for i in (1, 2):
        for jumps in combinations(range(4), 2):
            points = []
            for k in L:
                a = sum(x < k for x in jumps)
                b = k - a
                pt = H[[0, i, i + 1][a]] + R[b]
                points.append(tuple(v * (D // 30) for v in pt))
            total += verify(sorted(points))
    print("certified leaves", total)


if __name__ == "__main__":
    test()
