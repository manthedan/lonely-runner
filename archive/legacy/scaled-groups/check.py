"""Finite checks for the multiplier representation, using rational arithmetic."""

from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd, prod

M = 12
P = (5, 7, 11)
DILATIONS = (1, *P, P[0] ** 2, P[0] * P[1])


def order(n, p):
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def unit(n):
    """Unit part at each of 2 and 3, combined modulo 12."""
    return next(
        r
        for r in range(M)
        if (r - n // 2 ** order(n, 2)) % 4 == 0 and (r - n // 3 ** order(n, 3)) % 3 == 0
    )


def transport(d, j, initial):
    """Apply (4) in each prime step."""
    u, v, xi = 1, F(d), unit(d)
    for p in P:
        exponent = order(d, p)
        e = -exponent if exponent else initial
        for _ in range(order(j, p)):
            if e >= 0:
                u *= p
            else:
                v /= p
                xi = xi * pow(p, -1, M) % M
            e += 1
    return u, v, xi


def test_transport():
    count = 0
    for d, j, initial in product(range(1, 1001), DILATIONS, range(4)):
        g = gcd(d, j)
        assert transport(d, j, initial) == (j // g, d // g, unit(d // g))
        count += 1
    return count


def test_interval(a, length, role, residue):
    assert residue == a % M
    left = (a * 3 > length) + (a * 4 >= length * 3) + role - 2
    return left, left + ((residue + 2 * role) % 5)


def direct(b, length, j, role):
    """Earliest speed at each source-time center modulo one."""
    centers = {}
    for a in range(1, length + 1):
        w = a * b * j
        lo, hi = test_interval(a, length, role, a % M)
        for n in range(w):
            centers.setdefault(F(n, w), (F(lo, w), F(hi, w)))
    return centers


def overlap(one, two):
    return max(F(0), min(one[1], two[1]) - max(one[0], two[0]))


@cache
def totient(n):
    return sum(gcd(i, n) == 1 for i in range(n))


def formula(length, j, k):
    answer = F(0)
    for d in range(1, length * min(j, k) + 1):
        intervals = []
        for role, dilation in enumerate((j, k)):
            u, v, xi = transport(d, dilation, 1)
            a = int(v)
            if a > length:
                break
            residue = next(
                r
                for r in range(M)
                if (r - xi * 2 ** order(d, 2)) % 4 == 0
                and (r - xi * 3 ** order(d, 3)) % 3 == 0
            )
            lo, hi = test_interval(a, length, role, residue)
            intervals.append((F(lo, u), F(hi, u)))
        else:
            answer += overlap(*intervals) * F(totient(d), d)
    return answer


def test_covariance():
    count = 0
    for length in range(1, 11):
        reference = {
            (j, k): formula(length, j, k) for j, k in product(DILATIONS, repeat=2)
        }
        for base in (1, 3):
            records = {
                (j, role): direct(base, length, j, role)
                for j, role in product(DILATIONS, range(2))
            }
            for (j, k), expected in reference.items():
                first, second = records[j, 0], records[k, 1]
                assert expected == sum(
                    overlap(first[c], second[c]) for c in first.keys() & second.keys()
                )
                count += 1
    return count


def pull(rectangle, c):
    """Lengths of inverse images in u,v,z under (5)."""
    u, v, z = rectangle
    return u / c, v * c, z / c**2


def test_scales():
    count = 0
    ratios = {F(a, b) for b in range(1, 9) for a in range(1, b + 1)}
    for lengths, c, d in product(product(range(1, 4), repeat=3), ratios, ratios):
        assert pull(pull(lengths, c), d) == pull(lengths, c * d)
        changed = pull(lengths, c)
        assert prod(changed[:2]) == prod(lengths[:2])
        assert prod(changed) * c**2 == prod(lengths)
        assert changed[1] <= lengths[1] and changed[2] >= lengths[2]
        count += 1
    return count


if __name__ == "__main__":
    assert __debug__
    print("denominator and residue transports", test_transport())
    print("finite group covariances", test_covariance())
    print("real scale tests", test_scales())
