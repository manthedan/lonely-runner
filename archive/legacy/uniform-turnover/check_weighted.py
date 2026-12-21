"""Exact finite checks for the weighted change and count estimates."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm


def divisors(n):
    return [j for j in range(1, n + 1) if n % j == 0]


def mark(v, j, speeds):
    q = v // gcd(j, v)
    return int(not any(w < v and w % q == 0 for w in speeds))


def conditional(v, w, speeds):
    """Check the fixed displacement representative law and Möbius expansion."""
    g = gcd(v, w)
    a, b = v // g, w // g
    factors = divisors(a)
    f = {}
    for n in range(a):
        active = [j for j in range(v) if (n + b * j) % a == 0]
        assert len(active) == g
        value = Q(sum(mark(v, j, speeds) for j in active), g)
        key = gcd(n, a)
        assert f.setdefault(key, value) == value
    alpha = Q(sum(mark(v, j, speeds) for j in range(v)), v)
    assert alpha == sum(f[gcd(n, a)] for n in range(a)) / a
    phi = sum(gcd(i, a) == 1 for i in range(a))
    assert phi * f[1] <= a * alpha
    coeff = {}
    for d in factors:
        assert all(f[d] <= f[u] for u in divisors(d))
        coeff[d] = f[d] - sum(c for u, c in coeff.items() if d % u == 0)
        primes = sum(len(divisors(u)) == 2 for u in divisors(d))
        assert abs(coeff[d]) <= 2**primes * f[1]
    assert sum(c / d for d, c in coeff.items()) == alpha
    return len(factors), a


def same_side(N, v, w):
    """Check the extra small-shift boundary relation in both orientations."""
    g = gcd(v, w)
    a, b = v // g, w // g
    count = 0
    for ratio in (Q(1, 64), Q(1, 32), Q(1, 17)):
        h = 2 * ratio / (N * v)
        for offset in (Q(1), Q(3, 2), Q(2)):
            u = h * offset
            p = lcm(N * v, N * w, u.denominator)
            av, aw = p // (N * v), p // (N * w)
            delta = p // lcm(v, w)
            shift = int(p * u)

            intervals = [
                ((max(-d, d - shift), d), (-d - shift, min(-d, d - shift)))
                for d in (av, aw)
            ]
            for (start, end), (left, right) in zip(*intervals):
                for n in range((start - right) // delta, (end - left) // delta + 1):
                    if n and max(start, left + n * delta) < min(end, right + n * delta):
                        assert 3 * b >= N
                        assert abs(abs(n) * N - b + a) <= 4 * ratio * b
                        count += 1
    return count


def layered(values):
    x = Q(0)
    total = Q(0)
    # Integrate the indicator that every listed fraction exceeds a level.
    for y in sorted(values):
        total += (y - x) * int(all(v >= y for v in values))
        x = y
    return total


def changes(speeds):
    N = 10
    period = N * lcm(*speeds)
    cells = []
    weights = {}
    for v in speeds:
        selected = [j for j in range(v) if mark(v, j, speeds)]
        weights[v] = Q(len(selected), v)
        radius = period // (N * v)
        for j in selected:
            c = j * (period // v)
            cells.append((c - radius, c + radius))
    coverage = [0] * period
    for start, end in cells:
        for i in range(start, end):
            coverage[i % period] += 1
    M = Q(sum(coverage), period)
    assert M == Q(2, N) * sum(weights.values())
    for a, b in product(weights.values(), repeat=2):
        assert layered([a, b]) == min(a, b)
    for j in range(max(coverage) + 1):
        above = sum(k > j for k in coverage)
        moment = sum(k for k in coverage if k > j)
        assert moment * period - above * sum(coverage) >= above * (period - above)

    for shift in (1, period // 40, period // 8, period // 2, period):
        # Each real center contributes two segments for changes, even
        # when the segments coincide modulo one for a large displacement.
        events = {}
        for start, end in cells:
            for begin, finish in (
                (max(start, end - shift), end),
                (start - shift, min(start, end - shift)),
            ):
                for i in range(begin, finish):
                    events[i % period] = events.get(i % period, 0) + 1
        signed = sum(
            abs(k - coverage[(i + shift) % period]) == 1 for i, k in enumerate(coverage)
        )
        assert signed >= sum(x == 1 for x in events.values())
        assert signed >= sum(x * (2 - x) for x in events.values())
        par = sum(weights[v] * min(Q(v * shift, period), Q(2, N)) for v in speeds)
        assert Q(sum(events.values()), period) == 2 * par
    return 5


def main():
    groups = residues = checks = 0
    for speeds in combinations(range(1, 10), 3):
        for v, w in product(speeds, repeat=2):
            n, m = conditional(v, w, speeds)
            groups += n
            residues += m
        checks += changes(speeds)
    boundary = sum(
        same_side(N, v, w)
        for N in (3, 5, 7, 11, 19)
        for v, w in combinations(range(1, 30), 2)
    )
    assert boundary > 0
    gamma = Q(1, 10000)
    assert (1 - gamma) / 4 > Q(1, 5)
    assert gamma / 20 == Q(1, 200000)
    assert (1 - gamma / 4) > Q(1, 5)
    print("displacement residue classes", residues)
    print("Möbius divisor coefficients", groups)
    print("same-side boundary tests", boundary)
    print("counts and changes", checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
