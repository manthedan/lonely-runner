"""Verify the moments, repeated block sizes and margins for the case with seven."""

from fractions import Fraction as Q
from functools import cache
from math import comb, gcd, isqrt, lcm, prod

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
    for p in LARGE[1:]:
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
    assert 0 < total < Q(165, 1000)**6
    assert base < 28
    assert 28*720*8 < Q(K-6, 1000)**6
    print("Sixth moment excluding seven checked at cutoff", K)


# Separate the possible contributions of primes 7, 13, 19. All products
# use primes one modulo three up to K. Beyond K include all integers.
SMALL = (7, 13, 19)
ORDERS = (5, 7, 10, 15, 20, 24, 30, 40, 55, 70, 85, 100, 125, 150,
          175, 200, 225, 250, 275)
BANDS = ((750, 267), (770, 355), (790, 440), (820, 580), (860, 750))


@cache
def product_up(r, low):
    # exp(2r/K) <= 1/(1-2r/K). For p>K, (p/(p-1))^r <= 1+2r/(p-1).
    a = SCALE
    for p in LARGE:
        if p >= low and p % 3 == 1:
            b = (p-1)**r
            a += up(a*(p**r-b), p*b)
    return Q(a*K, SCALE*(K-2*r))


def cost(u):
    """Coefficient for sP<=T and P<=u, conditional on each small-prime set."""
    ans = Q()
    for d in (1, 7, 13, 19, 91, 133, 247, 1729):
        t = prod((Q(p-1, p) for p in SMALL if d % p == 0), start=Q(1))
        # Partial summation contributes r/(r-1).
        ans += min(Q(r, r-1)*product_up(r, 31)*(u/t)**(r-1)/(d*t) for r in ORDERS)
    return ans


def tails():
    # The last band uses only sP<=8E and P>=0.86, so s<=8E/0.86.
    vals = [cost(Q(a, 1000)) for a, _ in BANDS]
    assert vals[0] < Q(114, 100000)
    upper = (114, 530, 1960, 4230, 24500)
    assert all(v < Q(b, 100000) for v, b in zip(vals, upper))
    assert 11*Q(114, 100000)+Q(44, 3)*Q(19, 100)**6 < Q(18, 1000)
    coeff = Q(114, 100000)
    for j, (a, u) in enumerate(BANDS):
        t = Q(upper[j+1], 100000) if j < 4 else Q(1000, a)
        coeff += t*Q(166, u)**6
        assert Q(119, 240)*Q(a, 1000)-Q(1, 3)-Q(11*u, 100000)-Q(14, 100000) > Q(8, 1000)
    assert 8*coeff < Q(18, 1000)

    assert product_up(50, 13) < 14
    assert Q(1, 7)+14*Q(855, 1000)**50 < Q(16, 100)
    sigma = sum(Q(1, p*p) for p in LARGE if p % 3 == 1) + Q(1, K)
    assert sigma < Q(35, 1000) and sigma-Q(1, 49) < Q(14, 1000)
    print("Five totient bands and both joint exceptional counts checked")


def repeats():
    cutoff = 500000
    size = 2*cutoff
    admissible = bytearray([1])*(size+1)
    admissible[0] = admissible[1] = 0
    for p in range(2, size+1):
        if p % 3 != 1:
            admissible[p::p] = bytes(size//p)
    pref = [0]*(size+1)
    for d in range(1, size+1):
        pref[d] = pref[d-1]+admissible[d]
    density = prod(Q(p-1, p) for p in (2, 5, 11, 17, 23, 29))/3
    assert density+Q(64, cutoff) < Q(11, 100)
    exc = sum(max(0, 100*(pref[2*j]-pref[j])-11*j) for j in range(2, cutoff, 3))
    assert exc == 6794 and Q(exc, 100*cutoff) < Q(14, 100000)
    assert all(lcm(a, b) >= 40 for a in range(2, 40, 3) for b in range(a+3, 2*a, 3))
    for omit in (False, True):
        # For each s, j=s/c decreases. Intersect (j,2j) with the
        # preceding union, whose nearest left endpoint is previous[s].
        previous = [0]*cutoff
        extra = [0]*cutoff
        for c in range(2, cutoff//2, 3):
            if omit and c % 7 == 0:
                continue
            for s in range(2*c, cutoff, 3*c):
                j = s//c
                lo = min(2*j, previous[s] or 2*j)
                extra[s] += pref[2*j]-pref[lo]
                previous[s] = j
        limit = 3 if omit else 4
        assert all(100*extra[s] <= limit*s for s in range(1, cutoff, 3))
    print("Both repeated-block tests checked through", cutoff-1, "interval excess", exc)


def margins():
    p = Q(3, 4)
    t = Q(18, 982)
    assert Q(1, 6) > t+Q(145, 1000)
    assert Q(982, 6000) > Q(16, 100)
    assert t/2 < Q(1, 100)
    assert t*Q(12, 30) < Q(75, 10000)
    assert t*Q(42, 120) < Q(7, 1000)
    assert t/3 < Q(8, 1000)
    assert p/2-Q(1, 3)-Q(1, 32) > Q(1, 100)
    assert p/2-Q(1, 3)-Q(1, 32) > Q(75, 10000)
    assert p*(Q(1, 2)-Q(1, 42))-Q(1, 3)-Q(1, 62) > Q(75, 10000)
    assert p*(Q(1, 2)-Q(1, 84))-Q(1, 3)-Q(1, 56) > Q(1, 100)
    assert Q(6, 7)*Q(97, 200)-Q(1, 3)-Q(1, 14) > Q(1, 100)
    assert Q(12, 13)*Q(92, 200)-Q(1, 3)-Q(1, 26) > Q(1, 100)
    assert p*(Q(1, 2)-Q(1, 840))-Q(1, 3)-Q(1, 80)-Q(111, 7000) > Q(1, 100)
    assert p*Q(11, 24)-Q(1, 3) > Q(1, 100)
    assert p*Q(119, 240)-Q(1, 3)-Q(3, 100) > Q(8, 1000)
    print("Boundary margins checked")


def double_test():
    # Small independent examples of the doubling and discard steps.
    count = 0
    for n in (35, 49, 77, 91, 119, 133, 169, 217, 245, 343):
        for alpha in range(1, n):
            removed = set()
            for x in range(1, n):
                d = gcd(n, x)
                s = n-3*(alpha*x % n)
                if d == 1 or s <= 0:
                    continue
                if s//d in (1, 2):
                    assert d not in removed
                    removed.add(d)
                for v in ((n-x)//d, -x//d):
                    acceptable = set()
                    for j in range(1, d):
                        if gcd(d, j) == 1 and n < 3*(alpha*v*j % n) < n+s:
                            acceptable.add(j)
                    assert {d-j for j in acceptable} == acceptable
                    assert not {2*j % d for j in acceptable}.intersection(acceptable)
                    count += 1
    print("Small sign and discard checks", count)


if __name__ == "__main__":
    moment()
    tails()
    repeats()
    margins()
    double_test()
