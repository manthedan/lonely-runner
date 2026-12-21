"""Rational bounds for all-primes. Tail routines adapted from ../axis/tail.py."""

from fractions import Fraction as Q
from functools import cache
from math import isqrt
from pathlib import Path

P = [
    p for p in range(13, 10001, 2)
    if p not in (17, 23) and all(p % d for d in range(2, isqrt(p)+1))
]
STEP = 10**5
SCALE = 10**15

def ceil(a, b):
    return -(-a // b)

def high_tail():
    m = SCALE
    for p in P:
        a, b = p**100, (p-1)**100
        m = ceil(m * (a + (p-1)*b), p*b)
    assert Q(m, SCALE) * Q(9900, 9800) < 60000
    assert 60000 * (Q(11, 5)*Q(7, 6)/4)**100 * 12 < Q(1, 10**12)

def exp_upper(a, b):
    b *= 65536
    x = ceil(SCALE * b, b-a)
    for _ in range(16):
        x = ceil(x*x, SCALE)
    return x

def tails(P=P):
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
    assert (6*update(star)[1] + update(center)[1])/7 < Q(1, 10**5)

def allowed(lo):
    return [p for p in P if p % 3 == 1 or p >= lo]

def pair_bound(primes):
    return 2*(Q(1, 10000)+Q(1, 49)+sum(Q(1, p*p) for p in primes))

def gamma(F, t, omit=0):
    return (6*F(Q(t), omit)+F(Q(t)-Q(1, 7), omit))/7

def masks(F, a, b, omit=0):
    return (6*F(Q(a), omit)+F(Q(b), omit))/7

def universal(F):
    assert pair_bound(P) < Q(".0753")
    table = {
        0: [
            (".04", ".305"), (".109", ".156"), (".16", ".055"),
            (".17", ".041"), (".19", ".023"), (".23", ".0068"),
            (".26", ".0014"), (".28", ".0006"),
            (".27", ".001"), (".295", ".00016"),
        ],
        13: [
            (".23", ".001"), (".27", ".000019"), (".295", ".000001"),
        ],
        19: [
            (".27", ".000272"), (".295", ".000024"),
        ],
    }
    for omit, rows in table.items():
        for t, bound in rows:
            assert gamma(F, t, omit) < Q(bound)
    for k in (4, 6, 10):
        for repeated in (False, True):
            check(k, repeated, F)

def prices():
    root = Path(__file__).resolve().parent.parent / "axis"
    for file in ("small/check13.dat", "hidden/synthetic.dat"):
        with (root / file).open() as data:
            for line in data:
                _mode, _high, _mask, _left, _right, *w = map(int, line.split())
                assert len(w) == 13
                assert w[2] > 0
                assert w[12] <= w[2]
                assert w[1] <= 8*w[2]

def grid():
    # Positive grid points strictly between 2.95/13 and 1/4.
    b = Q(".30")/13+Q(".75")/49
    for a in range(1, 49):
        if any(a % d == 0 for d in (2, 3, 5, 11, 13, 17, 23)):
            continue
        count = sum(59*a < 260*i and 4*i < a for i in range(a))
        assert Q(count, a) <= b
    return 2*b/91

def ranges():
    # A lower endpoint lo specifies the primes to be included.
    # An upper endpoint hi gives 1/hi <= 1/ell, with 0 denoting infinity.
    for lo, hi in ((29, 47), (47, 101), (101, 149), (149, 401), (401, 809), (809, 0)):
        F = tails(allowed(lo))
        if lo == 29:
            universal(F)
        x = Q(1, hi) if hi else Q(0)
        r = masks(F, ".145", ".087")
        assert r < Q(".0032")+7*x/6
        if lo in (29, 101, 401):
            assert r < Q({29: ".00830", 101: ".00428", 401: ".00315"}[lo])
        if lo == 101:
            assert pair_bound(allowed(lo)) < Q(".0688")

        # The low-thirteen shift and the high-thirteen marker costs.
        L = 13*x/3
        a = masks(F, ".080", ".065", 13)
        assert a < Q(".0131") if lo == 29 else a < Q(".0084")
        assert a < Q(".009")+L/8
        assert gamma(F, ".16", 13) < Q(".024")+L

        # Harmonic and endpoint losses at nineteen.
        assert masks(F, ".096", ".04", 19) < Q(".019")+Q(".46")*(19*x/3)

        # Exceptional mass for vacancy, allowing the uniform row excess.
        v = Q(".0014")+5*x/21 if hi else Q(".00136")
        assert (3*r+Q(".00002"))/7 < v
        assert (5*gamma(F, ".208", 13)+Q(".00001"))/13 + 6*F(Q(".09"), 13)/91 + grid() < v

def vacancy():
    e = Q(".0014")
    assert 2*e/(Q(".04")-e) < Q(".073")
    # For M at least the given cutoff, the linear lower bound
    # (3M+1+[g=1])*rho + J - 2(M+1) + 1/3 exceeds .073*(M+5/6).
    for cutoff, rho, extra, J in (
        (9, ".731", 0, "0"), (1, ".782", 1, "0"),
        (0, ".90", 1, "0"), (2, ".731", 0, "1.44"),
        (2, ".782", 0, ".44"), (2, ".84", 0, "0"),
    ):
        m = cutoff
        assert 3*Q(rho)-2 > Q(".073")
        assert (3*m+1+extra)*Q(rho)+Q(J)-2*(m+1)+Q(1, 3) > Q(".073")*(m+Q(5, 6))

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    high_tail()
    prices()
    ranges()
    vacancy()
    print("Prime tails, marker iterations, price comparisons and vacancy margins passed.")
