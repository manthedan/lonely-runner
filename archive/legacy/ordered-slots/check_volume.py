"""Exact clipped sections by vertex cuts and coning over faces."""

from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd

if not __debug__:
    raise RuntimeError("Assertions required.")


def bits(x):
    while x:
        yield (x & -x).bit_length() - 1
        x &= x - 1


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def det(A):
    if not A:
        return 1
    if len(A) == 1:
        return A[0][0]
    if len(A) == 2:
        return A[0][0] * A[1][1] - A[0][1] * A[1][0]
    n = len(A)
    M = list(map(list, A))
    last = sign = 1
    for i in range(n - 1):
        if not M[i][i]:
            r = next((r for r in range(i + 1, n) if M[r][i]), None)
            if r is None:
                return 0
            M[r], M[i] = M[i], M[r]
            sign = -sign
        m = M[i][i]
        for j in range(i + 1, n):
            h = M[j][i]
            for k in range(i + 1, n):
                value = m * M[j][k] - h * M[i][k]
                assert value % last == 0
                M[j][k] = value // last
        last = m
    return sign * M[-1][-1]


def vertices(widths, more, detail=False):
    n = len(widths)
    facets = []
    for i, w in enumerate(widths):
        E = tuple(int(i == j) for j in range(n))
        facets.extend([(0,) + E, (w,) + tuple(-v for v in E)])
    pts = [(1,) + tuple(x) for x in product(*[(0, w) for w in widths])]
    active = [sum(1 << (2 * i + int(x[i + 1] > 0)) for i in range(n)) for x in pts]
    for f in more:
        cost = [dot(f, x) for x in pts]
        if min(cost) >= 0:
            continue
        flag = 1 << len(facets)
        masks = [0] * len(facets)
        for i, a in enumerate(active):
            for j in bits(a):
                masks[j] |= 1 << i
        facets.append(f)
        keep = [i for i, v in enumerate(cost) if v >= 0]
        plus = [i for i in keep if cost[i]]
        minus = [i for i, v in enumerate(cost) if v < 0]
        new = [pts[i] for i in keep]
        masks_new = [active[i] + (0 if cost[i] else flag) for i in keep]
        for i in plus:
            a = active[i]
            for j in minus:
                same = a & active[j]
                if same.bit_count() < n - 1:
                    continue
                possible = (1 << len(pts)) - 1
                for v in bits(same):
                    possible &= masks[v]
                    if possible.bit_count() == 2:
                        break
                if possible.bit_count() > 2:
                    continue
                x = tuple(cost[i] * b - cost[j] * a for a, b in zip(pts[i], pts[j]))
                d = gcd(*x)
                new.append(tuple(v // d for v in x))
                masks_new.append(same | flag)
        pts, active = new, masks_new
    if detail:
        print("vertices", len(pts), "facets", len(facets), flush=True)
    masks = [0] * len(facets)
    for i, a in enumerate(active):
        for j in bits(a):
            masks[j] |= 1 << i
    return pts, facets, masks


def volume(widths, more, detail=False):
    P, A, Faces = vertices(widths, more, detail)
    n = len(widths)
    store = {}
    stats = [0] * (n + 1)

    def V(mask, B, I):
        d = n - len(B)
        if mask in store:
            vol, J, mult = store[mask]
            div = abs(det(tuple(tuple(row[j] for j in J) for row in B)))
            assert div
            return vol * mult / div
        stats[d] += 1
        if d == 0:
            assert mask.bit_count() == 1
            mult = abs(det(B))
            vol = F(1, mult)
        else:
            mult = abs(det(tuple(tuple(row[j] for j in I) for row in B)))
            assert mult
            hits = {}
            for i, f in enumerate(Faces):
                m = mask & f
                if m != mask and m.bit_count() >= d:
                    hits[m] = i
            # cone from most incident vertex
            masks = []
            for m in sorted(hits, key=int.bit_count, reverse=True):
                if not any(m & t == m for t in masks):
                    masks.append(m)
            assert masks and mask.bit_count() >= d + 1
            origin = max(bits(mask), key=lambda i: sum(m >> i & 1 for m in masks))
            x = P[origin]
            vol = 0
            for m in masks:
                if m >> origin & 1:
                    continue
                a = A[hits[m]]
                lag = dot(a, x)
                assert lag > 0
                C = B + (a[1:],)
                if m in store:
                    nxt = V(m, C, ())
                else:
                    for j in range(n):
                        if j not in I:
                            J = I + (j,)
                            if det(tuple(tuple(row[t] for t in J) for row in C)):
                                break
                    else:
                        assert False
                    nxt = V(m, C, J)
                vol += lag * nxt
            vol /= x[0] * d
        store[mask] = vol, I, mult
        return vol

    ans = V((1 << len(P)) - 1, (), ())
    if detail:
        print("Cones evaluated by dimension", stats, flush=True)
    return ans


def monotone(L, R, mid, p, q, m=None, detail=False):
    # First p decreasing, last q increasing
    w = (L,) * p + tuple(mid) + (R,) * q
    n = len(w)
    d = p + q - 1
    h = n - d
    S = sum(w)
    if m is None:
        assert S % 2 == 0
        m = S // 2
    x = [(0,) + tuple(int(i == j) for j in range(n)) for i in range(n - 1)]
    x.append((m,) + (-1,) * (n - 1) + (0,))

    def lin(c, z=0, *terms):
        return tuple(
            a + sum(b * y[i] for b, y in terms)
            for i, a in enumerate((c,) + (0,) * (n - 1) + (z,))
        )

    aux = []
    for i in range(p - 1):
        aux.append(lin(0, 0, (1, x[i]), (-1, x[i + 1])))
    for i in range(n - q, n - 1):
        aux.append(lin(0, 0, (-1, x[i]), (1, x[i + 1])))
    aux.extend([x[-1], lin(w[-1], 0, (-1, x[-1]))])
    for j in range(h + 1):
        for a in combinations(range(p + j - 1), j):
            if tuple(i for i in a if i < p) != tuple(range(sum(i < p for i in a))):
                continue
            for b in combinations(range(p + j, n), h - j):
                if tuple(i for i in b if i >= n - q) != tuple(
                    range(n - q, n - q + sum(i >= n - q for i in b))
                ):
                    continue
                aux.append(
                    lin(
                        sum(w[i] for i in a),
                        -1,
                        *[(-1, x[i]) for i in a],
                        *[(1, x[i]) for i in b],
                    )
                )
    num = volume(w[:-1] + (S,), aux, detail) * factorial(p) * factorial(q)
    M = min(m, S - m)
    W = 0
    T = 0
    for A in product(*[(0, a) for a in w]):
        delta = max(0, M - sum(A))
        base = (-1) ** sum(bool(x) for x in A) * delta ** (n - 1)
        W += base
        T += base * delta
    avg = num * factorial(n - 1) / W
    s = M - F(T, n * W)
    f = (S - (2 + F(1, h)) * avg) / (s - avg)
    assert 0 <= avg < s and f > 2 + F(1, h)
    return avg, s, f


def main():
    for k, h, best in [
        (7, 3, (200, 205, (175, 196), 690)),
        (8, 3, (100, 100, (93, 93), 393)),
        (10, 4, (100, 102, (92, 90, 98), 493)),
    ]:
        d = k - h
        limit = {7: F("2.973012"), 8: F("2.820075"), 10: F("2.71739")}[k]
        for p in range((d + 1) // 2 + 1):
            q = d + 1 - p
            if p == ((d + 1) // 2):
                L, R, mid, m = best
            else:
                L = R = 2
                mid = (2,) * (h - 1)
                m = k
            M, W, f = monotone(L, R, mid, p, q, m)
            print(k, "slots, prefix", p, "bound", f, flush=True)
            assert f < limit
            if k <= 8:
                assert M / (h * (W - M)) < (F(".15") if k == 7 else F(".11"))


if __name__ == "__main__":
    main()
