"""Exact integral of the three-omission cost for seven positions and word 3."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Assertions required.")


def mass(k, x):
    return sum((-1) ** a * comb(k, a) * max(0, x - a) ** (k - 1) for a in range(k + 1))


def sections(k):
    """Triangulate each signed order section by monotone paths."""
    den = 0
    for signs in product((-1, 1), repeat=k):
        t = [sum(signs[i:]) for i in range(k + 1)]
        pos = [i for i, v in enumerate(t) if v > 0]
        neg = [i for i, v in enumerate(t) if v < 0]
        zload = [i for i, v in enumerate(t) if v == 0]
        if not pos or not neg:
            continue

        def point(i, j, a, signs=signs):
            return tuple(
                (1 + signs[u] * (a * (u >= i) + (1 - a) * (u >= j))) / 2
                for u in range(k)
            )

        zpts = tuple(point(i, i, F(1)) for i in zload)
        for path in combinations(range(len(pos) + len(neg) - 2), len(pos) - 1):
            a = b = 0
            w = F(k)
            pts = list(zpts)
            for i in pos + neg:
                w /= abs(t[i])
            for j in range(len(pos) + len(neg) - 1):
                i, other = pos[a], neg[b]
                B = F(-t[other], t[i] - t[other])
                pts.append(point(i, other, B))
                w *= B * t[i]
                if j in path:
                    a += 1
                else:
                    b += 1
            assert len(pts) == k
            den += w
            yield w, tuple(pts)
    assert den == 2 ** (k - 1) * mass(k, F(k, 2)) / factorial(k - 1)


def minima(A):
    """Row minima give an affine term. Keep only undominated residual forms."""
    k = len(A)
    base = [min(v) for v in A]
    total = F(sum(base), k)
    if any(all(x == y for x, y in zip(col, base)) for col in zip(*A)):
        return total
    B = [[x - y for x, y in zip(col, base)] for col in zip(*A)]
    kept = []
    for b in B:
        if not any(all(x <= y for x, y in zip(a, b)) for a in kept):
            kept = [a for a in kept if not all(x <= y for x, y in zip(b, a))]
            kept.append(b)
    return total + split(tuple(sorted(zip(*kept))))


@cache
def split(A):
    """Cut an edge where the first two affine forms agree."""
    x = [a[0] - a[1] for a in A]
    i, j = x.index(min(x)), x.index(max(x))
    p = F(x[j], x[j] - x[i])
    row = tuple(p * u + (1 - p) * v for u, v in zip(A[i], A[j]))
    return p * minima(A[:i] + (row,) + A[i + 1 :]) + (1 - p) * minima(
        A[:j] + (row,) + A[j + 1 :]
    )


def calc(k, a):
    total = den = 0
    S = list(sections(k))
    print("simplices", len(S), flush=True)
    for w, pts in S:
        rank = sorted(range(k), key=lambda i: sum(t[i] for t in pts))
        pos = {i: j for j, i in enumerate(rank)}
        accum = 0
        for left in combinations(range(k), a):
            unused = [i for i in range(k) if i not in left]
            for mid in permutations(unused, 2):
                right = [i for i in unused if i not in mid]
                masks = []
                for h in range(4):
                    ones = sorted(
                        list(left) + list(mid[: max(0, h - 1)]),
                        key=pos.get,
                        reverse=True,
                    )[:h]
                    r = sorted(right + list(mid[h:]), key=pos.get)[: 3 - h]
                    masks.append((ones, r))
                A = tuple(
                    tuple(
                        h - sum(y[i] for i in ones) + sum(y[i] for i in r)
                        for h, (ones, r) in enumerate(masks)
                    )
                    for y in pts
                )
                accum += minima(A)
        total += w * accum
        den += w * comb(k, a) * (k - a) * (k - a - 1)
    assert len(S) == 100
    assert total / den == F(92720237, 118681920)
    print("Word 3 exact mean", total / den)


if __name__ == "__main__":
    calc(7, 2)
