"""Integer verification for three families, using degree-four polarization."""

from functools import lru_cache
from itertools import combinations, combinations_with_replacement

if not __debug__:
    raise RuntimeError("Enable assertions")

D = 30 * 2**30
I = range(3)
L = range(5)


def weights():
    yield (4, 4, 4)
    for i in I:
        yield tuple(6 if i == j else 3 for j in I)
        yield tuple(0 if i == j else 6 for j in I)


def row(B, x):
    return [sum(B[3 - i - j] * x[j] for j in I if j != i) for i in I]


@lru_cache(maxsize=80000)
def evaluate(B, save, point):
    H = point[:3]
    s = point[3:]
    d = sum(H + s) // 2
    S = [sum(s) - x for x in s]

    def Q(x):
        return (6 * d * d - 3 * d * x + x * x) * x

    U = [Q(x) for x in H]
    G = row(B, H)
    A = [6 * d - G[i] - 3 * S[i] for i in I]
    C = row(B, [6 * d * d * H[i] - U[i] for i in I])
    base = 72 * d**4
    out = []
    if save:
        C[1] -= 12 * d * s[0] ** 2
        base += d * (12 * H[1] * s[0] ** 2 - H[1] ** 3)
    for i in I:
        h, r, a = H[i], s[i], A[i]
        base -= (
            6 * d * d * h * G[i]
            + 2 * a * U[i]
            + 6 * S[i] * Q(h + r)
            + 36 * d * d * r * r
        )
        out.extend(
            (12 * a * d * h * (d - h) + C[i] * h, 2 * a * h**3, 2 * a * U[i] + C[i] * h)
        )
    return (base, *out)


def add(points):
    return tuple(map(sum, zip(*points, strict=True)))


@lru_cache(maxsize=70000)
def polar(B, save, vertices):
    v = [0] * 10
    for n in range(1, 5):
        for part in combinations(vertices, n):
            c = evaluate(B, save, add(part))
            if n % 2:
                v = [x - y for x, y in zip(v, c, strict=True)]
            else:
                v = [x + y for x, y in zip(v, c, strict=True)]
    return v[0] + sum(min(0, *v[j : j + 3]) for j in (1, 4, 7))


def verify(points, depth=0):
    if any(min(p[i] + p[3 + i] for p in points) > D for i in I):
        return 1
    assert depth < 30, (depth, [[x / D for x in p] for p in points])
    cells = list(combinations_with_replacement(points, 4))
    cells.sort(key=lambda t: len(set(t)))
    for B in weights():
        for save in (True, False):
            if all(polar(B, save, t) > 0 for t in cells):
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
    H = [(0, 24, 24), (0, 30, 18), (18, 30, 0), (30, 18, 0), (30, 9, 9)]
    R = [(12, 0, 0), (6, 6, 0), (4, 4, 4), (6, 0, 6)]
    total = 0
    for i in range(1, 4):
        for j in range(1, 3):
            for jumps in combinations(range(4), 2):
                points = []
                for k in L:
                    a = sum(x < k for x in jumps)
                    b = k - a
                    pt = H[[0, i, i + 1][a]] + R[[0, j, j + 1][b]]
                    points.append(tuple(v * (D // 30) for v in pt))
                total += verify(sorted(points))
    print("certified leaves", total)


if __name__ == "__main__":
    test()
