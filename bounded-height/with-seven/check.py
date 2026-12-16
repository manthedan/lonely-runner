"""Check the finite potentials and fractional allocation in this directory."""

from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction
from math import isqrt
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
SEVEN = {2: Fraction(7, 25), 3: Fraction(7, 31)}


def upper(a, b):
    return (a+b-1)//b


def demands(starts):
    M = 1_000_000
    scale = 10**20
    prime = bytearray([1])*(2*M)
    for d in range(2, isqrt(2*M-1)+1):
        if prime[d]:
            prime[d*d::d] = bytes(1+(2*M-1-d*d)//d)
    assert starts == [p for p in range(7, 67) if prime[p]] + [67, 131, 263]
    sums = dict.fromkeys(starts, 0)
    prod = scale
    for p in range(7, 2*M, 2):
        if not prime[p]:
            continue
        base = starts[bisect_right(starts, p)-1]
        assert base == p or base >= 67
        sums[base] += upper(prod, (p-1)**2)
        prod = upper(prod*p, p-1)
    sums[starts[-1]] += upper(prod, 2*(M-1))
    return {p: Fraction(sums[p], scale) for p in starts}


def line_tests():
    # Feeding every set of exactly the threshold size suffices by monotonicity.
    lines = []
    for k, mass in SEVEN.items():
        for mask in range(2, 128, 2):
            if bin(mask).count('1') == 7-k:
                a, b = mass.numerator, mass.denominator
                lines.append(f'7 1 {mask} 1 {a} {a} {b}')
    assert len(lines) == 21
    return '\n'.join([str(len(lines))] + lines) + '\n'


def verify_shares(weights):
    rates = {(7, k): (Fraction(k, 6), (7*mass-1)/6)
             for k, mass in SEVEN.items()}
    for line in weights.splitlines():
        p, h, k, t = map(int, line.split())
        n = p*h
        assert p >= 11 and h < k < n and 0 < t < n
        if p < 67:
            assert k*p*p <= n*(p*p-1)
        assert (p, k) not in rates
        rates[p, k] = (Fraction(k-h, n-h), Fraction(t, n+t))
    assert len(rates) == 68
    starts = sorted({p for p, _ in rates})
    cost = demands(starts)
    got = dict.fromkeys(starts, Fraction())
    used = set()
    change = defaultdict(int)
    for line in (ROOT/'shares.txt').read_text(encoding='ascii').splitlines():
        p, k, left, right, ticks = line.split()
        p, k, ticks = int(p), int(k), int(ticks)
        left, right = Fraction(left), Fraction(right)
        endpoint, rate = rates[p, k]
        assert 0 <= left < right <= endpoint <= 1
        assert 0 < ticks <= 10**6
        change[left] += ticks
        change[right] -= ticks
        got[p] += (right-left)*rate*Fraction(ticks, 10**6)
        used.add((p, k))
    assert used == set(rates)
    active = 0
    for point in sorted(change):
        active += change[point]
        assert 0 <= active <= 10**6
    assert active == 0
    worst = max(cost[p]/got[p] for p in starts)
    for p in starts:
        assert got[p] > cost[p]
        print('Base', p, 'demand at most', upper(10**9*cost[p].numerator,
                                                cost[p].denominator),
              'supply at least', 10**9*got[p].numerator//got[p].denominator,
              'in billionths')
    print('Maximum demand/supply at most',
          upper(worst.numerator*10**9, worst.denominator), 'billionths')
    assert worst < Fraction(199, 200)


def run(source, data):
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp)/'verify'
        subprocess.run(['c++', '-O3', str(source), '-o', str(binary)], check=True)
        subprocess.run([str(binary)], input=data, text=True, check=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run this check with assertions enabled.")
    weights = (ROOT/'weights.txt').read_text(encoding='ascii')
    run(ROOT.parent/'order35'/'lines.cpp', line_tests())
    run(ROOT/'verify.cpp', weights)
    verify_shares(weights)
