#!/usr/bin/env python3
"""Finite checks for branching.md plus sample profile tests.

These test the discrete ingredients. They do not verify the analytic limit proof.
Run with Python 3, without the -O option.
"""
from itertools import product
from math import gcd


def check_terminal_table():
    counts = []
    for modulus, bound in [(2, 12), (4, 12), (8, 5)]:
        tested = good = 0
        for table in product(range(1, bound + 1), repeat=modulus):
            tested += 1
            # t_{1+j(c-1)}=j for each class of a denominator just below 1.
            if not all(any(table[(j * z) % modulus] == j
                           for j in range(1, bound + 1))
                       for z in range(modulus)):
                continue
            # t_{1+j(c-2)}=2j for each unit class just below 2.
            if not all(any(table[(j * z) % modulus] == 2 * j
                           for j in range(1, bound // 2 + 1))
                       for z in range(1, modulus, 2)):
                continue
            good += 1
            assert table[0] % 2 == 0, (modulus, table)
        assert good
        counts.append((modulus, tested, good))
    return counts


def check_parity_doubling():
    # Partition a circle into n equal cells. Doubling maps each cell over
    # the two indicated complete cells. E is exactly the opposite-even set.
    good = 0
    for n in range(2, 16, 2):
        for mask in range(1 << n):
            even_pair = {i for i in range(n)
                         if mask >> i & 1 and mask >> (n-1-i) & 1}
            if even_pair and all((2*i+j) % n in even_pair
                                 for i in even_pair for j in (0, 1)):
                assert len(even_pair) == n, (n, mask, even_pair)
                good += 1
    return good


def check_signed_profiles():
    # Enumerate integral endpoints with u_i + u_{1-i}=2, including
    # degenerate inactive classes. Test the doubling and positive-cell rules.
    height = 5
    counts = []
    for m in range(1, 11):
        pairs = [(i, (1-i) % m) for i in range(m) if i < (1-i) % m]
        good = set()
        tested = 0
        for values in product(range(2-height, height+1), repeat=len(pairs)):
            u = [1]*m
            for (i, j), value in zip(pairs, values):
                u[i], u[j] = value, 2-value
            if u[0] < 1:
                continue
            low = [u[(i+1) % m]-2 for i in range(m)]
            if any(lower > upper for lower, upper in zip(low, u)):
                continue
            tested += 1
            active = {i for i in range(m) if low[i] < u[i]}
            valid = True
            for i in active:
                k = next(k for k in range(1, m+1) if (i-k) % m in active)
                a = (2*i-u[i]) % m
                if a not in active or low[a] > -u[i] or u[a] < 2*k-u[i]:
                    valid = False
                    break
            if not valid:
                continue
            # The slope and doubled-gap rule imply the bound u_j <= j.
            assert all(u[j % m] <= j for j in range(1, m+1)), (m, u)
            cells = [(i-j) % m for i in active
                     for j in range(max(0, low[i]), u[i])]
            if sorted(cells) != list(range(m)):
                continue
            g = u[0]
            assert m % g == 0 and active == set(range(0, m, g)), (m, u)
            assert all((low[a],u[a]) == (-g,g) for a in active)
            good.add(g)
        assert good == {g for g in range(1, height+1) if m % g == 0}
        counts.append((m, tested, sorted(good)))
    return counts


def check_surplus():
    tested = 0
    for q in range(3, 24, 2):
        for mask in range(1 << 12):
            if 2*mask.bit_count() >= q:
                continue
            n = [0]*q
            for i in range(1, 13):
                if mask >> (i-1) & 1:
                    n[i % q] += 1
                    n[-i % q] += 1
            surplus = missing = 0
            for h, count in enumerate(n):
                nxt = n[2*h % q]
                r = max(nxt-1, 0) - (count == 0 and nxt >= 2)
                assert r >= 0
                assert nxt <= (nxt > 0) + (count == 0) + r
                surplus += r
                missing += (count == 0 and nxt <= 1)
            assert surplus <= missing
            assert missing - surplus == q - sum(n)
            tested += 1
    return tested


def check_roots():
    # Lower bound for the number of available input classes mod d for
    # a single unit b=1 and every 1 <= a <= A simultaneously.
    tested = 0
    for d in range(1, 300):
        for A in range(1, 16):
            r = [x for x in range(d)
                 if all(gcd(1 - a*x, d) == 1 for a in range(1, A+1))]
            z = {(1 - (1 + x % A)*x) % d for x in r}
            assert len(r) <= len(z) * A * (A+1) // 2
            left, p, bound = d, 2, 1
            while left > 1:
                if left % p == 0:
                    left //= p
                    bound *= max(1, p-A)
                    while left % p == 0:
                        bound *= p
                        left //= p
                p += 1
            assert len(r) >= bound
            tested += 1
    return tested


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require Python assertions.")
    print("Terminal tables (modulus, tested, passing)", check_terminal_table())
    print("Nonempty invariant opposite-even patterns", check_parity_doubling())
    print("Profiles (modulus, tested, surviving dilations)", check_signed_profiles())
    print("Signed surplus instances", check_surplus())
    print("Residue root counts", check_roots())
