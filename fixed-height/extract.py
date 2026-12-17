"""Canonical speed extraction and finite checks.

Call extract(N, speeds) to get an unnormalized sublist. This is an
asymptotic reduction. It is not a finite test of the conjecture.
"""

from itertools import combinations
from math import factorial, gcd, isqrt, lcm
from random import Random


def common_powers(values, m):
    """LCM of all divisors supported by at least m positions."""
    a = list(values)
    if not 1 <= m <= len(a):
        raise ValueError("m is outside the list")
    for i in range(1, len(a)):
        for j in range(i, 0, -1):
            x, y = a[j - 1], a[j]
            a[j - 1], a[j] = gcd(x, y), lcm(x, y)
    return a[-m]


def extract(N, speeds):
    """Take the cut sublist in the integer version of Theorem 3."""
    v = sorted(speeds)
    if (
        not isinstance(N, int)
        or N < 2
        or any(not isinstance(x, int) or x <= 0 for x in v)
    ):
        raise ValueError("expected integer N >= 2 and positive integer speeds")
    if len(v) > N or len(v) != len(set(v)):
        raise ValueError("expected at most N distinct speeds")
    m = 51 * N // 100 + 1
    if len(v) < m:
        return v
    q = common_powers(v, m)
    b = N.bit_length()
    r = b.bit_length()
    cutoff = b >> isqrt(r)
    residue = pow(factorial(cutoff), 4 * r**3, q)
    step = q // gcd(residue, q)
    return [x for x in v if x <= b * v[m - 1] and x % step == 0]


def check():
    count = 0
    for n in range(1, 8):
        for v in combinations(range(1, 15), n):
            for m in range(1, n + 1):
                q = lcm(
                    *(d for d in range(1, v[-1] + 1) if sum(x % d == 0 for x in v) >= m)
                )
                assert common_powers(v, m) == q
                count += 1
    print("Divisibility order statistics", count)

    ntests = 0
    rng = Random(4903)
    for N in range(2, 85):
        for _ in range(8):
            b = N.bit_length()
            r = b.bit_length()
            m = 51 * N // 100 + 1
            E = factorial(b >> isqrt(r)) ** (4 * r**3)
            v = sorted(set(rng.sample(range(1, 12 * N), N)))
            q = lcm(
                *(d for d in range(1, v[-1] + 1) if sum(x % d == 0 for x in v) >= m)
            )
            assert extract(N, reversed(v)) == [
                x for x in v if x <= b * v[m - 1] and x * E % q == 0
            ]
            ntests += 1
    huge = [(2**800 * 3**600 * 11**257) * v for v in (1, 2, 3, 5, 7, 9, 11)]
    assert common_powers(huge, 6) == huge[0]
    assert extract(10, [*huge, 1, 3, 7]) == huge
    assert extract(6, [19, 5, 1]) == [1, 5, 19]
    print("Canonical list checks", ntests + 2)


if __name__ == "__main__":
    check()
