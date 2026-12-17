"""Rational tail certificates and the small progression test for marker.md."""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import isqrt

P = [p for p in range(13, 10001, 6) if all(p % d for d in range(2, isqrt(p)+1))]
STEP = 10**5
SCALE = 10**15


def ceil(a, b):
    return -(-a // b)


def high_tail():
    m = SCALE
    for p in P:
        a, b = p**100, (p-1)**100
        m = ceil(m * (a + (p-1)*b), p*b)
    assert Q(m, SCALE) * Q(9900, 9800) < 13000
    assert 13000 * (Q(11, 5)*Q(7, 6)/4)**100 * 12 < Q(1, 10**12)


def exp_upper(a, b):
    b *= 65536
    x = ceil(SCALE * b, b-a)
    for _ in range(16):
        x = ceil(x*x, SCALE)
    return x


def tails():
    # First 13 primes above 19 by enumeration.
    pp = P[2:]
    den = 1
    parts = [(0, 1)]
    for p in pp[:13]:
        parts = [(t, w*(p-1)) for t, w in parts] + [
            (t + ceil(STEP, p), w) for t, w in parts
        ]
        den *= p
    assert sum(w for t, w in parts) == den
    best = [SCALE]*(STEP+1)
    for lam in (50, 100, 200, 300, 400, 500, 700, 900, 1200, 1600):
        curr = exp_upper(lam, 10000-lam)
        for p in pp[13:]:
            curr = ceil(
                curr * ((p-1)*SCALE + exp_upper(lam, p)),
                p*SCALE
            )
        for i in range(STEP+1):
            best[i] = min(best[i], curr)
            curr = ceil(curr*STEP, STEP+lam)

    @cache
    def small(i):
        return Q(sum(w*best[max(0, i-t)] for t, w in parts), SCALE * den)

    def tail(s):
        return small(max(0, min(STEP, int(s*STEP)-1)))

    @cache
    def full(s, omit=0):
        a = Q(int(omit != 13), 13)
        b = Q(int(omit != 19), 19)
        return (
            (1-a)*(1-b)*tail(s) + (1-a)*b*tail(s-b)
            + a*(1-b)*tail(s-a) + a*b*tail(s-a-b)
        )

    return full


def check(k, repeated, full):
    # k = 10 stands for all k >= 10
    omit = 3*k+1 if k in (4, 6) and not repeated else 0
    m = Q("1.12") if k == 4 else Q("1.43")
    star = [1]+[min(1, 7*m/(6*i)) for i in range(1, 7)]
    center = [1]+[min(1, 7*m/i) for i in range(1, 7)]

    def update(D):
        return [sum(D[q+1:], Q(1, 10**12)) for q in range(7)]

    for _ in range(10):
        S, C = update(star), update(center)
        T = [(6*s+c)/7 for s, c in zip(S, C)]
        b = (Q(4, 3)-C[1])/6
        for g in (Q(1, 10), Q(1, 20)):
            if b > full(g, omit) + 3*S[1]:
                b = max(b, (Q(5, 6)-C[2]-3*S[1]-3*g/2)/5)
        for j in range(2, 7):
            if j > 3:
                v = 2*(m-Q(1, 3))/min(k, j-3)
                star[j] = min(star[j], full(1-v, omit))
                center[j] = min(center[j], full(1-7*v/6, omit))
            for q in range(1, 7):
                if repeated:
                    if q > k+2-j:
                        continue
                    cap = Q(2-j, 2)
                else:
                    if q > k+3-j:
                        continue
                    cap = Q(3-j, 2)
                    if q <= k+1-j:
                        cap = (Q(7, 3)-j)/2
                    if j == 2 and q <= k-2:
                        cap = Q(1, 3*k-2)
                u = (q-Q(1, 3)+T[q])/(q-cap)
                v = (q-b+S[q])/(q-cap)
                star[j] = min(star[j], full(1-u, omit))
                center[j] = min(center[j], full(1-min(v, 7*u/6), omit))
            star[j] = min(star[j], star[j-1])
            center[j] = min(center[j], center[j-1])
    assert max(update(star)[1], update(center)[1]) < Q(1, 10**5)


def progressions():
    points = range(1, 13)
    aps = {frozenset((i+j*d) % 13 for j in range(5)) for i in range(13) for d in points}
    for a in combinations(points, 4):
        U = frozenset((0,) + a)
        if U in aps:
            continue
        for b in combinations([i for i in points if i not in a and 13-i not in a], 4):
            V = frozenset((0,) + b)
            assert any(len({(u+s*v) % 13 for u in U for v in V}) > 10 for s in (1, -1))


def common(F):
    for a, b in [
        (".025", ".311"), (".089", ".157"), (".1", ".152"),
        (".16", ".033"), (".17", ".027"), (".20", ".014"),
        (".23", ".0027"), (".27", ".001"),
    ]:
        assert (6*F(Q(a)) + F(Q(a)-Q(1, 7)))/7 < Q(b)
    assert (6*F(Q(".145"))+F(Q(".087")))/7 < Q(".0032")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    high_tail()
    F = tails()
    for k in (4, 6, 10):
        for repeated in (False, True):
            check(k, repeated, F)
    assert F(Q(".075")) < Q(".09")
    common(F)
    progressions()
    print("All six tail checks and progression tests passed.")
