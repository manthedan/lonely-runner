"""Exact checks for the extension to 13 and 19. Run with python3 -IB check.py."""

import itertools
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise RuntimeError("The checks require assertions")


def up(a, b):
    return -((-a) // b)


# Two-layer estimate. The coordinates and thresholds are in multiples of 1/N.
N = 1200 * 2**15
THRESHOLDS = (N//8, N//6, N//5, N//4, N//3, 3*N//8, 2*N//5, N//2)


def exclude(box):
    a, A, e, E, z, Z = box
    R = 27*N//100 - (23*a+7*e)//40
    if R <= 0 or R <= -2*A or 2*(R+A) <= z:
        return True
    r = 2*(N-A+e)//3
    if r*(2*N-r-2*A) >= 2*N*R:
        r = N-A + isqrt((N-A)**2-2*N*R)

    def lower(q, hi):
        w = max(0, q//2-A)
        d = A-e-3*q//2
        for t in THRESHOLDS:
            if r+q < 2*t:
                continue
            L = max(up(4*t, 3), up(4*t, 3)+up(d, 2), up(4*t+5*d, 6), d,
                    R, up(R+hi+t+E, 2))
            w = max(w, t*min(N-A+q//2-L, r-E)//N)
        return w

    return lower(z, Z) + lower(-Z, -z) >= R


def layers():
    stack = [(-N, N, 0, 2*N, 0, 2*N)]
    count = 0
    while stack:
        box = stack.pop()
        count += 1
        if exclude(box):
            continue
        i = max((0, 2, 4), key=lambda i: box[i+1]-box[i])
        a, b = box[i:i+2]
        assert b > a+1
        c = (a+b)//2
        stack.append(box[:i] + (a, c) + box[i+2:])
        stack.append(box[:i] + (c, b) + box[i+2:])
    print("Two layers passed,", count, "boxes")


# A_j, B_j (both starting at j=1) and R_i (starting at i=0).
# Divide by 10**6 and append zeros.
TABLES = [
    (
        [0, 0, 0, 0, 0, 0, 0, 267012, 495626, 134052, 311192],
        [126173, 255637, 201078, 191503, 181928, 224875, 63571],
        [1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001,
         1000001, 1000001, 1000001, 955499, 889669, 823840, 708939, 594037, 479135,
         364234, 249332, 134430, 55436],
    ),
    (
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 292446, 627437, 246764],
        [166130, 290693, 235548, 224331, 213115, 113890],
        [1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001,
         1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 955009, 868333,
         781656, 647058, 512459, 377861, 243262, 140334, 66659],
    ),
    (
        [0, 0, 0, 144061, 356483, 158722, 142097, 133738, 250758],
        [99821, 228094, 175531, 167172, 158814, 150455, 206118],
        [1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 965426,
         913346, 861265, 763166, 662863, 562560, 462257, 361954, 261651, 161348,
         91907, 39827],
    ),
    (
        [0, 0, 0, 0, 0, 0, 224238, 556237, 154355, 288129],
        [137358, 273888, 216097, 205807, 195516, 185226, 3753],
        [1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001,
         1000001, 1000001, 960429, 888765, 817100, 693616, 570133, 446649, 323165,
         199681, 111479, 52461],
    ),
    (
        [0, 0, 0, 168341, 248396, 209817, 136789, 128743, 301740],
        [0, 140827, 248332, 160928, 152882, 144836, 136789, 215127],
        [1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001,
         1000001, 959599, 908389, 857180, 777951, 681395, 584838, 488281, 391725,
         295168, 198611, 102054, 41534],
    ),
    (
        [0, 0, 0, 404001, 252452, 176682, 166867, 235576],
        [126300, 263513, 206129, 196314, 186498, 176682, 86184],
        [1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 934105,
         868210, 771250, 653462, 535674, 417886, 300099, 182311, 96647, 44872],
    ),
    (
        [0, 0, 0, 0, 148860, 96570, 400838, 135094, 126651, 236415],
        [78160, 124325, 251718, 168868, 160425, 151981, 199725, 29330],
        [1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001,
         968662, 927883, 887103, 846324, 787522, 728720, 627400, 526079, 424759,
         323438, 222118, 120797, 48426],
    ),
    (
        [0, 0, 0, 0, 0, 196525, 507576, 156863, 377674],
        [225491, 215687, 205883, 196079, 186275, 176471],
        [1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001,
         1000001, 962567, 844920, 727273, 609626, 491979, 374332, 256685, 175325,
         109091, 51137],
    ),
    (
        [0, 0, 0, 0, 183737, 493187, 172224, 162093, 244451],
        [169102, 253442, 212748, 202617, 192486, 182355],
        [1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001, 1000001,
         961319, 873092, 784865, 663295, 541726, 420156, 298586, 177017, 109582,
         51138],
    ),
]


# Store price coefficients in multiples of 1/F.
F = 10**10


def prices():
    tables = []

    def fx(t):
        y = Q(100, 71)*(t+Q(1, 2))**2/t
        return min(y, Q(5, 2)+Q(7, 3)*t) if 2*t <= 15 else y

    def fy(t):
        return Q(50, 27)*(t+Q(3, 8))**2/t

    def score(A, i):
        return sum(v*Q(24*(i-j), i*(24-j))
                   for j, v in enumerate(A, 1) if j < i)

    def coeff(A, f):
        return sum(v*f(Q(24-j, j)) for j, v in enumerate(A, 1))

    def tick(x):
        return up(x.numerator*F, x.denominator * 10**6)

    for a, b, r in TABLES:
        assert min(a+b+r) >= 0 and max(map(len, (a, b, r))) <= 23
        r = r + [0]*(25-len(r))
        assert all(u >= v for u, v in itertools.pairwise(r))
        ax = [score(a, i) for i in range(25)]
        by = [score(b, i) for i in range(25)]
        for i in range(25):
            for j in range(25-i):
                for k in range(25-i-j):
                    assert ax[i] + by[j] + by[k] + r[i+j+k] >= 10**6
        WX = tick(coeff(a, fx))
        WY = tick(2*coeff(b, fy))
        WR = [(i, tick(Q(1200*24**2*(r[i]-r[i+1]), 71*(24-i)*(23-i))))
              for i in range(23) if r[i] != r[i+1]]
        tables.append((WX, WY, WR))
    print("Score tables passed,", len(tables), "rows")
    return tables


def sieve():
    ps = [p for p in range(29, 100001)
          if all(p % d for d in range(2, isqrt(p)+1))]
    # Fiftieth moment. Include both 13 and 19. Round up at every factor.
    scale = 10**14
    t = scale
    for p in [13, 19] + ps:
        c = p*(p-1)**50
        t += up((p**50-(p-1)**50)*t, c)
    assert 1000*t < 999*24*scale
    assert 8*24*Q(20, 9)*Q(50, 49)*Q(4, 5)**49 < Q(1, 100)
    print("Local product passed")
    return ps


# Parameters are (tail cutoff, denominator for lower lambda, upper M in
# millionths, maximum rounds). Cutoff 100001 means lambda=0.
CASES = [
    (29, 23, 8450, 140),
    (29, 29, 8450, 140),
    (41, 41, 7250, 100),
    (47, 59, 6660, 100),
    (59, 101, 5850, 100),
    (101, 0, 5100, 500),
    (100001, 0, 4140, 550),
]
J = 8
U = 10**16
SMALL = (13, 19)


def iteration(ps, tables, case):
    cut, den, M, rounds = case
    tail = [p for p in ps if p >= cut or p % 3 == 1]
    assert 10**9 + sum(up(10**14, p*p) for p in tail) <= M*10**8
    zero = cut == 100001
    low = U//den if den else 0
    high = 0 if zero else up(U, 5 if den == 23 else cut)

    # States (set of small primes, number of other primes, distinguished
    # prime, exclusion). Distinguished prime 0 means a tail prime, while
    # exclusion 0 means there is no exclusion.
    old = {}
    for K in map(frozenset, ((), (13,), (19,), SMALL)):
        for j in range(J+1):
            for p in list(K) + ([0] if j else []):
                for q in [0] + list(K-{p}):
                    old[K, j, p, q] = U

    def charge(K, j, p, q=0):
        # Exclude the small prime q in counting collisions. When passing
        # to the next state impose the new exclusion p if it is small.
        cost = 0
        for r in SMALL:
            if r != p and r != q:
                cost += up(old[K | {r}, j, r, p], r if r in K else r*r)
        w = old.get((K, j+1, 0, p), U)
        cost += up(M*w, 10**6)
        if j > (p == 0):
            v = old[K, j, 0, p]
            for r in tail[:j-(p == 0)]:
                if r*v >= 2*w:
                    cost += up(r*v-w, r*r)
                else:
                    cost += up(v*v, 4*w)
        l = p or tail[0]
        return up(l*cost, l-1)

    def singleton(p, q=0):
        return charge(frozenset([p]), 0, p, q) if p else charge(frozenset(), 1, 0, q)

    def prepare(p):
        l = p or tail[0]
        c = up((65 if zero else 50)*singleton(p), l-1)
        a, b = l-6, 5*low
        D = up(isqrt(b*b+4*a*c*U)+1-b, 2*a)
        assert D*(a*D+b) >= c*U
        mass = up(U+high+(l-1)*D, 3)
        ends = [max(0, (120-i)*D-5*(24-i)*low) for i in range(24)]
        L = [max(u, v) for u, v in itertools.pairwise(ends)]
        loss = [up(D*sum(L[i]*w for i, w in WR), 60*(2*U-high)) for _, _, WR in tables]
        return mass, loss

    target = 10**8 if zero else 10**7
    for it in range(1, rounds+1):
        pars = {p: prepare(p) for p in (0, *SMALL)}
        h = {(p, q): singleton(p, q) for p in (0, *SMALL)
             for q in (0, *SMALL) if p != q or q == 0}
        new = {}
        for state, u in old.items():
            K, j, p, q = state
            x, y = charge(K, j, p), h[p, q]
            mass, loss = pars[p]
            value = min(X*x + Y*y + z for (X, Y, _), z in zip(tables, loss))
            new[state] = min(u, mass, up(value, F))
        old = new
        tau = up(M*old[frozenset(), 1, 0, 0], 10**6)
        tau += sum(up(old[frozenset([r]), 0, r, 0], r*r) for r in SMALL)
        if tau*target < U:
            print("Cutoff", cut, den, "passed after", it, "rounds,", tau, "/", U)
            return
    raise AssertionError((case, tau))


if __name__ == "__main__":
    layers()
    tables = prices()
    ps = sieve()
    for case in CASES:
        iteration(ps, tables, case)
