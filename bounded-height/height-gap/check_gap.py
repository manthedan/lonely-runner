"""Exact arithmetic for sampling, spectral spread and propagation. Python standard library only."""

from fractions import Fraction as Q
from itertools import product
from math import isqrt

if not __debug__:
    raise RuntimeError("Use a Python interpreter with assertions enabled.")


def primes(n):
    sieve = bytearray([1]) * (n+1)
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n-p*p)//p + 1)
    return [p for p in range(2, n+1) if sieve[p]]


def check_five():
    # At each shift, at most one nonzero class can enter the arc.
    # Even allowing the choice of H after seeing h and the target,
    # at most two unit classes of h permit hits on both rows.
    for targets in product(range(1, 5), repeat=3):
        successes = 0
        for h in range(1, 5):
            def both(i):
                H = (2**i) * h
                return all(
                    (q-2*H) % 5 == targets[i] or (q-4*H) % 5 == targets[i+1]
                    for q in (H, 3*H)
                )
            successes += both(0) or both(1)
        assert successes <= 2


def check_prefix():
    # Integral from zero of 4 min(t^2, 1/81).
    def w_int(t):
        if t < 0:
            return -w_int(-t)
        return 4*(min(t, Q(1,9))**3 / 3 + max(Q(0), t-Q(1,9))/81)

    def lead(x):
        r, z = Q(1,3), Q(2,9)
        return (
            (w_int(r) - w_int(r - 2*min(x, z))) / 2
            + w_int(r-z) - w_int(r-max(x, z))
        )

    def integral(x):
        return lead(x) if x <= Q(1,2) else 2*lead(Q(1,2)) - lead(1-x)

    # The positive slope crossings of a=3/40. Also check the period end.
    r, b = Q(1,3), Q(3,40)
    z = [(r+b)/2, r+b, 1-r+b, 1-(r-b)/2, Q(1)]
    assert [240*x for x in z] == [49, 98, 178, 209, 240]
    assert 4*b*b == Q(9,400)
    vals = [34992000*(integral(x) - Q(9,400)*x) for x in z]
    assert vals == [73097, 18194, 75754, 60217, 172680]

    # L4 integral up to the near endpoint of the omitted interval.
    assert Q(2,81) > Q(9,400)
    at7 = Q(2,81)/9 + Q(2,3)/9**3 + Q(4,81)/12
    assert at7 > Q(9,400)*Q(11,36)
    assert Q(4,49)/3 > Q(9,400)


def check_constants():
    c, delta = Q(1,10**10), Q(1,10**6)
    P, P1 = 10**6, 10**15
    b = 10**15
    v = b//3
    for p in primes(P):
        if p >= 5:
            v = v*(p-2)//p
    m = Q(".00435")
    assert Q(v,b) > m
    print("Normalizing product >=", Q(v,b))

    alpha = Q(".093")
    assert Q(1,P1) + 4*(Q("1.001")*c + Q(1,P1))/(m*(delta-2*c)) < alpha
    eps = Q(".000016")
    assert (6*(delta+2*c)+c+Q(1,P-1))/(1-alpha) < eps/2

    loss = Q(".02248")
    assert Q(9,400) - Q(4,81)*2*c/delta > loss
    gamma = (loss-alpha/10)/(1-alpha)
    gap = Q(".028")
    assert gamma*(2-gamma) > gap

    D, mu = Q(".00242"), Q(".00581")
    assert (4/gap+8)*eps < D
    assert Q(12,5)*D < mu

    sigma = Q(".000009")
    assert 8*delta+c < sigma
    W, T = Q(".065"), Q(".066")
    L = 2 - sigma
    U = L-T
    assert W > 11*mu
    assert T > W+sigma
    assert Q(7,9)+W < Q(".85")
    assert 1+Q(1,10)+W < L-Q(7,9)
    assert Q(3,2)*mu < Q(".05")
    assert 2*T+6*D < Q(".15")
    assert T+3*D+sigma < Q(".2")
    assert Q(".04") > 2*mu
    assert U-Q("1.84")-W > mu


if __name__ == "__main__":
    check_five()
    check_prefix()
    check_constants()
    print("All exact checks passed.")
