"""Wave 75C. Projected contact walks, marked variance and shell duals."""

from fractions import Fraction as F
from itertools import product, combinations_with_replacement


def check(v, l):
    if not v:
        raise AssertionError(l)


def quadrature(J, res):
    base = res
    for j in range(1, J + 1):
        base *= j
    rows = []
    for j in range(1, J):
        n = res
        while n > 1 and n * j * j >= 2 * res:
            n //= 2
        check(base % (n * j * (j + 1)) == 0, "quadrature grid")
        step = base // (n * j * (j + 1))
        for h in range(n + 1):
            rows.append(
                (j, base // (j + 1) + h * step, step * (1 if h in (0, n) else 2))
            )
    return base, rows


J = 128
DISC = [56, 56, 48, 48, 40, 40, 30, 30]
BASE, ROWS = quadrature(J, 128)


def cls(i):
    return (i % 2 == 0) + 2 * (i % 3 == 0) + 4 * (i % 5 == 0)


C = [1, 2, 3, 6, 5, 10, 15, 30]
W = [8, 8, 4, 4, 2, 2, 1, 1]


def mean(T):
    return F(sum(w * x for w, x in zip(W, T)), 30)


def support(z, cap, shift):
    scale = BASE * 40 * shift.denominator
    for q in set(z + cap):
        scale *= q.denominator
    cost = [int(v * scale) for v in z]
    low = [0] + [-int(cap[d] * scale) // d for d in range(1, 6)]
    p = [0] + [cost[d % 30] // d for d in range(1, J)]
    check(all(0 < v < 1 for v in z) and min(cap) > 0, "price range")
    check(all(p[d] * d == cost[d % 30] for d in range(1, J)), "integer grid")
    check(min(z) > shift, "nonpositive additional branch")
    offset = [0] + [int(scale * shift) // d for d in range(1, 6)]
    check(
        all(
            offset[d] * d == shift * scale and low[d] * d == -cap[d] * scale
            for d in range(1, 6)
        ),
        "mandatory grid",
    )
    check(
        all(t * (scale // BASE) % 40 == 0 for _, t, _ in ROWS)
        and all(v % 40 == 0 for v in offset),
        "extra branch grid",
    )

    def mandatory(d, t):
        return max(t - p[d], low[d], t - p[d] + (offset[d] - t) // 40)

    total = 0
    for j, x, w in ROWS:
        t = x * (scale // BASE)
        one = mandatory(1, t)
        if j < 2:
            total += w * max(0, one)
            continue
        two = mandatory(2, t)
        three = mandatory(3, t) if j >= 3 else 0
        five = mandatory(5, t) if j >= 5 else 0
        both = ten = fifteen = all3 = 0
        for d in range(4, j + 1):
            if d == 5 or t <= p[d]:
                continue
            v = t - p[d]
            if d % 5 == 0:
                if d % 6 == 0:
                    all3 += v
                elif d % 2 == 0:
                    ten += v
                elif d % 3 == 0:
                    fifteen += v
                else:
                    five += v
            elif d % 6 == 0:
                both += v
            elif d % 2 == 0:
                two += v
            elif d % 3 == 0:
                three += v
            else:
                one += v
        total += w * max(
            0,
            one
            + max(
                0,
                two,
                three,
                two + three + both,
                five,
                five + two + ten,
                five + three + fifteen,
                five + two + three + ten + fifteen + both + all3,
            ),
        )
    free = []
    for i, d in enumerate(C):
        v = z[d % 30]
        u = F(1 - v, 1 + v)
        q = 1 - v - 2 * v * (u + F(u**3, 3) + F(u**5, 5))
        free.append(F(q * W[i], 30) + F((1 - v) * DISC[i], 30 * J))
    for d in (1, 2, 3, 5):
        free[cls(d)] += max(
            F(1, J) - F(z[d], d),
            -F(cap[d], d),
            F(39, 40 * J) - F(z[d] - F(shift, 40), d),
        )
    extra = max(sum(free[i] for i in range(8) if (i & m) == i) for m in range(8))
    return F(total, 2 * scale * BASE) + F(max(0, extra), J)


def pos(x, y):
    if x == y:
        return max(0, x)
    return F(max(0, y) ** 2 - max(0, x) ** 2, 2 * (y - x))


def run(R, m, X, Y, c, tau=F(1, 96)):
    X, Y = [[F(x, 1000) for x in row] for row in (X, Y)]
    c = F(c, 1000)
    slopes = [F(R * y - x, R - 1) for x, y in zip(X, Y)]
    check(min(X) >= c > 0 and all(0 <= s <= 1 for s in slopes), "price slopes")
    check(max(X + Y) < 1 and min(X + Y) > 0, "initial prices")
    T = F(5, 12)
    beta = F(1, 40)
    check(tau == T * beta and min(X) >= tau * (R - 1), "shortfall price")
    rate = F(F(3, 800) * F(3, 20), T * m * (R - 1))
    D = 1 - m * mean(slopes) + beta * rate * (T * m - F(3, 20))
    check(abs(D) <= 1 and F(1, 2) + F(m * m * R, (R + 1) ** 2) <= 2, "curvature")

    def Z(a):
        return [x + (a - 1) * v for x, v in zip(X, slopes)]

    def test(a, b):
        A, B = Z(a), Z(b)
        fac = F(1, a + b)

        g = mean(
            [
                T * pos(c - y + (b - 1) * tau, c - y + (b - 1) * T)
                + (1 - T) * pos(c - y + (b - 1) * T, c - y + b - 1)
                for y in B
            ]
        )
        L = a * b - F(m * (b * mean(A) + a * mean(B)), 2)
        L += beta * rate * (T * m * (a * b - F(a + b, 2)) - F(3 * a * b, 20))
        S = F(0)
        for i, j in product(C, repeat=2):
            if cls(i) & cls(j):
                continue
            z = [(A[cls(i * d)] + B[cls(j * d)]) * fac for d in range(30)]
            shift = T * (a + b - 2) * fac
            cap = [(c + B[cls(j * d)] - tau * (b - 1)) * fac for d in range(30)]
            S += W[cls(i)] * W[cls(j)] * support(z, cap, shift)
        return fac * (L - F(m * m * (a - b) * g, 4)) - F(
            m * m * F(608, 1000) * (a + b) * S, 4 * 576
        )

    points = {}

    def get(a, b):
        if (a, b) not in points:
            points[a, b] = test(a, b)
            check(points[a, b] > F(1, 10000), ("edge", a, b))
        return points[a, b]

    def edge(f, l, r, bound):
        error = F(bound * (r - l) ** 2, 8)
        if min(f(l), f(r)) > error:
            return
        h = F(l + r, 2)
        edge(f, l, h, bound)
        edge(f, h, r, bound)

    edge(lambda a: get(a, 1), 1, R, F(1, 2))
    edge(lambda b: get(R, b), 1, R, 2)
    print(
        "ratio",
        R,
        "cost excluded",
        m,
        "edge points",
        len(points),
        "minimum in millionths",
        int(10**6 * min(points.values())),
        flush=True,
    )


C6 = (1, 2, 3, 6)
W6 = (2, 2, 1, 1)


def cls6(i):
    return (i % 2 == 0) + 2 * (i % 3 == 0)


G = F(6079, 10000)


REF2 = (
    "000000000000004030202000101010101000000080706050403020201010101010100000"
    "00807060504030202010101010101000a090807060504030202010101010101000000000"
    "000000000000000000000000000020200000101010101010100000000000000000000000"
    "000000403030202020101010101010101010000000000000000000000000000040003020"
    "202000101010101010101000000000000000a09080706050404030302020201010101010"
    "10101010a0a0908070605040302020101010101010000000000000000000000061514141"
    "3131002020001010101010101010000000000000aeae9e81716151414130302020201010"
    "101010101010100000000000000000000000000000410031002020001010101010101010"
    "000000000000a2a29282716150404030302020201010101010101010100000000000bfa3"
    "a39382716151414131312020201010101010101010100000000000000000000000000000"
    "002000000000101010101010101000000000000000000000003000202020001010101010"
    "101010101010000000000000000000000000002020200000001010101010101010100000"
    "000000000000004030302020202010101010101010101010101000000000000000000040"
    "303020202020101010101010101010101010"
)
MOVES2 = [
    (213, 0, 0),
    (146, 1, 0),
    (17, 295, 0),
    (161, 1023, 0),
    (280, 0, 0),
    (86, 0, 0),
    (11, 1, 0),
    (420, 1, 0),
    (51, 1023, 0),
]


def witness():
    # Wave 73C Step 21 uses the references with only the nine balance transfers.
    R = 2
    REFERENCE, MOVES = REF2, MOVES2
    mass = {1: F(13 * 9, 160), 2: F(13 * 11, 160)}
    check(sum(mass.values()) == F(13, 8), "cost")
    types = list(product(mass, C6))
    cells = []
    for (a, i), (b, j) in combinations_with_replacement(types, 2):
        if cls6(i) & cls6(j):
            continue
        B, A = F(a + b, 2), F(b - a, 2)
        cuts = sorted(
            {F(k, 12) for k in range(6 * (a + b) + 1)}
            | {F(s, d) for d in range(1, 11) for s in (A, B)}
        )
        for x, y in zip(cuts, cuts[1:]):
            cells.append((a, i, b, j, x, y))
    check(len(REFERENCE) == 2 * len(cells) == 972, "contact cells")

    def column(k, f, g):
        a, i, b, j, x, y = cells[k]
        check(
            g & f == g
            and 2 * y * f.bit_length() <= a + b
            and 2 * y * g.bit_length() <= b - a,
            "orders and matching",
        )
        q = F(6079, 10000) * mass[a] * mass[b] * W6[cls6(i)] * W6[cls6(j)] * (y - x)
        q *= F(1 if (a, i) == (b, j) else 2, 24 * a * b)
        v = [F(0)] * 10
        for d in range(1, f.bit_length() + 1):
            if not (f >> (d - 1)) & 1:
                continue
            w = (g >> (d - 1)) & 1
            width = max(0, min(y, F(a + b, 24 * d)) - x)
            hits = (a == 1 and d * i % 6 != 0) + (b == 1 and d * j % 6 != 0)
            v[9] += F(q * width * hits, d * (y - x))
            v[(a // 2) * 4 + cls6(d * i)] += F(q * (1 + w), 2 * d)
            v[(b // 2) * 4 + cls6(d * j)] += F(q * (1 - w), 2 * d)
            v[8] += F(q * (1 - w) * (x + y), 2)
        return v

    ideals = [
        s
        for s in range(1024)
        if all(
            not (s >> (d - 1)) & 1 or (s >> (e - 1)) & 1
            for d in range(1, 11)
            for e in range(1, d)
            if d % e == 0
        )
    ]

    def mask(s):
        return {"b": 959, "e": 5, "f": 31}.get(s, (1 << int(s, 16)) - 1)

    refs = [
        (k, mask(REFERENCE[2 * k]), mask(REFERENCE[2 * k + 1]))
        for k in range(len(cells))
    ]
    cols = {k: column(*k) for k in refs + MOVES}
    target = [F(mass[a] * W6[cls6(i)], 6 * a) for a, i in types] + [F(1)]

    rhs = [t - sum(v) for t, v in zip(target, zip(*(cols[k] for k in refs)))]
    mat = [[x - y for x, y in zip(cols[k], cols[refs[k[0]]])] for k in MOVES]
    system = [list(v) + [b] for v, b in zip(zip(*mat), rhs)]
    for i in range(9):
        j = next(j for j in range(i, 9) if system[j][i])
        system[i], system[j] = system[j], system[i]
        system[i] = [F(x, system[i][i]) for x in system[i]]
        for h in range(9):
            if h != i:
                system[h] = [x - system[h][i] * y for x, y in zip(system[h], system[i])]
    sol = [r[9] for r in system]
    weights = {k: F(1) for k in refs}
    for k, x in zip(MOVES, sol):
        weights[k] = x
        weights[refs[k[0]]] -= x
    check(min(weights.values()) >= 0, "weights")
    for k, f, g in weights:
        check(f in ideals and g in ideals, "ideal")
    for k in range(len(cells)):
        check(sum(w for (l, f, g), w in weights.items() if l == k) == 1, "mixture")
    check(
        all(
            sum(cols[k][z] * w for k, w in weights.items()) == t
            for z, t in enumerate(target)
        ),
        "balances and volume",
    )

    optimum = F(5675289424388182171300201, 341356198725668044800000000)
    check(
        sum(cols[k][9] * w for k, w in weights.items()) == optimum, "Step 21 objective"
    )

    # Net mixed and direct long measures in the separation variable.
    for (k, f, g), r in weights.items():
        a, i, b, j, x, y = cells[k]
        if b != R or not r:
            continue
        mult = 1 if (a, i) == (b, j) else 2
        for d in range(1, 11):
            if (f ^ g) >> (d - 1) & 1:
                density = (
                    G
                    * mass[a]
                    * mass[b]
                    * W6[cls6(i)]
                    * W6[cls6(j)]
                    * mult
                    * r
                    * F(1, 24 * a * b * d * d)
                )
                yield a, cls6(d * j), x * d, y * d, density


def mean6(w):
    return F(sum(v * n for v, n in zip(w, W6)), 6)


def gain(x, y, u, v, k, N):
    total = F(0)
    for d in range(1, N + 1):
        A = F(d * (x + y), 2)
        for i, j in product(C6, repeat=2):
            if cls6(i) & cls6(j):
                continue
            w = u[cls6(d * i)] * v[cls6(d * j)]
            B = F(2 * d * x * y * w, k)
            check(A == B == 0 or 0 <= B < A, "central cap")
            J = 1 if A >= 1 else 1 - F((1 - A) ** 2, 1 - B)
            total += F(G * W6[cls6(i)] * W6[cls6(j)] * w * J, 24 * d * d)
    return total


def harmonic(N):
    return sum(F(1, d) for d in range(1, N + 1))


def window_and_table():
    u = [F(z, 50) for z in (20, 35, 30, 50)]
    x = F(1, 96)
    N = 300
    dx = x * mean6([z * z for z in u])
    L = F(5, 12)
    threshold = F(3, 20)
    target = F(143, 320) * L
    for p in (threshold, target):
        k = 2 * p * mean6(u)
        check(k > 2 * x, "window cap")
        v = gain(x, x, u, u, k, N)
        check(2 * gain(F(0), x, u, u, k, N) >= v, "axis chord")
        check(
            v > F(3, 800) * 2 * mean6(u) * harmonic(N) and p * v > dx, "affine credit"
        )
    required = F(target * v - dx, 2 * mean6(u) * harmonic(N))
    bound = F(0)
    for a, j, s, t, density in witness():
        h = L if a == 2 else F(L, 2)
        bound += density * F(max(0, h - s) ** 2 - max(0, h - t) ** 2, 2)
    check(bound < F(148, 10**6) < required, "projected contacts")
    print(
        "maximizer upper and lower in hundred-millionths",
        int(bound * 10**8),
        int(required * 10**8),
        flush=True,
    )


def old_corner():
    # Midpoint lower sums for the exact old support at a=b=1.
    for m, x, c in [(F(809, 500), 542, 272), (F(159, 100), 396, 275)]:
        Z = [F(x, 1000)] + [F(c, 1000)] * 3
        support6 = F(0)
        for i, j in product(C6, repeat=2):
            if cls6(i) & cls6(j):
                continue
            z = [F(Z[cls6(i * d)] + Z[cls6(j * d)], 2) for d in range(6)]
            cap = [F(Z[1] + Z[cls6(j * d)], 2) for d in range(6)]
            for n, x0, w in ROWS:
                if x0 == BASE // n:
                    continue
                if x0 > BASE // (n + 1):
                    w //= 2
                s = F(2 * x0 + w, 2 * BASE)
                v = [F(0)] * 4
                for d in range(1, n + 1):
                    t = s - F(z[d % 6], d)
                    v[cls6(d)] += max(t, -F(cap[d], d)) if d <= 3 else max(t, 0)
                a, b, e, f = v
                support6 += F(
                    W6[cls6(i)] * W6[cls6(j)] * w * max(0, a + max(0, b, e, b + e + f)),
                    24 * BASE,
                )
        check(m * mean6(Z) + m * m * G * support6 > 1, "old exact corner obstructed")


def check_classes():
    zeta = sum(F(1, j * j) for j in range(1, 201))
    check(
        G * (zeta + F(1, 200)) < 1 < F(608, 1000) * (zeta + F(1, 201)),
        "primitive density",
    )
    check(
        sum(
            W[cls(i)] * W[cls(j)]
            for i, j in product(C, repeat=2)
            if not cls(i) & cls(j)
        )
        == 576,
        "primitive mass",
    )
    for k in range(8):
        check(cls(C[k]) == k and sum(cls(i) == k for i in range(30)) == W[k], "class")
        disc = max(
            30 * sum(cls(n) == k for n in range(i, i + j)) - W[k] * (j - 1)
            for i in range(30)
            for j in range(1, 31)
        )
        check(disc == DISC[k], "interval discrepancy")


A2 = (
    2,
    F(1618, 1000),
    [580, 272, 272, 272, 430, 272, 272, 272],
    [693, 423, 542, 265, 584, 361, 450, 222],
    272,
)
A3 = (
    3,
    F(1590, 1000),
    [418, 275, 275, 275, 326, 275, 275, 275],
    [683, 469, 594, 335, 591, 414, 489, 303],
    275,
)


if __name__ == "__main__":
    check_classes()
    old_corner()
    window_and_table()
    run(*A2)
    run(*A3)
