"""Exact finite potentials and a rational upper sum for all primes p >= 11."""

from bisect import bisect_right
from fractions import Fraction
from math import isqrt
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent


def upper(a, b):
    return (a+b-1)//b


def costs(weights):
    """Return the integral constants d_p/p certified by each group."""
    groups = {}
    for line in weights.splitlines():
        p, h, step, *values = map(int, line.split())
        n = p*h
        assert p not in groups and values
        assert all(n > t > 0 for t in values)
        assert values == sorted(values, reverse=True)
        assert h+step*len(values) < n
        if p < 31:
            assert (h+step*len(values))*p*p <= (p*p-1)*n
        groups[p] = sum(Fraction(step*t, n*(n+t)) for t in values)
    assert sorted(groups) == [11, 13, 17, 19, 23, 29, 31, 47, 67]
    return groups


def verify_sum(groups):
    M = 1_000_000
    scale = 10**20
    prime = bytearray([1])*(2*M)
    for d in range(2, isqrt(2*M-1)+1):
        if prime[d]:
            prime[d*d::d] = bytes(1+(2*M-1-d*d)//d)

    starts = sorted(groups)
    sums = dict.fromkeys(starts, 0)
    prod = scale
    for p in range(11, 2*M, 2):
        if not prime[p]:
            continue
        base = starts[bisect_right(starts, p)-1]
        assert base == p or base >= 31
        sums[base] += upper(prod, p*(p-1))
        prod = upper(prod*p, p-1)
    sums[starts[-1]] += upper(prod, 2*(M-1))
    total = Fraction()
    for p in starts:
        charge = Fraction(sums[p], scale)/groups[p]
        total += charge
        rate = groups[p]
        print('Base', p, 'rate at least', 10**9*rate.numerator//rate.denominator,
              'charge at most', upper(10**9*charge.numerator, charge.denominator),
              'in billionths')
    print('Total charge at most', upper(10**9*total.numerator, total.denominator),
          'in billionths')
    assert total < Fraction(49, 50)


def main():
    if not __debug__:
        raise RuntimeError("This check requires Python assertions.")
    weights = (ROOT/'weights.txt').read_text(encoding='ascii')
    groups = costs(weights)
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp)/'verify'
        subprocess.run(['c++', '-O3', '-std=c++17', str(ROOT/'verify.cpp'),
                        '-o', str(binary)], check=True)
        subprocess.run([str(binary)], input=weights, text=True, check=True)
    verify_sum(groups)


if __name__ == '__main__':
    main()
