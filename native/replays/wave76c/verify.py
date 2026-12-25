"""Finite exact checks for Wave 76C. Limit arguments require independent review."""
try:
    import oracle
except ModuleNotFoundError as error:
    if error.name != "oracle":
        raise
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle

from fractions import Fraction


def check(condition, message):
    if not condition:
        raise ValueError(message)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def screen():
    samples = list(oracle.CANONICAL_SETS.values()) + [([1, 3, 4, 7], 5)]
    for steps, _ in samples:
        common = 0
        for g in steps:
            common = gcd(common, g)
        ratios = [g // common for g in steps]
        eps = Fraction(1, 32 * max(ratios))
        for q in ratios:
            for multiplier in (Fraction(1, 2), 1, 2):
                for x in (eps, 2 * eps):
                    value = multiplier * q * x
                    check(oracle.dist_to_int(value) == value >= eps * Fraction(1, 2),
                          "folded lower interval")
    # Full grids, a touching tail and more than N labels. Small N can fail.
    for N, expected in ((8, Fraction(0)), (12, Fraction(1, 2304)),
                        (16, Fraction(23, 7296))):
        grids = {g * b for g in (2, 3, 5) for b in range(N // 2, 2 * N + 1)}
        tail = set(range(10 * N, 10 * N + 4 * N // 5))
        check(grids & tail == {10 * N} and len(grids) > N, "touching bands")
        check(oracle.exact_p_N(grids | tail, N) == expected, "full grid measure")


def simultaneous(j):
    """An entire time interval for three frame returns, including close scales."""
    D, H, R, C = 7, 2, 3, 2
    K = D + R * H
    eps, rho = Fraction(1, 128), Fraction(1, 4)
    N = 4 * (K + 1) * 128 * j
    stride = j * 256 * N
    frames = ((1, (1, 2, 3)), (1 + stride, (2, 5)), (1 + 2 * stride, (3, 4)))
    M = C * N * max(G * max(qs) for G, qs in frames)
    center = Fraction(7, j) + Fraction(3, 256 * N * j)
    radius = eps / Fraction(2 * j * N * frames[-1][0])
    count = 0
    shortest = N
    for G, ratios in frames:
        Q = max(ratios)
        check(2 * Q <= j == eps * Fraction(N, 4 * (K + 1)), "return scale")
        check(4 * C * Q * eps < 1 and 4 * Q * eps < rho, "group cap")
        a = (j * G * center) // 1
        check(gcd(j, a) == 1, "primitive return")
        for t in (center - radius, center + radius):
            x = N * (j * G * t - a)
            check(eps <= x <= 2 * eps, "common time interval")
            # Extremes bound every b and every intermediate t by monotonicity.
            check(Fraction(2 * (K + 1) * j, N) <= x * Fraction(1, 2)
                  <= C * Q * x < Fraction(1, 2), "full lower envelope")
            for q in ratios:
                for u in (-H, H):
                    shifted = t + Fraction(u, N * M)
                    xp = N * (j * G * shifted - a)
                    check(abs(xp - x) < eps * Fraction(1, 2), "shift")
                    for d in range(1, D + 1):
                        z = shifted / Fraction(d)
                        e = gcd(q * a, j * d)
                        num, den = q * a // e, j * d // e
                        residual = N * (den * q * G * z - num)
                        check(e <= q * d and gcd(num, den) == 1, "reduction")
                        check(2 <= den <= rho * N and 0 < residual < rho
                              and e * residual == q * xp, "divided return")
                        shortest = min(shortest, den)
                        for b in (N // 2, N // 2 + 1, N, 2 * N - 1, 2 * N):
                            v = b * q * G
                            before = N * oracle.dist_to_int(v * t)
                            after = N * oracle.dist_to_int(v * z)
                            check(2 * (K + 1) <= before <= d * after + R * H
                                  and after > 1, "simultaneous clearance")
                            count += 1
    check(shortest == j // 5, "maximal denominator loss untested")
    return count


def packet_test():
    """Compare shifted, selected lifts with hits at the divided time."""
    N, M, R, H, D = 31, 93, 3, 2, 6
    outcomes = set()
    for v in (M, M + 1, 2 * M, 3 * M):
        y = Fraction(v, M)
        for u in (-H, 0, H):
            for d in range(1, D + 1):
                for error in (-2, -1, 0, 1, 2):
                    # The prescribed lift reaches both closed endpoints.
                    n = 5 * d
                    t = Fraction(N * n + error * d, N * v) - Fraction(u, N * M)
                    z = (t + Fraction(u, N * M)) / Fraction(d)
                    x = N * (n - v * t) / Fraction(y)
                    hit = oracle.dist_to_int(v * z) <= Fraction(1, N)
                    outcomes.add(hit)
                    check(hit == (abs(x - u) <= d / Fraction(y)), "packet hit")
                    if hit:
                        check(N * oracle.dist_to_int(v * t) <= D + R * H,
                              "single exceptional event")
    check(outcomes == {True, False}, "vacuous packet check")
    # Coincident lifts at 1/M. The longest letter is lost on division by two.
    letters = [(M, 1), (2 * M, 2), (3 * M, 3)]
    check(all(v == M * n for v, n in letters), "coincident centers")
    survivors = [(v, n // 2) for v, n in letters if n % 2 == 0]
    check(survivors == [(2 * M, 1)], "selection must precede election")


def budgets():
    for p, q, a, b in ((809, 1000, 809, 500), (1601, 2000, 1601, 1000),
                       (159, 200, 159, 100), (15061, 20000, 15061, 10000)):
        check(2 * Fraction(p, q) == Fraction(a, b), "cost conversion")
    for R in (1, 2, Fraction(5, 2), 3, 67):
        for y in (1, (1 + R) / Fraction(2), R):
            scaled_length = R / Fraction(y)
            scaled_rate = 2 * y / Fraction(R)
            check(1 <= scaled_length <= R and scaled_length * scaled_rate == 2,
                  "rescaled majorant")


if __name__ == "__main__":
    screen()
    count = sum(simultaneous(j) for j in (10, 30))
    packet_test()
    budgets()
    print("Wave 76C passed,", count, "divided clearance checks, four budgets")
