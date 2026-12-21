"""Exact finite checks for the fiber argument and the simultaneous cuts."""

from fractions import Fraction as F
from itertools import pairwise, permutations, product
from math import gcd, prod
from random import Random

rng = Random(69539118)


def factors(n):
    p = 2
    while p * p <= n:
        if n % p == 0:
            a = 1
            while n % p == 0:
                n //= p
                a *= p
            yield p, a
        p += 1
    if n > 1:
        yield n, n


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def center_test():
    runs = rows = merged = 0
    for N, G in [(14, 30), (16, 24), (22, 42), (32, 60), (18, 90), (26, 105)]:
        ds = [d for d in divisors(G) if 1 < d <= N // 2]
        for trial in range(8):
            V = rng.sample(
                [(a, d) for d in ds for a in range(1, 10) if gcd(a, d) == 1],
                min(N, len(ds) * 5),
            )
            # Includes separate active lifts of the same rational at endpoints.
            for i in range(1 + 2 * N):
                x = i  # base point in units of 1/(2N)
                tests = {}
                original = set()
                for a, d in V:
                    for j in range(-1, a + 2):
                        if abs(a * x - j * 2 * N) > 2 * d:
                            continue
                        rows += 1
                        z = F(j, a)
                        c, q = z.numerator, z.denominator
                        assert gcd(q, d) == 1
                        orig = {y for y in range(G) if (a * y + j) % d == 0}
                        assert orig == {y for y in range(G) if (q * y + c) % d == 0}
                        original |= orig
                        if (z, d) not in tests:
                            tests[z, d] = a
                        else:
                            merged += 1
                            tests[z, d] = min(a, tests[z, d])
                direct = {
                    y
                    for y in range(G)
                    if any(
                        min(
                            (a * (x + 2 * N * y)) % (2 * N * d),
                            (-a * (x + 2 * N * y)) % (2 * N * d),
                        )
                        <= 2 * d
                        for a, d in V
                    )
                }
                from_tests = {
                    y
                    for (z, d) in tests
                    for y in range(G)
                    if (z.denominator * y + z.numerator) % d == 0
                }
                assert original == direct == from_tests
                runs += 1
    return runs, rows, merged


def crt_test():
    num = coincidences = nontrivial = 0
    for G in [
        2**3 * 5 * 7 * 11,
        3 * 5**2 * 7 * 13,
        2 * 7 * 11 * 13,
        3 * 5 * 7 * 11 * 13,
    ]:
        ds = [d for d in divisors(G) if 1 < d and all(p >= 5 for p, _ in factors(d))]
        for trial in range(18):
            centers = [
                F(rng.randrange(-4, 8), rng.choice([1, 2, 3, 4])) for _ in range(2)
            ]
            tests = [(z, rng.choice(ds)) for z in centers for _ in range(5)]
            rng.shuffle(tests)
            survive = [True] * G
            for z, d in tests:
                m = sum(survive)
                assert m > 0
                hit = 0
                for y, s in enumerate(survive):
                    if s and (z.denominator * y + z.numerator) % d == 0:
                        hit += 1
                        survive[y] = False
                delta = sum(F(2, p) for p, _ in factors(d))
                assert delta >= 1 or F(hit, m) <= F(1, d) / (1 - delta)
                num += 1
            m = sum(survive)
            assert m > 0
            for b in divisors(G):
                delta = sum(F(2, p) for p, _ in factors(b) if p >= 5)
                if delta >= 1:
                    continue
                cnt = [0] * b
                for y, s in enumerate(survive):
                    cnt[y % b] += s
                assert max(cnt) * b * (1 - delta) <= m
                coincidences += b
            # Force full-population enumeration over complete prime-power blocks.
            N = 9
            for d in [G, G // 2 if G % 2 == 0 else G // 3]:
                fac = list(factors(d))
                rng.shuffle(fac)
                b = 1
                for p, powp in fac:
                    b *= powp
                    if b > N * N:
                        break
                delta = sum(F(2, p) for p, _ in factors(b) if p >= 5)
                if delta >= 1:
                    continue
                outer = prod(powp for p, powp in factors(G) if b % p)
                xnum = rng.randrange(0, 13)
                a = rng.choice([k for k in range(1, 20) if gcd(k, d) == 1])
                for c in range(outer):
                    subset = [y for y in range(c, G, outer) if survive[y]]
                    if not subset:
                        continue
                    cnt = 0
                    for y in subset:
                        w = (a * (xnum + y * 13)) % (13 * d)
                        cnt += min(w, 13 * d - w) * N <= 13 * d
                    assert F(cnt, len(subset)) * (1 - delta) <= F(2, N) + F(1, b)
                    nontrivial += 1
    return num, coincidences, nontrivial


def record_test():
    # The value 6 denotes permanent violation. Smaller values expire.
    cases = 0
    for finite in product(range(5), repeat=4):
        changes = 0
        for order in permutations((*finite, 6)):
            first = [
                next((i for i, r in enumerate(order) if r > j), 5) for j in range(6)
            ]
            shifted = sum(i != k for i, k in pairwise(first))
            soft = [r for r in order if r < 6]
            records = sum(x > max(soft[:i], default=-1) for i, x in enumerate(soft))
            assert shifted <= records
            for i, k in pairwise(first):
                assert i <= k
                assert all((int(i < b) - int(k < b)) <= int(i != k) for b in range(6))
            changes += shifted
            cases += 1
        assert changes <= 120 * sum(F(1, i) for i in range(1, 5))
    return cases


if __name__ == "__main__":
    print("Merging base points, active congruences, duplicates", center_test())
    print("Sequential tests, residue cells, large-grid cases", crt_test())
    print("Ordering and prefix changes", record_test())
