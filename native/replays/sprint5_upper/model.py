"""Shared limiting inequalities, Sprint 5 upper. Sieve adapted from Sprint 4 profile/ledger.py.
Class suffixes 4 and 2 mean residue 0 and 2 mod 4. Indices are bins of size 1/N.
All constraints are integer after row-wise denominator clearing."""

from fractions import Fraction as F
from math import isqrt, lcm

N = 24
H = 9 * N // 4
M = 8192
MASS = 10**30
SCALE = 10**14


def check(test, *why):
    if not test:
        raise ValueError(why)


def ceildiv(a, b):
    return -((-a) // b)


def sieve():
    """CDF upper bounds at j/M and bounds for the CDF divided by its argument."""
    d = [0] * (M + 1)
    d[M] = MASS
    mean = square = F(1)
    for p in range(3, 4097, 2):
        if any(p % q == 0 for q in range(3, isqrt(p) + 1, 2)):
            continue
        mean *= 1 + F(1, p * (p - 1))
        square *= 1 + F(2 * p - 1, p * (p - 1) ** 2)
        for k in range(1, M + 1):
            if not d[k]:
                continue
            s = ceildiv(d[k], p)
            d[k] -= s
            d[k * (p - 1) // p] += s
    check(sum(d) == MASS and d[0] == 0)
    check(mean * F(4096, 4095) < F(13, 10) and square * F(4096, 4093) < 2)
    # Three odd-residue-product bounds and one directed finite convolution.
    for j in range(1, M + 1):
        d[j] += d[j - 1]
    c = [0]
    r = [0]
    for j in range(1, M + 1):
        b = min(M, j * 512 // 511)
        cap = min(F(j, M), F(2 * j * j, M * M), F(d[b], MASS) + F(3, 65536))
        ratio = min(F(1), F(2 * j, M), cap * F(M, max(j - 1, 1)) if j > 1 else F(1))
        c.append(ceildiv(cap.numerator * M, cap.denominator))
        r.append(max(r[-1], ceildiv(ratio.numerator * M, ratio.denominator)))
    return c, r


V = {}
names = []
ub = []
rows = []
b = []
rnames = []


def var(l, hi=1):
    if l not in V:
        V[l] = len(V)
        names.append(l)
        ub.append(hi)
    return V[l]


def row(l, rhs=0, lab=""):
    check(all(type(w) in (int, F) for _, w in l) and type(rhs) in (int, F))
    den = lcm(rhs.denominator, *(c.denominator for j, c in l))
    t = {}
    for j, w in l:
        t[j] = t.get(j, 0) + int(w * den)
    rows.append([(j, w) for j, w in t.items() if w])
    b.append(int(rhs * den))
    rnames.append(lab)


def ev(i):
    return var(("E", i))


def g(i):
    return var(("G", i))


def odd(i):
    return var(("O", i), 0 if N // 2 <= i < N else 1)


def tail(i):
    return var(("W", i))


def e4(i):
    return var(("E4", i))


def e2(i):
    return var(("E2", i))


def EM(i):
    return var(("EM", i))


def GM(i):
    return var(("GM", i))


def u(i):
    return var(("U", i))


def zz(i):
    return var(("Z", i))


def uo(i):
    return var(("UO", i))


def om(i):
    return var(("OM", i))


def w2(i):
    return var(("W2", i))


def w4(i):
    return var(("W4", i))


def m4(i):
    return var(("M4", i))


def m2(i):
    return var(("M2", i))


def build():
    """Build joint costs and tests. Lab names in rnames correspond to Step 9."""
    for j in range(2 * N, H):
        row([(tail(j), 2), (w2(j), -1), (w4(j), -1)])
        row([(tail(j), -2), (w2(j), 1), (w4(j), 1)])
    for i in range(3 * N // 8, N // 2):
        for j in range(2 * N, 3 * N - 2 * i - 1):
            row([(uo(i), 1), (w2(j), -1)])
            row([(uo(i), 1), (w4(j), -1)])
    for i in range(N, 9 * N // 8):
        row([(zz(i), 2), (w4(2 * i), -1), (w4(2 * i + 1), -1)])
        row([(g(i), 2), (w4(2 * i), 1), (w4(2 * i + 1), 1)], 2)
    for i in range(N):
        row([(e4(i), 1), (m4(i), -1)])
        row([(e2(i), 1), (m2(i), -1)])
        for s in (-3, -2, -1, 1, 2, 3):
            for j in range(N, 2 * N + 1):
                z = j + s
                t = i + 1
                if not N <= z <= 2 * N:
                    continue
                if j >= N + i and z >= N + t:
                    forms = [
                        (1, -1, 1),
                        (1, 0, 1),
                        (1, 1, 1),
                        (2, -1, 0),
                        (2, 0, 0),
                        (2, 1, 0),
                    ]
                elif j <= N + i and z <= N + t and max(j + i, z + t) <= 2 * N:
                    forms = [(1, 0, 1), (1, 1, 1), (2, 0, 0), (2, 1, 0), (2, 2, 0)]
                    if max(2 * j + i, 2 * z + t) > 3 * N:
                        forms.append((1, 2, 1))
                elif (
                    min(j - i, z - t) >= N // 2
                    and max(j - i, z - t) <= N
                    and 2 * min(j, z) >= H
                    and min(2 * j - i, 2 * z - t) >= 2 * N
                ):
                    forms = [(1, 0, 1), (1, 1, 1), (2, -1, 0)]
                else:
                    continue
                for u0 in (0, 2):
                    line(
                        i,
                        j,
                        s,
                        (m4 if u0 == 0 else m2)(i),
                        [(a, b, r if r else (2 + u0 * b) % 4 + 2) for a, b, r in forms],
                        "mod",
                    )
    for i in range(9 * N // 8, 3 * N // 2):
        row([(odd(i), -1), (om(i), -1)], -1)
        for s in (-4, -3, -2, -1, 1, 2, 3, 4):
            for j in range(0, N + 1):
                z = j + s
                t = i + 1
                if not 0 <= z <= N:
                    continue
                if max(j + i, z + t) > 3 * N // 2:
                    continue
                if j >= i - N and z >= t - N:
                    forms = [(1, 0, 1), (1, 1, 0), (1, 2, 1)]
                    if max(j + 2 * i, z + 2 * t) > 3 * N:
                        forms.append((2, 1, 1))
                elif j <= i - N and z <= t - N:
                    forms = [(-1, 1, 0), (1, 0, 1), (1, 1, 0), (-1, 2, 1), (1, 2, 1)]
                else:
                    continue
                line(i, j, s, om(i), forms, "ohl")

    for i in range(N // 2):
        row([(odd(i), -1), (om(i), -1)], -1)
        for s in (-4, -3, -2, -1, 1, 2, 3, 4):
            for j in range(N, 3 * N // 2 + 1):
                z = j + s
                t = i + 1
                if not N <= z <= 3 * N // 2:
                    continue
                if max(j + i, z + t) > 3 * N // 2:
                    continue
                if j <= N + i and z <= N + t:
                    forms = [(1, 0, 1), (1, 1, 0), (2, 0, 0), (2, 1, 1), (2, 2, 0)]
                    if max(2 * j + i, 2 * z + t) > 3 * N:
                        forms.append((1, 2, 1))
                elif j >= N + i and z >= N + t:
                    forms = [
                        (1, -1, 0),
                        (1, 0, 1),
                        (1, 1, 0),
                        (2, -1, 1),
                        (2, 0, 0),
                        (2, 1, 1),
                    ]
                else:
                    continue
                line(i, j, s, om(i), forms, "ol")

    for i in range(3 * N // 8, N // 2):
        row([(odd(i), -2), (e2(2 * i), 1), (e2(2 * i + 1), 1), (uo(i), -2)])
        for j in range(2 * N, 3 * N - 2 * i - 1):
            row([(uo(i), 1), (tail(j), -1)])

    for i in range(N, 9 * N // 8):
        row([(g(i), 2), (tail(2 * i), 1), (tail(2 * i + 1), 1)], 3)
        row([(zz(i), 1), (g(i), 1)], 1)
        row([(zz(i), 1), (tail(2 * i), -1), (tail(2 * i + 1), -1)], 0)
    for i in range(3 * N // 8, 3 * N // 4):
        if i < N // 2:
            row([(ev(i), 2), (u(i), -2), (e4(2 * i), 1), (e4(2 * i + 1), 1)], 2)
        else:
            row([(ev(i), 1), (u(i), -1), (g(2 * i), 1), (g(2 * i + 1), 1)], 2)
        for s in (-4, -3, -2, -1, 1, 2, 3, 4):
            for j in range(max(N, 3 * N - 3 * i), 3 * N - 2 * i + 1):
                z = j + s
                if max(N, 3 * N - 3 * i - 3) <= z <= 3 * N - 2 * i - 2:
                    line(i, j, s, u(i), [(1, 0, 1), (1, 1, 1)], "e3")

    row(
        [(odd(i), 1) for i in range(H)]
        + [(tail(i), 1) for i in range(2 * N, H)]
        + [(ev(i), -1) for i in range(N)]
        + [(g(i), -1) for i in range(N, 3 * N // 2)]
        + [(zz(i), -1) for i in range(N, 9 * N // 8)],
        0,
        "size",
    )

    for i in range(N):
        row([(ev(i), 1), (EM(i), -1)])
        row([(e2(i), 1), (EM(i), -1)])
        row([(e4(i), 1), (EM(i), -1)])
        row([(ev(i), 2), (e4(i), -1), (e2(i), -1)])
        row([(ev(i), -2), (e4(i), 1), (e2(i), 1)])
        if i < 3 * N // 8:
            row([(ev(i), 2), (e4(2 * i), 1), (e4(2 * i + 1), 1)], 2)
            row([(odd(i), -2), (e2(2 * i), 1), (e2(2 * i + 1), 1)])

    for i in range(N, 3 * N // 2):
        row([(g(i), 1), (GM(i), -1)])
    for i in range(N):
        for s in (-4, -3, -2, -1, 1, 2, 3, 4):
            for j in range(N, 2 * N + 1):
                z = j + s
                t = i + 1
                if not N <= z <= 2 * N:
                    continue
                if j >= N + i and z >= N + t and min(2 * j - i, 2 * z - t) >= 2 * N:
                    forms = [
                        (1, -1, 1),
                        (1, 0, 1),
                        (1, 1, 1),
                        (2, -1, 0),
                        (2, 0, 0),
                        (2, 1, 0),
                    ]
                elif j <= N + i and z <= N + t and max(j + i, z + t) <= 2 * N:
                    forms = [(1, 0, 1), (1, 1, 1), (2, 0, 0), (2, 1, 0), (2, 2, 0)]
                    if max(2 * j + i, 2 * z + t) > 3 * N:
                        forms.append((1, 2, 1))
                elif (
                    min(j - i, z - t) >= N // 2
                    and max(j - i, z - t) <= N
                    and 2 * min(j, z) >= H
                    and min(2 * j - i, 2 * z - t) >= 2 * N
                ):
                    forms = [(1, 0, 1), (1, 1, 1), (2, -1, 0)]
                else:
                    continue
                line(i, j, s, EM(i), forms, "e")
    for i in range(N, 3 * N // 2):
        for s in (-4, -3, -2, -1, 1, 2, 3, 4):
            for j in range(0, 2 * N + 1):
                z = j + s
                t = i + 1
                if not 0 <= z <= 2 * N:
                    continue
                if j <= i and z <= t:
                    forms = [
                        (1, 0, 1),
                        (-1, 1, 1),
                        (1, 1, 1),
                        (-1, 2, 1),
                        (1, 2, 1),
                        (-1, 3, 1),
                    ]
                    line(i, j, s, GM(i), forms, "g")
                if j >= i - N and z >= t - N and max(j + i, z + t) <= 2 * N:
                    forms = [(1, 0, 1), (1, 1, 1), (1, 2, 1), (2, 2, 0)]
                    if max(j + 2 * i, z + 2 * t) > 3 * N:
                        forms.append((2, 1, 0))
                    line(i, j, s, GM(i), forms, "gl")
                if j >= i and z >= t and min(2 * j - i, 2 * z - t) >= 2 * N:
                    line(
                        i,
                        j,
                        s,
                        GM(i),
                        [(1, 0, 1), (1, -1, 1), (1, 1, 1), (2, -1, 0)],
                        "gp",
                    )


def line(i, j, s, k, forms, lab):
    """Each triple (a,b,r) means a*h+b*t. Colour 1 is odd, 0 even.
    For 2*h+b*t with h odd, colours 2 and 4 encode classes 0 and 2 mod 4.
    Omit tests whose images are constant, outside the recorded region or cross
    an unpriced even band. Clipped images past H contribute nothing.
    """
    l = [(k, 1)]
    rhs = 0
    for a, b, r in forms:
        x, y = sorted((a * j + b * i, a * (j + s) + b * (i + 1)))
        if x >= H:
            continue
        if (
            x == y
            or x < 0
            or r > 1
            and x < 2 * N
            or not r
            and (x < N or (x < 2 * N and y > 3 * N // 2))
        ):
            return
        for h in range(x, min(H, y)):
            if r > 1:
                l.append(((w2 if r == 4 else w4)(h), -F(1, y - x)))
            elif r or h >= 2 * N:
                l.append(((odd if r else tail)(h), -F(abs(a), y - x)))
            else:
                rhs += F(abs(a), y - x)
                l.append((g(h), F(abs(a), y - x)))
    row(l, rhs, (lab, i, j, s))


def pivot(i):
    """One simultaneous bin supremum with shared partial intervals, Step 10."""
    tar = var(("P", i))
    th = var(("TH", i))

    def one(j, forms):
        l = [(tar, 1)]
        for a, b, r in forms:
            h = a * j + b * i
            x, y = sorted((h, h + a))
            if x + min(0, b) >= H:
                continue
            if x + min(0, b) < (0 if r else 2 * N):
                return
            for w in range(x + min(0, b), min(H, y + max(0, b))):
                v = (odd if r else tail)(w)
                if abs(b) == 1 and w in (x + min(0, b), y + max(0, b) - 1):
                    sign = b if w == x + min(0, b) else -b
                    key = ("A", i, v, b)
                    if key not in V:
                        z = var(key)
                        row([(z, 1), (v, -1)])
                        row([(z, 1), (th, -1)])
                        row([(v, 1), (th, 1), (z, -1)], 1)
                    if sign == 1:
                        l.extend([(v, -1), (var(key), 1)])
                    else:
                        l.append((var(key), -1))
                else:
                    l.append((v, -1))
        row(l, 0, ("pivot", i, j))

    if i < N:
        for j in range(N, 2 * N):
            if j >= N + i + 1:
                one(
                    j,
                    [
                        (1, -1, 1),
                        (1, 0, 1),
                        (1, 1, 1),
                        (2, -1, 0),
                        (2, 0, 0),
                        (2, 1, 0),
                    ],
                )
            if j <= N + i - 1 and j + i + 2 <= 2 * N:
                forms = [(1, 0, 1), (1, 1, 1), (2, 0, 0), (2, 1, 0), (2, 2, 0)]
                if 2 * j + i + 3 > 3 * N:
                    forms.append((1, 2, 1))
                one(j, forms)
            if j >= N // 2 + i + 1 and j <= N + i - 1 and 2 * j >= H:
                one(j, [(1, 0, 1), (1, 1, 1), (2, -1, 0)])
    else:
        for j in range(2 * N):
            if j < i:
                one(
                    j,
                    [
                        (1, 0, 1),
                        (-1, 1, 1),
                        (1, 1, 1),
                        (-1, 2, 1),
                        (1, 2, 1),
                        (-1, 3, 1),
                    ],
                )
            if j >= i - N + 1 and j + i + 2 <= 2 * N:
                forms = [(1, 0, 1), (1, 1, 1), (1, 2, 1), (2, 2, 0)]
                if j + 2 * i + 3 > 3 * N:
                    forms.append((2, 1, 0))
                one(j, forms)
            if j >= i + 1:
                one(j, [(1, 0, 1), (1, -1, 1), (1, 1, 1), (2, -1, 0)])
    return tar


def init():
    check(not V)
    build()
    for i in range(3 * N // 2):
        tar = pivot(i)
        row([((EM(i) if i < N else GM(i)), 1), (tar, -1)])


def objective(i):
    if i == -1:
        return [(odd(j), 1) for j in range(H)]
    return [(V[("P", i)], 1)]


def certify(i, weights):
    deficits = [0] * len(ub)
    for j, a in objective(i):
        deficits[j] = SCALE * a
    last = -1
    cost = 0
    for j, v in weights:
        check(type(j) is type(v) is int and last < j < len(rows) and v > 0)
        last = j
        cost += b[j] * v
        for k, a in rows[j]:
            deficits[k] -= a * v
    return cost + sum(hi * max(0, v) for v, hi in zip(deficits, ub))


def restrict(i, k, cr):
    c, r = cr
    mark = EM(i) if i < N else GM(i)
    row([(mark, M)], k)
    for v in [e2(i), e4(i)] if i < N else [g(i)]:
        row([(v, M)], c[k])
        row([(v, M), (mark, -r[k])])
