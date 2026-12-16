"""Verify the two divisor estimates in the type III argument with integers."""

from fractions import Fraction as Q
from functools import cache
from math import comb, isqrt, lcm, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

K = 20_000
SCALE = 10**22
LARGE = [p for p in range(7, K+1) if all(p % d for d in range(2, isqrt(p)+1))]


def up(a, b):
    return (a+b-1)//b


@cache
def local(p, a, b, positive):
    """Enclose E[A_p^a B_p^b (1 if unrestricted else 1_{V_p>0})]."""
    sign = 1 if p % 3 == 1 else -1
    if sign == 1 and b:
        return local(p, a+b, 0, positive)
    z, terms = 0, 0
    v = w = q = t = 1
    while q < SCALE:
        # q = p^r, v/q = sum_{i<=r} p^(-i), w/q includes the character.
        if q > 1 or not positive:
            z += SCALE*(p-1)*v**a*w**b//(p*q**(a+b+1))
        t *= sign
        v, w, q = p*v+1, p*w+t, q*p
        terms += 1
    # One rounding unit per term. Tail probability 1/q, integrand <= 2^6.
    return z, z+terms+64


@cache
def main_part(a, b):
    lower = upper = SCALE
    for p in LARGE:
        x, y = local(p, a, b, False)
        lower = lower*x//SCALE
        upper = up(upper*y, SCALE)
    return lower, upper


def moment():
    total = Q()
    for a in range(7):
        for b in range(7-a):
            for c in range(7-a-b):
                d = 6-a-b-c
                sign = (-1)**(b+c+d)
                prefactor = Q(sign*comb(6, a)*comb(6-a, b)*comb(6-a-b, c),
                              2**(a+b+c)*5**d)
                j = int(sign > 0)
                total += (prefactor*local(2, a, b, c > 0)[j]
                          * local(5, a, b, d > 0)[j]*main_part(a, b)[j]/SCALE**3)
    base = Q(main_part(6, 0)[1]*local(2, 6, 0, False)[1]*local(5, 6, 0, False)[1],
             SCALE**3)
    assert 0 < total < Q(189, 1000)**6
    assert base < 28
    assert 28*720*8 < Q(K-6, 1000)**6
    print("Sixth moments checked at cutoff", K)


def repetitions():
    # Possible D have only prime factors 1 mod 3, all at least 13.
    n = 2*K
    possible = [True]*(n+1)
    possible[0] = possible[1] = False
    for d in range(2, n+1):
        if d < 13 or d % 3 != 1:
            for a in range(d, n+1, d):
                possible[a] = False
    pref = [0]*(n+1)
    for d in range(1, n+1):
        pref[d] = pref[d-1]+possible[d]

    density = prod(1-Q(1, p) for p in (2, 5, 7, 11, 17, 23))/3
    assert density + Q(64, 10_000) < Q(1, 10)
    excess = sum(max(10*(pref[2*j]-pref[j])-j, 0) for j in range(2, 10_000, 3))
    assert excess == 156 and excess < K//100
    assert all(lcm(a, b) >= 40 for a in range(2, 40, 3) for b in range(a+3, 2*a, 3))

    # At s< K count interval multiplicities in the relaxation.
    # Each positive j|s with j = 2 mod 3 gives (j, 2j).
    previous = [0]*K
    repeat = [0]*K
    for j in range(2, K, 3):
        for s in range(2*j, K, 3*j):
            repeat[s] += pref[max(j, min(previous[s], 2*j))]-pref[j]
            previous[s] = 2*j
    assert all(1000*repeat[s] <= 26*s for s in range(1, K))
    print("Repeated intervals checked through", K-1, "total excess", excess)


def margins():
    moment_factor = 24*Q(50, 49)
    assert moment_factor*8*Q(4, 5)**49 < Q(4, 1000)
    assert moment_factor*15*Q(4, 5)**49 < Q(7, 1000)
    assert moment_factor*11*Q(4, 5)**49 < Q(5, 1000)
    assert 24*Q(9, 10)**50 < Q(124, 1000)
    p = Q(83, 100)
    loss = moment_factor*8*p**49 + 8/p*Q(19, 52)**6
    assert loss < Q(45, 1000)
    assert loss/(3*(1-loss)) < Q(16, 1000)
    assert p*(Q(1, 2)-Q(1, 240))-Q(1, 3)-Q(53, 1000) > Q(1, 40)
    assert Q(4, 5)*(Q(1, 2)-Q(1, 39))-Q(1, 3)-Q(1, 39)-Q(1, 62) > Q(1, 250)
    print("Boundary margins checked")


if __name__ == "__main__":
    moment()
    repetitions()
    margins()
