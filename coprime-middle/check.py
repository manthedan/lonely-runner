"""Rational moment checks for local.md. No external dependencies."""

from fractions import Fraction as F
from math import isqrt, prod


R = 10000
Q = range(8, 145, 8)
PRIMES = [p for p in range(7, R+1)
          if all(p % d for d in range(2, isqrt(p)+1))]


def upper_moment(q, large):
    """Upper bound for the Euler product over the larger primes."""
    scale = 10**12
    t = scale
    for p in large:
        a = p**q
        b = (p-1)**q
        # 1 + ((p/(p-1))**q - 1) / p
        t = (t*((p-1)*b+a) + p*b-1) // (p*b)
    return F(t, scale)*F(R-q, R-2*q)


def exceptional_mass(small, M, tau, pair_constant):
    """Coefficient of D in the bound for exceptional positive distances."""
    total = F()
    for d, z in small:
        T = max(F(1), 1/(tau*z))
        total += z/d * min(F(q, q-1)*M[q]/T**(q-1) for q in Q)
    return 2*pair_constant*F(11, 3)*total


def distribution(t, small, M, baseline):
    """Upper bound for the probability that a residual label has eta <= t."""
    total = F()
    for d, z in small:
        prob = baseline*z/d
        total += prob*min([F(1)] + [M[q]*(t*z)**q for q in Q])
    return total


def require(a, b):
    print(f"{a.numerator*10**6//a.denominator}/1000000 (rounded down), limit {b}")
    if a >= b:
        raise ArithmeticError((a, b))


def check(primes, tau, pair_constant, exceptional_limit, bounds):
    M = {q: upper_moment(q, primes[8:]) for q in Q}
    small = [(1, F(1))]
    for p in primes[:8]:
        small += [(p*d, F(p, p-1)*z) for d, z in small]
    baseline = prod(F(p-1, p) for p in primes[:8])
    require(exceptional_mass(small, M, tau, pair_constant), exceptional_limit)
    for t, limit in bounds:
        require(distribution(F(t, 1000), small, M, baseline), F(limit, 1000))
    # Convenient also for all t < .7 by monotonicity of t**(q-1).
    all_eight = prod(1+(F(p, p-1)**8-1)/p for p in primes[:8])*M[8]
    require(F(7, 10)**7 * all_eight, F(2, 5))


if __name__ == "__main__":
    check(PRIMES, F(7, 10), F(20, 9), F(1, 40),
          [(760, 20), (845, 150), (900, 280), (980, 780)])
    check([p for p in PRIMES if p % 3 == 1], F(74, 100), F(2), F(1, 100),
          [(820, 25), (850, 120), (900, 170), (980, 500)])
