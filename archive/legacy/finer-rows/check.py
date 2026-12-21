"""Finite identities for the residue lift, merged edges, and exponent margins."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def check_branches():
    cases = nonzero = projections = 0
    primes = (5, 7, 11, 13, 17)
    records = defaultdict(list)
    for d in (19, 23, 29, 31):
        for n, p, q in product(range(d), primes, primes):
            if p == q:
                continue
            u, first = (p * n) % d, (q * n) // d
            endpoint = q * n % d
            branch, v = divmod(q * u, d)
            other, v2 = divmod(p * endpoint, d)
            assert v2 == v
            z = -((other - branch) * pow(q, -1, p) % p)
            assert u - z * d == p * n
            assert p * first == branch - other - q * z
            assert (u * pow(d, -1, p) - z) % p == 0
            assert p * n - u == -z * d
            assert (q * z - branch + other) % p == 0
            nonzero += z != 0
            cases += 1
            records[d, n, q].append((p, u, z, endpoint, first))
            for den in (1, 2, 3, 4):
                for shift in (-3, 0, 4):
                    y = q * shift - den * first
                    x = p * y - den * other
                    assert (x + den * branch) % q == 0
                    for r in (2, 3):
                        lift = r * v // d
                        original = q * (r * u % d) // d
                        assert r * branch == original + q * (r * u // d) - lift
                        assert (r * x - den * lift + den * original) % q == 0
                        projections += 1
    for rows in records.values():
        assert len(rows) == len(primes) - 1
        assert len({row[3:] for row in rows}) == 1
        assert len({row[0] for row in rows}) == len(rows)
    print(
        "Legs, nonzero residues, projections, merged edges",
        cases,
        nonzero,
        projections,
        len(records),
    )


def check_counts():
    cross = legs = groups = triples = 0
    primes = (5, 7, 11, 13)
    points = [
        Fraction(n, d) for d in range(1, 16) for n in range(-d, d + 1) if gcd(n, d) == 1
    ]
    for seed in range(20):
        copies = Counter()
        for q, p in product(primes, repeat=2):
            if q == p:
                continue
            for branch in range(q):
                j = (seed + 2 * q + branch * branch) % p
                z = (branch - j) * pow(q, -1, p) % p
                copies[p, z] += 1
        incidence = defaultdict(set)
        for i, x in enumerate(points):
            for p in primes:
                if x.denominator % p:
                    z = x.numerator * pow(x.denominator, -1, p) % p
                    if copies[p, z]:
                        incidence[p, z].add(i)
        local = 0
        for label, cnt in copies.items():
            size = len(incidence[label])
            local += cnt * size * (size - 1)
            legs += cnt
            groups += 1
        pair_sum = 0
        for (i, x), (j, y) in combinations(enumerate(points), 2):
            det = x.numerator * y.denominator - y.numerator * x.denominator
            assert det
            for (p, z), cnt in copies.items():
                if i in incidence[p, z] and j in incidence[p, z]:
                    assert det % p == 0
                    pair_sum += 2 * cnt
                    cross += 1
        assert local == pair_sum
        triples += local
    print(
        "Legs, groups, cross determinants, ordered triples",
        legs,
        groups,
        cross,
        triples,
    )


ONE = 10000


def check_dense(beta0, beta, k):
    direct = returning = 0
    omega = 5 * beta0 - ONE
    for t in (0, beta - ONE // 4, 2 * beta - ONE // 2):
        for j in (ONE - 2 * t, ONE - t):
            for rho in (ONE - beta + 2 * t, ONE, ONE + t):
                total = j + rho
                g = 2 * total - k
                assert g > max(0, 3 * ONE + beta - k)
                assert 5 * ONE + beta - k - 2 * g <= 5 * beta0
                if rho > 2 * omega:
                    continue
                for a in (total - 2 * omega, j):
                    for delta in (0, j // 2, j, ONE):
                        for b in sorted({0, min(delta, j)}):
                            sp = k + total - a - delta
                            jq, rq = a + delta - b, total - b
                            jb, rb = delta, total - a
                            assert sp + jq == k + rq
                            assert sp + jb == k + rb
                            gq = 2 * (jq + rq) - sp
                            gb = 2 * (jb + rb) - sp
                            gp = max(gq, gb)
                            assert (
                                4 * (2 * a + 3 * (delta - b) + total - k) == 3 * gq + gb
                            )
                            assert gp >= 7 * ONE - 23 * beta0 > ONE // 10
                            assert gp > 2 * ONE + beta - k
                            assert 4 * ONE - k + beta - 2 * gp <= 47 * beta0 - 13 * ONE
                            if gq >= gb:
                                assert jq > 0
                                direct += 1
                            else:
                                assert jb > 0
                                returning += 1
    return direct, returning


def check_mixed(beta0, beta, k):
    few = mixed = positive = 0
    for t in sorted({ONE // 4, (ONE // 4 + beta) // 2, beta}):
        gap = beta - t
        for sigma in sorted({0, min(gap, 2 * t - ONE // 2)}):
            theta = ONE + sigma
            for c in (t + sigma, ONE, ONE + sigma // 2):
                for error in sorted({0, gap - sigma, sigma // 2}):
                    if c + error > theta or error > max(
                        gap - sigma, (c + error - ONE) // 2
                    ):
                        continue
                    for e in (0, t // 3):
                        for d in (-sigma, 0, theta - 2 * t):
                            big = d + e
                            if big < 0:
                                continue
                            rho = t - sigma + c + big
                            if rho > ONE + t:
                                continue
                            for left in (ONE - t - sigma - error, ONE - t):
                                r = k - t - sigma + c + e - left
                                if d >= theta - 2 * t:
                                    g = 2 * (left + rho) - r
                                    assert g >= 5 * ONE - 3 * beta - k
                                    gamma = max(0, 7 * beta0 - 2 * ONE)
                                    area = 5 * ONE - k + beta - 2 * g
                                    assert area <= gamma
                                    positive += area > 0
                                    w = 2 * ONE - left - rho
                                    assert 2 * w + gamma < ONE - sigma - c - error
                                    few += 1
                                    continue
                                j = theta - 2 * t - d
                                total = j + rho
                                assert k + total == r + left + theta
                                assert total >= theta
                                g = 2 * (left + theta) - k
                                assert g > max(0, 3 * ONE + beta - k)
                                assert 5 * ONE + beta - k - 2 * g <= 5 * beta0
                                omega = 5 * beta0 - ONE
                                assert omega < rho and 2 * omega < theta
                                mixed += 1
    return few, mixed, positive


def check_margins():
    sums = Counter()
    for beta0 in (2500, 2674, 2858, 2941, 2999):
        for beta in sorted({ONE // 4, (ONE // 4 + beta0) // 2, beta0}):
            for k in (
                2 * ONE,
                3 * ONE,
                2 * ONE + (3 * ONE - beta) * ONE // (3 * ONE - beta0),
            ):
                assert k + 5 * beta <= 3 * ONE + 5 * beta0
                assert 4 * ONE - k - 3 * beta > 0
                direct, returning = check_dense(beta0, beta, k)
                few, mixed, positive = check_mixed(beta0, beta, k)
                sums.update(
                    direct=direct,
                    returning=returning,
                    few=few,
                    mixed=mixed,
                    positive=positive,
                )
    assert min(sums.values()) > 0
    print("Q, B, few-right, mixed, positive-area exponents", *sums.values())


if __name__ == "__main__":
    check_branches()
    check_counts()
    check_margins()
