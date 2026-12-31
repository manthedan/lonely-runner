"""Oracle and finite distance checks for the hypotheses and every trial geometry."""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def require(ok, *data):
    if not ok:
        raise ValueError(data)


def margin(n, a, q, v):
    return n * min((a*v) % q, (-a*v) % q) - q


def misses(V, n):
    counts = [0] * 4
    for q in range(1, 3*n):
        for a in range(q):
            if gcd(a, q) != 1:
                continue
            nearest = min(margin(n, a, q, v) for v in V)
            if q not in (n, 2*n):
                counts[0] += nearest > 0
            if q <= 2*n:
                counts[1] += nearest >= 0
            if q <= n:
                for idx, j in [(2, 1), (3, 3)]:
                    counts[idx] += all(margin(n, a*j*n+1, q*j*n, v) >= 0 for v in V)
    require(counts[0] == sum(oracle.exact_K_at_M(V, n, q)
                             for q in range(1, 3*n) if q % n), n, V, counts)
    return tuple(counts)


def examples():
    require(oracle.verify_f_kill_mass() and oracle.verify_g2_barrier_exact())
    require(oracle.verify_239_240_exact())
    oracle.verify_wave10_examples()
    charges = oracle.unit_charges()
    require(charges == (97, 25, 7376, 83))
    print("EX_F_KILL, G2, 239/240, two-sided examples and near-unit charges", *charges)
    cases = [(name, V, n) for name, (V, n) in oracle.CANONICAL_SETS.items()]
    cases += [("EX_COPRIME_1347", [1, 3, 4, 7], 5),
              ("n22", [1, 4, 5, 6, 7, 16, 25, 29, *range(34, 48)], 22),
              ("sprint4", sorted(set(range(1, 74)) - {70, 72} | {140, 144}), 74)]
    cases += [("3m", [*range(1, m), *range(4*m + 1, 6*m + 1)], 3*m)
              for m in range(1, 5)]
    cases += [("height-boundary", list(range(3, 3*n, 3)), n)
              for n in (9, 16, 23, 30)]
    print("control n size within-height ordinary P S1 S3 p-positive")
    for name, V, n in cases:
        fits = max(V) <= 9*n//4
        require(0 < min(V) and len(V) == len(set(V)) <= n)
        counts = misses(V, n)
        mass = oracle.exact_p_N(V, n)
        if name in ("EX_CONSEC_12", "EX_DOUBLES_12"):
            require(fits and counts == (0, 0, 0, 0) and mass == 0)
        if name == "EX_COPRIME_1347":
            require(oracle.exact_L(V)[0] == F(1, 5))
        if name == "n22":
            require(fits and counts == (4, 0, 0, 0) and mass > 0)
        if name == "3m":
            require(fits and counts[1:3] == (0, 0) and counts[3] > 0)
        if name == "sprint4":
            require(fits and counts == (0, 36, 36, 0) and mass == 0)
            require(oracle.exact_L(V)[0] == F(1, n))
        if name == "height-boundary":
            require(max(V) == 3*n - 3 and counts[0] == mass == 0)
            require(counts[1] <= 3*n and counts[2] <= 3*n and counts[3] <= n)
            for g in (1, 2):
                require(len(set(V).intersection(range(g, g*n + 1, g))) == n//3)
        print(name, n, len(V), int(fits), *counts, int(mass > 0))


def finite_rows(divisor):
    counts = Counter()
    # For s=1/divisor the upper height is (3-3s/4)n. Always test actual labels.
    sizes = (*range(10, 51), 101, 127, 151, 200, 217, 281)
    for n in (sizes if divisor == 1 else (109 * divisor,)):
        H = (12 * divisor - 3) * n // (4 * divisor)

        def band(lo, hi, center=100):
            scale = 100 * divisor
            offset = center * (divisor - 1)
            return range((lo + offset)*n//scale + 1,
                         ((hi + offset)*n + scale - 1)//scale)

        def row(a, q, expected, name):
            hits, ties = set(), set()
            for v in range(1, H + 1):
                gap = margin(n, a, q, v)
                if n == 17:
                    require(gap == oracle.dist_to_int(F(a*v, q))*q*n - q)
                if gap < 0:
                    hits.add(v)
                if gap == 0:
                    ties.add(v)
            require(hits == expected, n, a, q, name, hits, expected)
            require(ties == ({3 * min(expected)} if name == "S3" else set()),
                    n, a, q, name, ties)
            counts[name] += 1

        def triple(x, z, name):
            if gcd(x, z) != 1:
                return
            q = x + z
            a = pow(x, -1, q)
            require(n < q < 2*n and q + min(x, z) > H)
            require(gcd(a, q) == 1 and pow(a, -1, q) == x)
            row(a, q, {x, z, q}, name)

        for x in range(n//(8*divisor) + 1, (n + 4*divisor - 1)//(4*divisor)):
            require(n < 8*divisor*x < 2*n)
            for a in range(x):
                if gcd(a, x) == 1:
                    row(3*n*a + 1, 3*n*x, {x, 2*x}, "S3")
            for q in range(H + 2*x + 1, 3*n):
                if gcd(x, q) == 1:
                    row(pow(x, -1, q), q, {x, 2*x}, "lower")
        U = [u for u in band(100, 101) if u % 2]
        Q = band(185, 198, 200)
        for y in band(85, 97):
            for a in (range(y) if divisor == 1 else (1, y-1)):
                if gcd(a, y) == 1:
                    row(a, y, {y, 2*y}, "upper")
            for x in band(80, 84):
                if (y + x) % 2:
                    triple(y, x, "YX")
            for u in U:
                require(0 < 2*y - u < n and y + u in Q)
                triple(y, u, "B")
                triple(u, 2*y - u, "A")
        for q in Q:
            if q % 2:
                for x in band(80, 84):
                    if x % 2 == 0:
                        require(n < q - x < 2*n)
                        triple(x, q - x, "QX")
        for u in U:
            for v in band(75, 85):
                if v % 2:
                    require((u + v)//2 in band(85, 97))
                    triple(u, v, "sum")
    order = ("upper", "lower", "S3", "YX", "A", "B", "QX", "sum")
    require(all(counts[k] > 0 for k in order))
    print("finite rows with all boundary contacts, s", F(1, divisor), sum(counts.values()))
    print(*order, *(counts[k] for k in order))


def run_controls():
    examples()
    for divisor in (1, 2, 4, 8):
        finite_rows(divisor)
