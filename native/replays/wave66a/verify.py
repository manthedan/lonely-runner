"""Standalone exact checks for Wave 66A. Run with python3 -OB verify.py."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import floor, gcd, isqrt, prod


def check(ok, *context):
    if not ok:
        raise ValueError(context)


def primes(lo, hi):
    return [p for p in range(max(lo, 2), hi)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def hit_intervals(v, g, N, p, j, ell, A):
    """Solve |vt-n| <= 1/N directly for x, with no reduction by gcd."""
    # Multiply |v(j+ell/p+x)/g - n| <= 1/N by Npg times den(A).
    scale = N * p * v * A.denominator
    start = N * v * (p * j + ell) * A.denominator
    stop = start + N * p * v * A.numerator
    radius = p * g * A.denominator
    period = N * radius
    for n in range(-((radius - start) // period), (stop + radius) // period + 1):
        lo = max(start, n * period - radius)
        hi = min(stop, n * period + radius)
        if lo < hi:
            yield F(lo - start, scale), F(hi - start, scale)


def sampled_good(V, g, N, p, A):
    """Good fraction within the p sample by unions on individual x intervals."""
    bad = F(0)
    for j in range(g):
        for ell in range(1, p):
            right = 0
            for lo, hi in sorted(piece for v in V
                                 for piece in hit_intervals(v, g, N, p, j, ell, A)):
                bad += max(0, hi - max(right, lo))
                right = max(right, hi)
    return 1 - bad / (F(g * (p - 1)) * A)


def zero_mass(a, b, p, N, A):
    return F(0) if a % p else min(F(1, b), F(1, N * a) / A)


def check_pair(v, g, N, p, A):
    ratio = F(v, g)
    a, b = ratio.numerator, ratio.denominator
    Q = p // gcd(p, a)
    D, T, U = b * Q, a * Q * A, F(b * Q, N)
    residues = Counter((a * Q * j + (a * Q // p) * ell) % D
                       for j in range(g) for ell in range(1, p))
    allowed = [r for r in range(D) if gcd(r, Q) == 1]
    H = F(len(allowed), D)
    check(H == (F(p - 1, p) if Q == p else 1), "density", Q)
    check(set(residues) == set(allowed) and len(set(residues.values())) == 1,
          "lift", v, g, p)
    paired = F(0)
    unrestricted = F(0)
    for m in range(1, floor(T + U) + 1):
        positive = max(0, min(T, m + U) - max(0, m - U))
        negative = max(0, min(T, -m + U) - max(0, -m - U))
        w = max(0, min(2 * T, 2 * U, T + U - m))
        check(positive + negative == w, "pair length", T, U, m)
        unrestricted += w
        if gcd(m, Q) == 1:
            paired += w
    check(paired <= unrestricted <= 2 * T * U, "integral", T, U)
    nonzero = paired / (T * D * H)
    check(nonzero <= F(2, N) / H, "nonzero probability", v, g, N, p)
    z = zero_mass(a, b, p, N, A)
    direct = 1 - sampled_good([v], g, N, p, A)
    check(direct == nonzero + z, "unfold", v, g, N, p, A, direct, nonzero, z)
    return nonzero, z


def test_sampling():
    count = 0
    for N in (3, 5, 8, 11):
        for p in primes(2, N):
            for g in range(1, 9):
                for v in range(1, 16):
                    for A in (F(1, N**3), F(1, 3), F(7, 8)):
                        check_pair(v, g, N, p, A)
                        count += 1
    # The lift can have p | b. Also test p | g with Q=1 and b>1.
    for v, g in ((1, 211), (211 * 211, 422), (211, 422), (3 * 211, 10)):
        check_pair(v, g, 212, 211, F(1, 212**3))
        count += 1
    return count


def test_endpoints():
    check(F(1, 100) + F(49, 50) * F(200, 199) < F(199, 200), "margin")
    for p in (5, 7, 11, 211, 223, 307):
        N = p + 1
        W = N
        A = F(1, N * N * W)
        check(p * W * A + F(p, N) == 1 - F(1, N * N), "last prime")
        check(check_pair(W, 1, N, p, A) == (0, 0), "endpoint silence")
        check(check_pair(W, 1, N, p, F(1, 4 * p * W))[0] > 0, "wide window")
        check(check_pair(1, 1, p, p, F(1, p**3))[0] > 0, "p=N leakage")
        check(check_pair(p, 1, N, p, A) == (0, 1), "core zero term")
        B = 100 * N * N * W
        a = (B // p + 1) * p
        for b in (1, 2, 200 * N + 1):
            while gcd(a, b) != 1:
                b += 1
            z = zero_mass(a, b, p, N, A)
            check(z == min(a * A, F(b, N)) / (F(b * a) * A) < F(1, 100 * N),
                  "cutoff", a, b)
        # Direct integration across many periods with the numerator above B.
        check(check_pair(a, 1, N, p, A)[1] < F(1, 100 * N), "fast step")
    for N in range(3, 101):
        starts = sorted(F(ell, p) for p in primes(2, N) for ell in range(1, p))
        check(all(x + F(1, N * N) < y for x, y in zip(starts, starts[1:] + [1])),
              "disjoint prime intervals", N)


def test_sets():
    cases = positive = 0
    for N in range(3, 10):
        for V in combinations(range(1, N + 3), N - 1):
            W = max(V)
            A = F(1, N * N * W)
            for p in primes(2, N):
                # With g=1 and the whole set in the core, this dichotomy is exact.
                missing = all(v % p for v in V)
                good = sampled_good(V, 1, N, p, A)
                check(good == int(missing), "small set", V, p)
                cases += 1
                positive += missing
    check(0 < positive < cases, "both outcomes")
    # Nonempty tails and a genuinely missing prime >=200, even at p=N-1.
    N, p, W = 212, 211, 110
    A = F(1, N * N * W)
    for g in (1, 2):
        core = [g * m for m in range(1, W + 1)]
        tail = [g * (N + i) + g - 1 for i in range(N - 1 - W)]
        V = core + tail
        check(len(set(V)) == N - 1 and 100 * W > 51 * N, "finite core")
        check(all(F(v, g).numerator % p for v in V), "prime missing")
        good = sampled_good(V, g, N, p, A)
        bound = 1 - F(2 * len(tail) * p, N * (p - 1))
        check(good >= bound > F(1, 200), "finite window", g, good)
        if g == 2:
            check(good < 1, "active tail")
    # Sum on disjoint prime samples with both a quiet core and active outsiders.
    N, g, W = 224, 2, 120
    A = F(1, N * N * W)
    ps = primes(200, N)
    core = [g * m for m in range(1, W + 1)]
    tail = [v for v in range(449, 700, 2) if all(v % p for p in ps)]
    V = core + tail[:N - 1 - W]
    check(len(V) == N - 1 and ps == [211, 223], "two prime samples")
    mass = sum((p - 1) * A * sampled_good(V, g, N, p, A) for p in ps)
    total = sum(p - 1 for p in ps) * A
    check(F(1, 200) * total < mass < total, "disjoint good measure")
    return cases, positive


def test_grids():
    N = 308
    M = 2 * N // 3
    h = N - 1 - M
    ps = primes(M + 1, N)
    P = prod(ps)
    B = 100 * N**2 * M
    check(len(ps) == 17 and min(ps) >= 200 and P > B, "primorial")
    for g, s in ((1, P), (P, 1)):
        V = [g * m for m in range(1, M + 1)] + [s * m for m in range(1, h + 1)]
        check(len(set(V)) == N - 1 and gcd(*V) == 1 and 100 * M > 51 * N,
              "two-grid example")
        nums = [F(v, g).numerator for v in V]
        for p in ps:
            check(P % p == 0 and all(a > B or a % p for a in nums), "missing", p)
    # Cancel all but the first three primes of the raw step. Leave a denominator
    # whose cancellation with the index varies, and try rational steps as well.
    c = prod(ps[:3])
    for step, g in ((P, 30 * (P // c)), (F(P, 5), 6 * (P // c)), (P, 1), (P, P)):
        reduced = F(step, g)
        u, d = reduced.numerator, reduced.denominator
        charged = set()
        for m in range(1, M + 1):
            v = step * m
            if F(v).denominator != 1:
                continue
            ratio = F(v, g)
            a = ratio.numerator
            check(a == u * (m // gcd(m, d)) and ratio.denominator == d // gcd(m, d),
                  "step reduction", step, g, m)
            if a <= B:
                charged.update(p for p in ps if a % p == 0)
        check(u % prod(charged) == 0 and prod(charged) <= B, "product", u)
        check(charged == (set(ps[:3]) if u == c else set()), "partial cancellation")
    # A single step can carry exactly C+2 distinct primes under the cutoff.
    N, C = 1024, 1
    B = 100 * N**(C + 2)
    ps = primes(3 * N // 4 + 1, N)
    check(prod(ps[:C+2]) <= B < (3 * N // 4)**(C + 3) <= prod(ps[:C+3]),
          "prime capacity")


if __name__ == "__main__":
    print("Single-speed integrations:", test_sampling())
    test_endpoints()
    print("Small set/prime cases and missing primes:", test_sets())
    test_grids()
    print("PASS: Wave 66A exact finite checks")
