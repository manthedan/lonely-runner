"""Exact separation bounds for the two standard templates."""

from collections import Counter
from math import isqrt, prod

B = 1800
Q = 1000
Z = 10**15
DEG = 48


def ceil_div(a, b):
    return (a + b - 1) // b


def packed(L, x, y, d):
    """L in units 1/B. Adjacent output spacing in [x,y]/B."""
    if L <= 0:
        return 0
    length = L // d
    for j in range(21):
        if L <= d * j * y:
            break
        length = max(length, j * x + min(x, L - d * j * y))
    return length


def thresholds():
    # The whole comparison is twice the available mass over odd parity
    # classes. Return the final constants in units of 1/(4B).
    assert B % 18 == 0
    first = Counter()
    second = Counter()
    for i in range(2 * B):
        j = i + 1
        q0 = 7 * B // 6 + ceil_div(j, 2)
        if j <= 7 * B // 9:
            q1 = max(q0, B + j)
            first[2 * packed(2 * B - q1, i, j, 3)] += 1
            even = 14 * B // 9 - q1
            odd = min(2 * B, 14 * B // 9 + i) - max(2 * B - i, q1)
            first[2 * packed(max(even, odd), 2 * i, 2 * j, 2)] += 1
        if j <= 7 * B // 6:
            second[2 * packed(2 * B - q0, i, j, 3)] += 1
        else:
            second[i] += 1
    assert sum(first.values()) == 2 * B * 7 // 9
    assert sum(second.values()) == 2 * B
    return first, second


def primes():
    return [i for i in range(3, 10001, 2) if all(i % q for q in range(2, isqrt(i) + 1))]


def moment(ps, e):
    # Bound on E[prod_{p|n, p in ps or p>10000}(1-1/p)^(-e)].
    value = Z
    for p in ps:
        value += ceil_div(value * (p**e - (p - 1) ** e), p * (p - 1) ** e)
    return ceil_div(value * 10000, 10000 - 2 * e)


def distribution(ps):
    small = [p for p in ps if p <= 23]
    tail = moment([p for p in ps if p > 23], DEG)
    prod_p = prod(small)
    terms = []
    for mask in range(1 << len(small)):
        numerator, denominator, count = 1, 1, 1
        for i, p in enumerate(small):
            if (mask >> i) & 1:
                numerator *= p - 1
                denominator *= p
            else:
                count *= p - 1
        # tail * (j/Q / (numerator/denominator))**DEG
        terms.append((count, tail * denominator**DEG, (Q * numerator) ** DEG))
    assert sum(c for c, _, _ in terms) == prod_p
    upper = []
    for j in range(Q + 1):
        s = 0
        z = j**DEG
        for count, a, b in terms:
            s += count * min(Z, ceil_div(a * z, b))
        upper.append(ceil_div(s, prod_p))
    return upper


def check(table, limit, upper, M2):
    assert min(table) * 13 >= 4 * B
    assert 13**2 * M2 < Q * Z
    for m in range(2, limit + 1):
        s = sum(
            count * upper[min(Q, ceil_div(4 * B * m, a))] for a, count in table.items()
        )
        assert s * Q < (m - 1) * 2 * B * Z, (m, s / (2 * B * Z))
    print("Excluded positive masses through", limit, "/", Q)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use a Python interpreter with assertions enabled.")
    ps = primes()
    upper = distribution(ps)
    first, second = thresholds()
    m2 = moment(ps, 2)
    check(first, 75, upper, m2)
    check(second, 100, upper, m2)
