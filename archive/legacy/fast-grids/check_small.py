"""Exact verification for the inequality (7). Run with assertions enabled."""

from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product

if not __debug__:
    raise RuntimeError("Enable assertions")

D = 60 * 2**45
I = range(3)
L = range(7)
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
    H, s = point[:3], point[3:6]
    t = point[6]
    assert sum(point[3:]) % 2 == 0
    d = 5 * sum(point[3:]) // 2
    p = d - t

    def u(x):
        return (6 * d * p - 3 * p * x + x * x) * x

    U = list(map(u, H))
    A = [12 * d] * 3
    C = [0] * 3
    base = 72 * p * d**3 - 12 * t * d**3
    for b, (i, j) in zip(B, EDGES, strict=True):
        A[i] -= b * H[j]
        A[j] -= b * H[j]
        C[j] += b * (6 * d * p * H[j] - U[i])
        base += b * (
            U[i] * H[j]
            + U[j] * H[j]
            - 6 * d * p * H[j] ** 2
            - 3 * d * (H[i] - H[j]) * H[j] ** 2
        )
    out = []
    for i in I:
        h, r, a = H[i], s[i], A[i]
        R = sum(s[i + 1 :])
        f = u(h + r) - U[i]
        base -= 12 * d * U[i] + 36 * d * p * r * r + 12 * R * f
        out.extend(
            (
                a * h**3,
                (6 * p * a * (d - h) + C[i]) * h,
                (3 * p * a * (2 * d - h) + C[i]) * h,
                12 * R * (6 * d * p * r - f),
                12 * R * h**3,
                72 * p * R * r * h,
            )
        )
    for r, k in TAGS[1:]:
        out.extend(
            (
                12 * p * H[max(r, k)] * s[r] ** 2 - d * H[k] ** 3,
                12 * p * s[r] ** 2 * H[k],
            )
        )
    return base, *out


@lru_cache(maxsize=110000)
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
    if any(min(p[i] + p[3 + i] - D for p in points) > 0 for i in I):
        return 1
    assert depth < 45, (depth, [[x / D for x in p] for p in points])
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
    E, F, G, H = (60, 36, 0), (48, 48, 0), (32, 32, 32), (60, 18, 18)
    R = [(24, 0, 0, 0), (0, 24, 0, 0), (0, 0, 24, 0)]
    Q = [tuple(v * 7 // 8 for v in p[:3]) + (3,) for p in R]
    total = 0
    for face in [(E, F, G), (E, G, H), ((60, 0, 0), E, H)]:
        tet = [(0, 0, 0), *face]
        for j in range(3):
            prism = R[: j + 1] + Q[j:]
            for jumps in combinations(range(6), 3):
                points = []
                for k in L:
                    a = sum(x < k for x in jumps)
                    b = k - a
                    pt = tet[a] + prism[b]
                    points.append(tuple(v * (D // 60) for v in pt))
                total += verify(sorted(points))
        print("running total", total, flush=True)
    assert total == 5628
    print("certified leaves", total)


if __name__ == "__main__":
    test()
