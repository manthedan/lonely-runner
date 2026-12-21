"""Independent finite checks for powers.md, separate from its proof."""

from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm


def D(m, j):
    return m / (2 * j) - (1 - m) / (2 * (j + 1))


def delta(m, h):
    if h == 0:
        return F(0)
    n = max(1, int(1 / (2 * h)))
    return max(F(0), D(m, n + 1), min(D(m, n), h - (1 - m) / (n + 1)))


def envelope_term(m, r, j):
    return m / j - r + max(F(0), 2 * r - F(1, j))


def check_exponents():
    counts = [0, 0, 0]
    for num_m in range(25):
        m = F(num_m, 24)
        L = 1 - m
        for num_h in range(1, 25):
            h = F(num_h, 24)
            d = delta(m, h)
            assert d <= max(0, D(m, 1))
            if h <= F(1, 2):
                assert d >= h - L
            n = max(1, int(1 / (2 * h)))
            cell_max = F(0)
            for j in range(n, n + 4):
                r = min(h, (j + m) / (2 * j * (j + 1)))
                cell_max = max(
                    cell_max, min(envelope_term(m, r, i) for i in range(1, j + 4))
                )
            assert d == cell_max, (m, h, d, cell_max)
            counts[0] += 1
            for num_e in range(1, num_m + 1):
                e = F(num_e, 24)
                k = int((L + e) / h)
                c = min(max(e / i, h - L / i) for i in range(1, 27))
                if k > 0:
                    assert c == min(e / k, h - L / (k + 1))
                    assert c / h <= e / (e + k * L / (k + 1))
                    if e <= k * D(m, k):
                        assert c <= d, (m, h, e, k, c, d)
                else:
                    assert c == h - L
                counts[1] += 1
            for k in range(1, 20):
                if m <= F(k, 2 * k + 1) and k * h <= L:
                    assert d == 0
                    counts[2] += 1
    assert delta(F(45, 100), F(15, 100)) == F(1, 160)
    assert delta(F(1, 2), F(1, 5)) == F(1, 30)
    print("Exponent cells, moment costs, sharp ranges:", *counts)


def add(A, B):
    return tuple(tuple(x + y for x, y in zip(a, b)) for a, b in zip(A, B))


def mul(A, B):
    return tuple(tuple(sum(x * y for x, y in zip(a, b)) for b in zip(*B)) for a in A)


def unit(n):
    return tuple(tuple(int(x == y) for y in range(n)) for x in range(n))


def power(A, k):
    ans = unit(len(A))
    while k:
        if k % 2:
            ans = mul(ans, A)
        A = mul(A, A)
        k //= 2
    return ans


def gram(A, p):
    T = tuple(
        tuple(sum((a * u - z) % p == 0 for a in A) for u in range(1, p))
        for z in range(1, p)
    )
    return mul(tuple(zip(*T)), T)


def check_gram():
    cases = 0
    for p in [3, 5, 7]:
        for ks in [(1,), (2, 2), (2, 3), (2, 3, 6), (3, 4, 5)]:
            C = Dm = unit(p - 1)
            for i, k in enumerate(ks):
                B = gram({1, 1 + i % (p - 1), p - 1}, p)
                C, Dm = add(C, power(B, k)), mul(Dm, B)
            N = lcm(*ks)
            S = tuple((0,) * (p - 1) for _ in range(p - 1))
            for r in range(N):
                S = add(S, mul(power(C, r), power(Dm, N - 1 - r)))
            assert add(mul(C, S), power(Dm, N)) == add(mul(Dm, S), power(C, N))
            for x in product([-1, 0, 1], repeat=p - 1):
                assert (
                    sum(
                        x[i] * x[j] * (C[i][j] - Dm[i][j])
                        for i in range(p - 1)
                        for j in range(p - 1)
                    )
                    >= 0
                )
                cases += 1
    print("Gram cases:", cases)


def smooth(n, y):
    for q in range(2, y + 1):
        while n % q == 0:
            n //= q
    return n == 1


def count(A, M, p):
    buckets = [[] for _ in range(p)]
    for a, u in product(A, M):
        buckets[a * u % p].append(a)
    all_pairs = sum(len(B) ** 2 for B in buckets)
    primitive = sum(gcd(a, b) == 1 for B in buckets for a, b in product(B, repeat=2))
    return all_pairs, primitive


def check_primitive():
    tests = 0
    for p in [3, 5, 7, 11]:
        for y in sorted({1, 2, 3, p - 1}):
            for mask in range(1, 1 << (p - 1)):
                M = [u for u in range(1, p) if mask & (1 << (u - 1))]
                m = len(M)
                ratios = [0]
                A = []
                for X in range(1, 2 * p + 1):
                    if X % p and smooth(X, y):
                        A.append(X)
                    J, P = count(A, M, p)
                    if X <= isqrt(p):
                        assert P <= m * m
                        ratios.append(F(P, X * m))
                    if X < p:
                        # Overcount by allowing every common gcd.
                        low = (
                            X * m * max(ratios) * sum(F(1, d) for d in range(1, X + 1))
                        )
                        # For U>sqrt(p) the primitive contribution is at most
                        # 4 U^2 m^2/p. Use sum(1/d^2) < 2.
                        assert J <= low + F(8 * X * X * m * m, p)
                    else:
                        # At most ceil(X/p) representatives of each residue.
                        assert J <= X * m * m * ((X + p - 1) // p)
                    tests += 1
    print("Smooth interval cases:", tests)


if __name__ == "__main__":
    check_exponents()
    check_gram()
    check_primitive()
