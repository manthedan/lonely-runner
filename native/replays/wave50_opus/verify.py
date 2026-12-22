"""Exact replay for Wave 50-Opus. Integers and Fractions only."""
from fractions import Fraction as F


def need(ok, msg):
    if not ok:
        raise SystemExit("FAIL " + msg)


def norm(x):
    r = x - (x.numerator // x.denominator)
    return min(r, 1 - r)


def certify(V):
    """Greedy open-arc cover of (0,T); returns T and the arc chain (index, centre)."""
    d, t, chain = F(1, len(V) + 1), F(0), []
    while True:
        for i, v in enumerate(V):
            m = (2 * v * t + 1).numerator // (2 * (2 * v * t + 1).denominator)
            if abs(v * t - m) < d:
                chain.append((i, m))
                t = (m + d) / F(v)
                break
        else:
            break
    # independent check: consecutive open arcs overlap strictly, so the union is (0,T)
    arcs = [((m - d) / F(V[i]), (m + d) / F(V[i])) for i, m in chain]
    need(arcs[0][0] < 0, "cover starts below 0")
    need(all(b[0] < a[1] < b[1] for a, b in zip(arcs, arcs[1:])), "strict overlap")
    need(arcs[-1][1] == t, "cover ends at T")
    need(min(norm(v * t) for v in V) == d, "attainment")
    return t, chain


def tau(V):
    need(len(set(V)) == len(V) and min(V) > 0, "distinct positive")
    return min(V) * certify(V)[0]


# ---- 1. integer witnesses -------------------------------------------------
WITNESS = [
    ((100000, 225000, 330000, 900001), F(620000, 900001)),
    ((95000, 228000, 275001, 361000, 475001), F(118750, 82500) * F(275000, 275001)),
    ((1000, 2357, 3240, 4185, 5223, 5786, 7439), F(11125, 7439)),
    ((5000, 6308, 17164, 22899, 28603, 31513, 37144, 40001), F(56875, 41787)),
    ((2000, 4596, 5642, 6479, 8056, 10239, 12308, 15043, 18006), F(5050, 3077)),
    ((10000, 16498, 26651, 37606, 44104, 57295, 61948, 71070, 84070, 100269), F(277500, 170357)),
    ((10000, 26925, 32128, 43240, 50070, 60320, 70209, 76685, 90235, 102923, 111548), F(10625, 6486)),
    ((10000, 36003, 44184, 50556, 56903, 62185, 69308, 79032, 91042, 97546, 108360, 120009),
     F(236000, 161681)),
    ((1000, 4525, 5013, 5532, 5826, 6507, 7170, 7947, 8502, 9406, 10315, 11287, 12253, 14002),
     F(728, 543)),
    ((10000, 15327, 35536, 42635, 49885, 55276, 65159, 78851, 88705, 94315, 103945, 115275,
      121827, 136365, 144626, 160027), F(410000, 301597)),
]


# ---- 2. one-parameter families v(e)=a+b*e ----------------------------------
def family(a, b, e0, limit):
    k = len(a)
    d = F(1, k + 1)
    at = lambda e: [x + y * e for x, y in zip(a, b)]
    T0, chain = certify(at(e0))
    for (i, m), (j, n) in zip(chain, chain[1:]):
        # overlap (m+d)/v_i > (n-d)/v_j is linear in e after clearing denominators
        f = lambda e: (m + d) * at(e)[j] - (n - d) * at(e)[i]
        need(f(F(0)) >= 0 and f(e0) > 0, "family overlap")
    i, m = chain[-1]
    for j in range(k):
        v = at(e0)[j] * T0
        n = v.numerator // v.denominator
        for e in (F(0), e0):
            vi, vj = at(e)[i], at(e)[j]
            need((n + d) * vi <= (m + d) * vj <= (n + 1 - d) * vi, "family attainment")
    need(a[0] * (m + d) / a[i] == limit and b[0] == 0, "family limit")


# ---- 3. exact k=4 bound -----------------------------------------------------
B = F(31, 45)
SC = 9 * 2 ** 24


def close(U):
    R = range(4)
    for m in R:
        for i in R:
            if U[i][m] is None:
                continue
            for j in R:
                if U[m][j] is not None:
                    c = U[i][m] * U[m][j]
                    if U[i][j] is None or c < U[i][j]:
                        U[i][j] = c
    return all(U[i][j] * U[j][i] > 1 for i in R for j in range(i))


def cut(U, i, j, lo, hi):
    W = [r[:] for r in U]
    if hi is not None:
        W[i][j] = min(W[i][j], hi)
    if lo is not None:
        W[j][i] = min(W[j][i], 1 / lo)
    return W if close(W) else None


def children(U, i, c):
    """Full-dimensional parts of U on which time c/(5 v_i) can fail."""
    out, r = [], F(c, 5) / B
    if 1 / U[i][0] < r:
        w = cut(U, 0, i, None, r)
        if w:
            out.append(w)
        U = cut(U, 0, i, r, None)
        if U is None:
            return out
    for j in range(4):
        if j == i:
            continue
        lo, hi = 1 / U[j][i], U[i][j]
        n = (c * lo + 1).numerator // (5 * (c * lo + 1).denominator)
        while F(5 * n - 1, c) < hi:
            if F(5 * n + 1, c) > lo:
                w = cut(U, i, j, F(5 * n - 1, c) if n else None, F(5 * n + 1, c))
                if w:
                    out.append(w)
            n += 1
    return out


def size(U):
    p = 1
    for i in range(4):
        for j in range(i):
            p *= 1 + 100 * int((U[i][j] * U[j][i] - 1) * 10 ** 6)
    return p


def ratio_tree(U, stats, cap=4000):
    todo = [(U, frozenset())]
    while todo:
        U, used = todo.pop()
        cap -= 1
        stats[2] += 1
        if cap < 0:
            return False
        best = None
        for i in range(4):
            c = 1
            while F(c, 5) < B * U[0][i]:
                if (i, c) not in used:
                    ch = children(U, i, c)
                    key = (len(ch), sum(size(w) for w in ch))
                    if best is None or key < best[0]:
                        best = (key, i, c, ch)
                c += 5
        if best is None:
            return False
        todo += [(w, used | {best[1:3]}) for w in best[3]]
    return True


def moving(b):
    """One rising contact c/(5 v_i) <= B valid on the whole box."""
    vs = [(SC, SC)] + b
    for i, (l, h) in enumerate(vs):
        c = 1
        while 9 * c * SC <= 31 * l:
            for j, (p, q) in enumerate(vs):
                n = (c * p - h) // (5 * h)
                if j != i and (n < 0 or c * q > (5 * n + 4) * l):
                    break
            else:
                return True
            c += 5
    return False


def window(b):
    """Longest interval (units 1/5) good for speed 1 and every speed in b."""
    W = [(F(1), 5 * B)]
    for l, h in b:
        N = []
        for s, e in W:
            n = 0
            while F((5 * n + 1) * SC, l) < e:
                p, q = max(s, F((5 * n + 1) * SC, l)), min(e, F((5 * n + 4) * SC, h))
                if q > p:
                    N.append((p, q))
                n += 1
        W = N
    return max((q - p for p, q in W), default=F(0))


def halves(l, h):
    m = (l + h) // 2
    if h - l > SC:
        m = max(m // SC * SC, l + SC)
    return (l, m), (m, h)


def prove4(x0, x1, stats):
    todo = [((x0 * SC, x1 * SC), (x0 * SC, None))]
    while todo:
        x, y = todo.pop()
        stats[0] += 1
        if stats[0] > 10 ** 6:
            return False
        if y[1] is None:
            L = window([x])
            if L * y[0] > 20 * SC:
                continue
            if L == 0 or 4 * (x[1] - x[0]) > SC:
                todo += [(h, y) for h in halves(*x)]
            else:
                m = (int(20 / L) + 1) * SC
                todo += [(x, (y[0], m)), (x, (m, None))]
            continue
        if y[1] < x[0]:
            continue
        L, ok = window([x, y]), True
        if L == 0:
            ok = False
        elif L * y[0] < 2 * SC:
            zs, w = [(y[0], (int(2 / L) + 1) * SC)], max(x[1] - x[0], y[1] - y[0])
            while zs and ok:
                z = zs.pop()
                stats[1] += 1
                if moving([x, y, z]):
                    continue
                if z[1] - z[0] <= max(2 * w, SC // 16):
                    ok = False
                    if 8 * max(w, z[1] - z[0]) <= SC:
                        one = F(1)
                        U = [[one, F(x[1], SC), F(y[1], SC), F(z[1], SC)],
                             [F(SC, x[0]), one, None, None],
                             [F(SC, y[0]), one, one, None], [F(SC, z[0]), None, one, one]]
                        ok = not close(U) or ratio_tree(U, stats)
                else:
                    zs += halves(*z)
        if not ok:
            if (x[1] - x[0]) * y[0] >= (y[1] - y[0]) * x[0]:
                todo += [(h, y) for h in halves(*x)]
            else:
                todo += [(x, h) for h in halves(*y)]
    return True


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def main():
    for V, want in WITNESS:
        got = tau(V)
        need(got == want, f"witness k={len(V)} got {got}")
        print(f"k={len(V)} tau={got} first six decimals {got.numerator * 10**6 // got.denominator}e-6")
    e = F(1, 1000)
    family([F(1), F(9, 4), F(33, 10), F(9)], [0, 0, 0, 1], e, F(31, 45))
    family([F(1), F(12, 5), F(55, 19), F(19, 5), F(5)], [0, 0, 1, 0, 1], e, F(95, 66))
    print("families: 31/45 (k=4), 95/66 (k=5), strict cover for all 0<e<=1/1000")
    for k in range(2, 41):  # mirror-pair ceiling for the consecutive base
        D = k + 1
        units = [r for r in range(1, D) if gcd(r, D) == 1]
        need(min(r for r in units if 2 * r > D) == D - max(r for r in units if 2 * r < D) if D > 2
             else True, "mirror")
    for k in range(2, 8):  # threshold and lacunary bounds on exact samples
        V = [7] + [7 * k - i for i in range(k - 1)]
        need(tau(V) == F(1, k + 1), "threshold")
        W = [1]
        for i in range(k - 1):
            W.append(-(-2 * k * W[-1] // (k - 1)) + i % 2)
        need(tau(W) <= F(k, k + 1), "lacunary")
    total = [0, 0, 0]
    for a in range(1, 20):
        need(prove4(a, a + 1, total), f"k=4 slab {a}")
    print(f"k=4: tau<=31/45 for v2<=20 v1; (x,y) boxes, z boxes, ratio nodes = {total}")
    print("ALL PASS")


if __name__ == "__main__":
    main()
