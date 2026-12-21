"""Finite two-prime enumeration with exact divisor and complement checks."""

from collections import Counter
from itertools import combinations
from math import comb, prod

W = 90000
Y = 360
SMALL = 8
J_START = 5
LARGE = 13


def sieve(limit):
    least = list(range(limit + 1))
    for p in range(2, limit + 1):
        if least[p] == p:
            for i in range(p * p, limit + 1, p):
                least[i] = min(least[i], p)
    facts = [()] * (limit + 1)
    for i in range(2, limit + 1):
        facts[i] = (least[i],) + facts[i // least[i]]
    return facts, [p for p in range(2, limit + 1) if least[p] == p]


def split_check():
    factors, primes = sieve(W)

    def medium(n):
        return {p for p in factors[n] if J_START < p <= Y}

    tested = Counter()
    for lower, upper in [(13, 27), (27, 54), (54, 108), (108, 216), (216, Y)]:
        for minimum_q in (LARGE, Y + 1):
            for f_is_c in (False, True):
                witnesses = {}
                representations = 0
                for f in range(lower, upper + 1):
                    possibilities = [p for p in factors[f] if p >= LARGE]
                    if not possibilities:
                        continue
                    for g in range(minimum_q, W // f + 1):
                        D = f * g
                        if max(factors[g]) < minimum_q:
                            continue
                        if prod(p for p in factors[D] if p <= J_START) > SMALL:
                            continue
                        big = [p for p in factors[D] if p > J_START]
                        if len(big) != len(set(big)):
                            continue
                        c = f if f_is_c else g
                        if len(medium(c)) > 2:
                            continue
                        representations += 1
                        for p in possibilities:
                            for q in factors[g]:
                                if q < minimum_q:
                                    continue
                                L = D // (p * q)
                                assert D == p * q * L and p != q
                                subset = medium(L)
                                chosen = medium(c) & subset
                                a = prod(chosen if f_is_c else subset - chosen)
                                assert a == prod(medium(f // p))
                                assert f % (a * p) == 0 and 1 <= f // (a * p) <= SMALL
                                assert p * a <= upper and p * a * SMALL >= lower
                                witnesses.setdefault(D, (p, q, L, a))
                                tested["factor choices"] += 1
                upper_count = 0
                for L in range(1, W // (minimum_q * LARGE) + 1):
                    subset = medium(L)
                    ways = set()
                    for j in range(3):
                        for choice in combinations(subset, j):
                            a = prod(choice if f_is_c else subset - set(choice))
                            ways.add(a)
                    assert len(ways) == sum(comb(len(subset), j) for j in range(3))
                    for a in ways:
                        for p in primes:
                            if p * a > upper:
                                break
                            if p < LARGE or p * a * SMALL < lower:
                                continue
                            for q in primes:
                                if p * q * L > W:
                                    break
                                if q < minimum_q:
                                    continue
                                upper_count += 1
                assert len(witnesses) <= representations
                assert len(witnesses) <= upper_count
                tested["admissible displacements"] += len(witnesses)
                tested["large q"] += sum(q > Y for _, q, _, _ in witnesses.values())
                tested["interval comparisons"] += 1
    assert all(tested.values())
    for k, v in sorted(tested.items()):
        print(k, v)


if __name__ == "__main__":
    split_check()
