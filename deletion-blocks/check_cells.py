"""Averaged prime offsets, exact denominators and cell divisors."""

from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def valuation(n, p):
    i = 0
    while n % p == 0:
        i += 1
        n //= p
    return i


def cell(v, primes, lengths, shifts):
    factors = [valuation(v, p) for p in primes]
    rough = v // prod(p**f for p, f in zip(primes, factors))
    exps = [max(0, (f + s) // k * k - s) for f, s, k in zip(factors, shifts, lengths)]
    return rough * prod(p**f for p, f in zip(primes, exps))


def main():
    count = total = common = 0
    for P, primes in [(3, (2, 3)), (5, (2, 3, 5)), (7, (2, 3, 5, 7))]:
        K = 2
        Q = lcm(*range(1, P + 1)) ** K
        lengths = tuple(valuation(Q, p) for p in primes)
        offsets = list(product(*(range(k) for k in lengths)))
        M = 96
        for v in range(1, M + 1):
            bound = sum(Fraction(1, k * (p - 1)) for k, p in zip(lengths, primes))
            for p in range(P + 1, v + 1):
                if v % p == 0 and all(p % j for j in range(2, p)):
                    bound += Fraction(1, p)
            bad = 0
            for shifts in offsets:
                b = cell(v, primes, lengths, shifts)
                assert v % b == 0 and Q % (v // b) == 0
                for n in range(v):
                    d = v // gcd(n, v)
                    if b != cell(d, primes, lengths, shifts):
                        bad += 1
                    elif d < v:
                        assert d % b == 0 and Q % (v // d) == 0
                        common += 1
                    total += 1
            assert Fraction(bad, v * len(offsets)) <= bound
            count += 1
    print(
        count,
        "averages",
        total,
        "numerator/offset tests",
        common,
        "nontrivial common cells",
    )


if __name__ == "__main__":
    main()
