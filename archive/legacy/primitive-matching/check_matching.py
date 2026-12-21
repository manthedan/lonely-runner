"""Strict arithmetic comparisons in README.md, with rational bounds only."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

D = 10**10
moment_primes = [q for q in range(5, 98) if all(q%i for i in range(2,isqrt(q)+1))]
rows = [
    # p, next p, inherited exponent, c, r0, strict margins in final table
    (3, 5, 7, ".898", ".62", ".063", ".00060", ".00049"),
    (5, 7, 12, ".935", ".29", ".003", ".00021", ".00117"),
    (7, 11, 25, ".966", ".4", ".085", ".00087", ".00129"),
    (11, 13, 32, ".9725", ".03", ".007", ".00037", ".00185"),
    (13, 17, 46, ".98", ".1", ".055", ".00075", ".00156"),
    (17, 19, 54, ".983", ".002", ".017", ".00027", ".00073"),
    (19, 23, 70, ".986", ".03", ".055", ".00096", ".00019"),
]


def down(x):
    return F(x * D // 1, D)


def up(x):
    return -down(-x)


def root(x, ell):
    lo, hi = 0, (x+1)*D
    y = x*D**ell
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**ell <= y:
            lo = mid
        else:
            hi = mid
    return F(lo, D)


@lru_cache(None)
def logs(x):
    x = F(x)
    if x < 1:
        a, b = logs(1/x)
        return -b, -a
    if x > 2:
        a, b = logs(2)
        c, d = logs(x/2)
        return a+c, b+d
    v = (x-1)/(x+1)
    s = 2*sum(v**(2*j+1)/(2*j+1) for j in range(16))
    return down(s), up(s + 2*v**33/(33*(1-v*v)))


def compare(p, q, ell, c, r0, m1, m2, m3):
    c, r0, m1, m2, m3 = map(F, (c, r0, m1, m2, m3))
    assert q**ell < q*(q-1)**ell
    a = F(1, ell)
    bmin = logs(F(p,p-1))[0]/logs(p)[1]
    bmax = logs(F(p,p-1))[1]/logs(p)[0]
    dmin = bmin-a
    assert dmin > 0
    chi = F(".3")**ell
    T = (p-1)*chi
    C = sum(root(i,ell) for i in range(1,p))
    left = (F(".3")+(1-chi)*C-m1)/p
    assert logs(left)[0] > -dmin*logs(p-T)[0]
    assert (1-chi)*C/(root(p,ell)+F(1,D))/(p-1) > c+T+m2
    assert logs(c-m3)[0] > dmin*logs(r0)[1]
    cap = (p-1)*(1-c)
    assert cap <= F(".28")
    if p == 3:
        assert bmax-a < F(".25")
        assert (1-4*dmin)*r0 + 4*(dmin+c-1) > F(".555")
        assert F(".555")-T > F(".55")
        assert r0-T > F(".6")
        assert 10**5*(F(".45")+F(".7")**7)**32 < F(".0002")
    if p == 5:
        z = F(".63")
        assert dmin*logs(z)[1] < logs(F(".975"))[0]
        assert 8*(bmax-a)/z < 1
        assert dmin*logs(z)[1] < logs(c+(z-F(".311"))/8)[0]
        assert F(".311")-T > F(".31") and z-T > F(".62")
        assert 400*(F(".69")+F(".69")**12)**32 < F(".005")
        assert 400*F(".535")**32 < F(".0001")
    if p >= 5:
        M, S, u, bounds = {
            5: (400, ".57", ".16", [".178", ".086", ".0015", ".0001"]),
            7: (20, ".65", ".21", [".2101", ".0048", ".000001"]),
        }.get(p, (7, ".75", ".28", [".280001", ".0084", ".00000003"]))
        u, S = F(u), F(S)
        if p != 5:
            assert cap <= u
        val = u+(1-S/2)**ell
        for t in map(F, bounds):
            assert val < t, (p, val, t)
            val = M*(1-S+u+t)**32
        for k in range(1,p):
            if 1+T-k*(1-S) < r0:
                break
            assert p**k*(F("1.002")-k*(1-S))**(p-1-k) < 1
    U = {3:F(".0002"),5:F(".0001"),7:F(".000001")}.get(p,F(".00000003"))
    assert (2*U+T)/r0 < min(dmin/10, F(".01")/(p-1))
    assert (p-1)*T < F(".001")
    assert p**3*(p-1)*F(".05")**(ell-1) < 1
    print("checked p",p)


def main():
    for row in rows:
        compare(*row)
    for p,m in [(3,76000), (5,300), (7,15), (11,F("5.1"))]:
        moment = prod(1 + (F(q,q-1)**32-1)/q
                      for q in moment_primes if q > p)
        assert moment < m
    assert logs(F("1.4"))[0] > F(".32")
    assert logs(F("1.23"))[0] > F(20,99)
    assert 102*10**5*F(".16")**31 < 1
    assert 19**3 * 10**5 * F("1.03")**32 * F(".15")**31 < 1
    print("checked small-prime concentration")


if __name__ == "__main__":
    main()
