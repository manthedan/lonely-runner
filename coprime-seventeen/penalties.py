"""Exact two-exception computation in graphs.md. No external dependencies."""

from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def supported(d, R):
    """Largest divisor of d with all prime factors dividing R."""
    return gcd(d, R ** d.bit_length())


@cache
def vertex_cover(rows):
    """Verify a matching lower bound and a covering upper bound of equal size."""
    n = len(rows)
    occupied = {}

    def augment(i, used):
        for j in range(n):
            if not rows[i] >> j & 1 or j in used:
                continue
            used.add(j)
            if j not in occupied or augment(occupied[j], used):
                occupied[j] = i
                return True
        return False

    for i in range(n):
        augment(i, set())
    assert len(occupied) == len(set(occupied.values()))
    assert all(rows[i] >> j & 1 for j, i in occupied.items())

    left = set(range(n)) - set(occupied.values())
    right = set()
    while True:
        previous = len(left)
        right.update(j for i in left for j in range(n) if rows[i] >> j & 1)
        left.update(occupied[j] for j in right if j in occupied)
        if len(left) == previous:
            break
    # Take the untouched left vertices together with the touched right ones.
    assert all(i not in left or j in right
               for i, row in enumerate(rows) for j in range(n) if row >> j & 1)
    assert n - len(left) + len(right) == len(occupied)
    return len(occupied)


def cost(ell, R, pair):
    M = 7 * ell
    A = pair[0] % ell
    k = (ell - 2) // 3
    u = A * (k + 1) * pow(k, -1, ell) % ell
    parameters = []
    H = 1
    for a in pair:
        s = gcd(a, M)
        low, high = (M - a) // s, a // s
        H = lcm(H, s, low, high)
        assert supported(s, R) == 1  # s is 1 or 7
        parameters.append((a, low if supported(low, R) == low else 0,
                           high if supported(high, R) == high else 0))
    period = ell * supported(H, R)
    total = 0
    for xi in range(period):
        L = (u - xi) % ell
        B = (u - 1 + xi) % ell
        rows = []
        for t in range(L, M, ell):
            row = 0
            for a, first, second in parameters:
                if t < M - a:
                    if first and (xi + t) % first == 0:
                        continue
                elif second and (xi + t - M) % second == 0:
                    continue
                z = (-a - 1 - t) % M
                assert z % ell == B
                row |= 1 << (z // ell)
            rows.append(row)
        assert len(rows) == 7
        total += vertex_cover(tuple(rows))
    return Fraction(total, period * 7), period


def check(ell, R, q, expected):
    M = 7 * ell
    opt = min(map(Fraction, expected.values()))
    assert q == next(u for u in range(8, 14) if gcd(u, R) == 1)
    assert 1 - opt > max(Fraction(2, ell * q), Fraction(1, M))
    assert (M - 2) * (ell - 1) > M * (ell - 2)
    result = {}
    count = 0
    for a, b in combinations(range(1, M), 2):
        if a % ell == 0 or (b - a) % ell or gcd(a, b, M) > 1:
            continue
        if any(gcd(x, M) == 1 and supported(x * (M - x), R) != x * (M - x)
               for x in (a, b)):
            continue
        if (a, b) > (M - b, M - a):
            continue
        k, period = cost(ell, R, (a, b))
        print("ell =", ell, "pair", (a, b), "period", period, "cost", k)
        result[a, b] = str(k)
        count += period
    assert result == expected, result
    print("Minimum", opt, "from", count, "graphs")
    return count


if __name__ == "__main__":
    count = check(11, 30, 11, {
        (2, 35): "226/231", (5, 27): "17279/17325", (5, 49): "62/63",
        (21, 32): "27211/27720", (27, 49): "2273/2310",
    })
    count += check(17, 330, 13, {
        (7, 75): "4707/4760", (9, 77): "19489/19635", (11, 28): "3193/3213",
        (14, 99): "116533/117810", (21, 55): "52007/52360",
    })
    print("Checked", count, "graphs with", vertex_cover.cache_info().currsize, "distinct matrices")
