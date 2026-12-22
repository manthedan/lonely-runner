#!/usr/bin/env python3
"""Finite checks for Wave 60E. The asymptotic arguments are in blueprint.md."""
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm, prod
from pathlib import Path
import sys


def check(ok, label):
    if not ok:
        raise ValueError(label)


def feasible(speeds, radii, phases):
    # Each closed component has some runner at a left endpoint.
    for v, r, a in zip(speeds, radii, phases):
        for j in range(v):
            t = F(j + r - a, v)
            if all(s <= (u*t + b) % 1 <= 1-s
                   for u, s, b in zip(speeds, radii, phases)):
                return True
    return False


def weighted():
    for k in (2, 3, 4, 5, 12, 32):
        speeds = tuple(range(1, k+1))
        for denom in (60*k, 600*k):
            s = F(1, denom)
            radii = [F(1, 2)-s] + [3*s]*(k-1)
            check(F(1, 2) < sum(radii) < F(k, k+1), "sum budget")
            check(not feasible(speeds, radii, [0]*k), "two-speed obstruction")
        radii = [F(1, 4)] + [F(1, 4*(k-1))]*(k-1)
        check(feasible(speeds, radii, [F(i, 7) for i in speeds]), "endpoint")
    check(feasible((1, 3), [F(1, 2)]*2, [0, 0]), "unshifted")
    check(not feasible((1, 3), [F(1, 2)]*2, [0, F(1, 2)]), "shifted")


def oracle_screen():
    here = Path(__file__).resolve().parent
    for base in (here.parent.parent, here.parent / "native"):
        if (base / "oracle.py").is_file():
            sys.path.insert(0, str(base))
            break
    else:
        print("Standalone replay without repository oracle")
        return
    import oracle
    oracle.verify_f_kill_mass()
    oracle.verify_g2_barrier_exact()
    oracle.verify_239_240_exact()
    for speeds, _ in oracle.CANONICAL_SETS.values():
        k = len(speeds)
        check(feasible(speeds, [F(1, k+1)]*k, [0]*k), "canonical endpoint")
        check(bool(oracle.find_small_odd_relations(speeds)) ==
              (not all(v % 2 for v in speeds)), "canonical length three")
    speeds = (1, 3, 4, 7)
    check(oracle.exact_L(speeds)[0] == F(1, 5), "coprime example")
    # A proper four-color cycle does not guarantee a linear witness on its grid.
    period, colors = oracle.greedy_periodic_coloring(speeds)
    check(period == 8 and len(set(colors)) == 4, "greedy coloring")
    check(all(any(5*min(a*v % period, -a*v % period) < period for v in speeds)
              for a in range(period)), "period obstruction")
    print("Oracle and cyclic coloring screen passed")


def coefficients(D):
    H = sum(F(1, j) for j in range(1, D+1))
    a = {j: F(-1, 2*abs(j)*H) if j else F(1) for j in range(-D, D+1)}
    Z = sum(x*x for x in a.values())
    check(sum(a.values()) == 0 and sum(map(abs, a.values())) == 2, "factor")
    check(sum(abs(j)*x*x for j, x in a.items()) == F(1, 2*H), "first moment")
    check(sum(j*j*x*x for j, x in a.items()) == F(D, 2*H*H), "second moment")
    for t in range(1, 2*D+1):
        overlap = sum(abs(x*a.get(j-t, 0)) for j, x in a.items())
        check(overlap*H <= 2*Z, "displaced absolute overlap")
    return a, H, Z


def certificate():
    m, D, B, M, r = 226, 8, 51, 12, F(1, 227)
    a, H, Z = coefficients(D)
    check((H, Z) == (F(761, 280), F(11501927, 10424178)), "normalization")
    degree = 2*B + M-1
    check(degree == 113 and degree < (m+2)//2, "Wave 20B target")
    G = B - F(m, 2*H*Z)
    C = F(D + 10*B*r*r*D*(D+1), H)
    q = 1 - 4*(M*M-1)*r*r
    check(6*sum((i-j)**2 for i in range(M) for j in range(M)) ==
          M*M*(M*M-1), "kernel moment")
    check(min(q, G) > 0 and m*C*C < M*q*Z*G*G, "sufficient inequality")

    # Independently integrate every term of P by convolving squared weights.
    # Discarded shells have zero taper for all the amplitudes in the test.
    den = lcm(*(x.denominator for x in a.values()))
    weights = [int(den*a[j])**2 * (2 if j else 1) for j in range(D+1)]
    check(sum(weights) == den*den*Z, "integer scaling")
    shells = [1] + [0]*(B-1)
    for size in range(1, m+1):
        shells = [sum(w*shells[s-j] for j, w in enumerate(weights) if j <= s)
                  for s in range(B)]
        if size == m-1:
            rem = shells
    norm = F(sum(w*(B-s)**2 for s, w in enumerate(shells)), den**(2*m))
    cost = F(0)
    for j in range(1, D+1):
        U = sum(w*max(B-s-j, 0)**2 for s, w in enumerate(rem))
        V = sum(w*min(j, B-s)**2 for s, w in enumerate(rem))
        cost += -2*a[j]*(F(V, j) + F(20*j*j*r*r*U, B))
    R = F(C*cost, den**(2*(m-1)))
    check(norm >= Z**m*G*G and R <= C*C*Z**(m-1), "Parseval bounds")
    check(norm*M*q > m*R, "independent polynomial mean")
    print("Positive mean at m=226, degree <=113, radius 1/227")


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def gap(x, y):
    return sum(abs(a-b) for a, b in zip(x, y))


def matching():
    D, B = 2, 3
    a, _, Z = coefficients(D)
    points = {x: prod(a[j] for j in x) for x in product(a, repeat=3)
              if sum(map(abs, x)) <= B}
    for v, lam in [((1, 8, 64), 9), ((2, 9, 40), 7), ((9, 11, 37), 8)]:
        check(min(sum(map(abs, b)) for b in product(range(-lam, lam+1), repeat=3)
                  if any(b) and dot(v, b) == 0) == lam > 2*B, "first minimum")
        freq = {dot(v, x): x for x in points}
        check(len(freq) == len(points), "injective orbit frequencies")
        multi = 0
        for q in range(1, 100):
            groups = {}
            for f, x in freq.items():
                if f-q in freq:
                    y = freq[f-q]
                    b = tuple(i-j for i, j in zip(x, y))
                    groups.setdefault(b, []).append((x, y))
            if len(groups) < 2:
                continue
            multi += 1
            for g, h in combinations(groups.values(), 2):
                check(all(gap(x, z) >= lam-2*B for x, _ in g for z, _ in h),
                      "separated displacement classes")
            largest = max(groups, key=lambda b: sum(points[x]**2 for x, _ in groups[b]))
            rest = [pair for b, g in groups.items() if b != largest for pair in g]
            check(sum(abs(points[x]*points[y]) for x, y in rest)**2 <=
                  Z**3 * sum(points[x]**2 for x, _ in rest), "residual matching")
            overlap = prod(sum(abs(t*a.get(j-l, 0)) for j, t in a.items())
                           for l in largest)
            check(sum(abs(points[x]*points[y]) for x, y in groups[largest]) <=
                  overlap, "dominant displacement")
        check(multi > 0, "multiple displacements actually tested")
    print("Matching, separation and Fourier overlap checks passed")


if __name__ == "__main__":
    weighted()
    oracle_screen()
    certificate()
    matching()
    print("Wave 60E exact checks passed")
