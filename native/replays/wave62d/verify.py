#!/usr/bin/env python3
"""Exact finite regressions. The uniform and asymptotic proofs are in blueprint.md."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, gcd, lcm, prod
from pathlib import Path
import sys


def check(test, label):
    if not test:
        raise ValueError(label)


def oracle_screen():
    for base in Path(__file__).resolve().parents:
        if (base / "oracle.py").is_file() and base.name == "native":
            sys.path.insert(0, str(base))
            break
    else:
        print("Standalone mode, repository oracle unavailable")
        return
    import oracle
    oracle.verify_f_kill_mass()
    oracle.verify_g2_barrier_exact()
    oracle.verify_239_240_exact()
    for speeds, _ in oracle.CANONICAL_SETS.values():
        check(oracle.exact_L(speeds)[0] >= F(1, len(speeds)+1), "canonical clearance")
    check(oracle.exact_L((1, 3, 4, 7))[0] == F(1, 5), "coprime")
    print("Repository oracle screen passed")


def independent(speeds, h):
    return len(set(map(sum, combinations_with_replacement(speeds, h)))) == comb(len(speeds)+h-1, h)


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(F, row))
        for j, entry in enumerate(v):
            if not entry:
                continue
            if j not in pivots:
                pivots[j] = [F(x, entry) for x in v]
                break
            v = [x-entry*y for x, y in zip(v, pivots[j])]
    return len(pivots)


def rank_tests():
    for size in range(2, 7):
        for speeds in combinations(range(1, 9), size):
            for h in (2, 3):
                first, rows = {}, []
                for word in combinations_with_replacement(range(size), h):
                    val = sum(speeds[i] for i in word)
                    row = [word.count(i) for i in range(size)]
                    orig = first.setdefault(val, row)
                    if row != orig:
                        rel = [x-y for x, y in zip(row, orig)]
                        check(sum(rel) == sum(x*v for x, v in zip(rel, speeds)) == 0, "balanced")
                        check(sum(map(abs, rel)) <= 2*h, "length")
                        rows.append(rel)
                maximum = max(j for j in range(1, size+1)
                              if any(independent(S, h) for S in combinations(speeds, j)))
                check(rank(rows) >= size-maximum, "pivot deletion")


def height(x, y):
    return max(x, y)//gcd(x, y)


def avoidance(speeds, phases, radius):
    # Exact circular endpoint sweep for possibly shifted closed hits.
    changes = {F(0): 0, F(1): 0}
    active = 0
    for v, phase in zip(speeds, phases):
        for j in range(v):
            lo = F(j-phase-radius, v) % 1
            hi = F(j-phase+radius, v) % 1
            active += int(lo > hi)
            changes[lo] = changes.get(lo, 0)+1
            changes[hi] = changes.get(hi, 0)-1
    last = mass = F(0)
    for x in sorted(changes):
        if not active:
            mass += x-last
        active += changes[x]
        check(active >= 0, "event count")
        last = x
    return mass


def clusters():
    for radix in (7, 11):
        groups = [tuple(a*radix**i for a in (1, 2, 3)) for i in range(3)]
        speeds = sum(groups, ())
        check(not independent(speeds, 2), "Sidon obstruction")
        for h in (2, 3):
            for color in zip(*groups):
                check(independent(color, h), "color uniqueness")
        for i, x in enumerate(speeds):
            for j, y in enumerate(speeds):
                check((height(x, y) <= 3) == (i//3 == j//3), "ratio component")
        r = F(1, len(speeds)+1)
        for shifts in product(range(3), repeat=3):
            phases = [F(shifts[i//3]*(i+1), 7) for i in range(len(speeds))]
            check(avoidance(speeds, phases, r) > 0, "finite shifted test")
    check(avoidance((1, 3, 4, 7), (0,)*4, F(1, 5)) == 0, "strict endpoint")
    groups = [(6, 9), (14, 35), (20, 25)]
    units = []
    for group in groups:
        den = lcm(*(F(v, group[0]).denominator for v in group))
        units.append(group[0]//den)
    for reps in product(*groups):
        factors = [v//u for v, u in zip(reps, units)]
        seen = set()
        for row in product(range(-4, 5), repeat=3):
            lifted = tuple(x*(prod(factors)//a) for x, a in zip(row, factors))
            check(lifted not in seen, "relation injection")
            seen.add(lifted)
            check(sum(x*v for x, v in zip(lifted, reps)) ==
                  prod(factors)*sum(x*u for x, u in zip(row, units)), "lift identity")


def fejer(q, j):
    return max(F(0), 1-F(abs(j), q))


def kernel(q, j):
    return 2*fejer(2*q, j)-fejer(q, j) if q else F(j == 0)


def inverse():
    # Verify the beta integral by monomial expansion after u=t/(1+t).
    for m in range(2, 26):
        n = m-1
        w = [sum(F((-1)**(j+i)*m*comb(n-j, i), i+j+1) for i in range(n-j+1))
             for j in range(n+1)]
        for j in range(n+1):
            check(w[j] == F((-1)**j, comb(n, j)), "beta weight")
            check((m-j)*w[j]+(j*w[j-1] if j else 0) == m*int(j == 0), "pinning")
    # Symmetrize (cos x-cos y)^2. The two doubled modes have total coefficient 1.
    for m, expected in ((3, F(-3, 2)), (4, F(0)), (5, F(5, 12))):
        coefficients = {}
        for u, v in product((-1, 1), repeat=2):
            for mode, sign in (((u+v, 0), 1), ((0, u+v), 1), ((u, v), -2)):
                coefficients[mode] = coefficients.get(mode, F(0))+F(sign, 4)
        value = F(0)
        for mode, coeff in coefficients.items():
            j = sum(int(t != 0) for t in mode)
            value += coeff*F((-1)**j, comb(m-1, j))
        check(value == expected, "inverse sign change")
    for d in range(1, 65):
        Q = 1 << (d-1).bit_length()
        scales = [1 << i for i in range(Q.bit_length())]
        for j in range(2*Q+1):
            pieces = [kernel(q, j)-kernel(q//2, j) for q in scales]
            check(all(not v or 2*j > q for q, v in zip(scales, pieces)), "band gap")
            check(sum(pieces)+int(j == 0) == kernel(Q, j), "telescoping")
            if j <= d:
                check(kernel(Q, j) == 1, "pin reproduction")


def budgets():
    for p in range(1, 41):
        check(2**p*p**p <= 6**p*factorial(p), "extrapolation")
        for s in (2, 3, 7):
            lagrange = [prod(F(s*p-j, i-j) for j in range(p+1) if j != i)
                        for i in range(p+1)]
            check(sum(abs(x) for x in lagrange) <= (6*s)**p, "interpolation norm")
            check(sum(i**p*x for i, x in enumerate(lagrange)) == (s*p)**p, "exact degree")
    for L in range(1, 129):
        a = F(1, 10**6*L)
        check(F(1, 32)+40*L*a <= F(1, 16), "nested balls")
        check(1000*a*L <= F(1, 2), "contraction")
        for d in {1 << (L-1), (1 << (L-2))+1 if L >= 2 else 1}:
            n = 10**15*d*L*L
            G = 32*d*n
            for _ in range(20*L):
                G = F(6*d, a)+1000*a*n+F(G, 2)
            check(G <= F(n, 8*L), "gradient")
            tau = F(1, 256*d)
            check(1536*d <= F(5, 2)**(10*L), "log bound")
            check(512*d*10*L <= F(n, 8), "middle extrapolation")
            check(n*tau >= 128, "middle tail")
            # log(2) >= 1/2, log(1536d) <= 10L.
            check(1+n*F(tau, 8)+d*10*L-F(n+1-d, 2) < -16, "last tail")
            for t in (tau, 2*tau, F(1, 256), F(1)):
                low = [q for q in (1 << j for j in range(L)) if 256*t*q <= 1]
                high = [q for q in (1 << j for j in range(L)) if 256*t*q > 1]
                check(sum(low)*t+sum(high)*tau <= F(1, 32), "density range")
                check(all(F(2*d, q) <= 512*d*t for q in high), "high degree")


if __name__ == "__main__":
    oracle_screen()
    rank_tests()
    clusters()
    inverse()
    budgets()
    print("Wave 62D exact finite checks passed")
