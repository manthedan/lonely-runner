"""Rational arithmetic for the bound on sets omitting all units."""

from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod
from pathlib import Path

PRIMES = [n for n in range(7, 10001) if all(n % a for a in range(2, isqrt(n) + 1))]


def small_primes(include_eleven):
    primes = [q for q in PRIMES if q <= 61 and (q != 11 or include_eleven)]
    unit = prod(1 - F(1, q) for q in primes)
    masks = [s for k in (1, 2, 3) for s in combinations(primes, k)]
    weights = [unit * prod(F(1, q - 1) for q in s) for s in masks]
    # Use density at most one on masks outside the table.
    bound = 1 - unit - sum(weights)
    path = Path(__file__).with_name(f"mask{len(primes)}.dat")
    rows = path.read_text(encoding="ascii").splitlines()
    assert len(rows) == (575 if include_eleven else 469)
    for row in rows:
        y, *idx = map(int, row.split())
        assert y > 0 and len(idx) == 5
        assert all(0 <= j < len(masks) for j in idx)
        union = [q for j in idx for q in masks[j]]
        assert 7 in union and len(union) == len(set(union))
        multiplier = F(y, 10**11)
        bound += F(10, 3) * multiplier
        for j in idx + [idx[0]]:
            weights[j] -= multiplier
    bound += sum(max(w, 0) for w in weights)
    threshold = F(4, 11) if include_eleven else F(1, 3)
    assert bound < threshold - F(78, 1000)
    print(f"{path.name} upper bound {float(bound):.10f}")


def finite_blocks():
    gap = F(78, 1000)
    cutoffs = (61, 113, 251, 547, 1201, 2647, 5351, 10000)
    for i, b in enumerate(cutoffs[1:]):
        a = cutoffs[i]
        primes = [q for q in PRIMES if a < q <= b]
        unit = prod(1 - F(1, q) for q in primes)
        h = primes[0]
        factor = 3 * unit - 2 + F(2, h)
        assert 0 < factor < 1
        gap = factor * gap - F(2, 3 * h)
        assert gap > F(19, 10000)
        print(f"through {b} lower gap {float(gap):.10f}")


def tail():
    assert 33 - F(220, 13) - F(1815, 13**2) - F(8040, 13**3) > 0
    for j in range(4):
        assert 2**j * F(13, 13+j)**11 >= F(3, 4)
    assert 2 * F(16, 17)**11 > 1
    assert F(7, 10) * F(19, 10000) * F(10000, 13) * F(3, 4) >= F(2, 3)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    small_primes(False)
    small_primes(True)
    finite_blocks()
    tail()
