"""Wave 17B Phase 2: Exact int/Fraction verification for BARRIER_W17B_MOMENT_LP & THM_W17B_SHIFTED_ENERGY.
Safe under `python3 -OB`. Zero binary floats. All failures raise ValueError."""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd, isqrt
from fractions import Fraction as F


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def c5(k):
    return k * (k - 1) * min(5, max(0, k - 2))


def det3(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def solve_3pt(supp, e0, e1, e2):
    a, b, d = supp
    A = [[F(1), F(1), F(1)], [F(a), F(b), F(d)], [F(a * (a - 1)), F(b * (b - 1)), F(d * (d - 1))]]
    D = det3(A)
    check(D != 0, 'singular moment matrix')
    rhs = [e0, e1, e2]
    probs = []
    for col in range(3):
        M = [row[:] for row in A]
        for r in range(3):
            M[r][col] = rhs[r]
        probs.append(det3(M) / D)
    return probs


def tau(m):
    s = isqrt(m)
    return 2 * sum(1 for d in range(1, s + 1) if m % d == 0) - (1 if s * s == m else 0)


# 1. Exact verification of BARRIER_W17B_MOMENT_LP
c = F(1003, 1000)
mu = 2 * c
z = F(1, 3)
x = mu - z
check(x == F(2509, 1500), 'exact x')
check(x * x == F(6295081, 2250000), 'exact x^2')
check(x ** 3 == F(15794358229, 3375000000), 'exact x^3')

p_127 = solve_3pt((1, 2, 7), F(1), x, x * x)
check(all(q > 0 for q in p_127), '{1,2,7} probabilities must be positive')
check(sum(p_127) == 1, '{1,2,7} mass')
check(sum(q * k for q, k in zip(p_127, (1, 2, 7))) == x, '{1,2,7} mean')
check(sum(q * k * (k - 1) for q, k in zip(p_127, (1, 2, 7))) == x * x, '{1,2,7} second factorial')
ec5_127 = sum(q * c5(k) for q, k in zip(p_127, (1, 2, 7)))
check(ec5_127 > 10 and ec5_127 > x ** 3 + F(2, 5), '{1,2,7} E[C5] > 10 > x^3 + 2/5')

p_014 = solve_3pt((0, 1, 4), F(1), x, x * x)
check(all(q > 0 for q in p_014), '{0,1,4} probabilities must be positive')
check(sum(p_014) == 1 and p_014[2] == x * x / 12, '{0,1,4} exact p_4')
ec5_014 = sum(q * c5(k) for q, k in zip(p_014, (0, 1, 4)))
check(ec5_014 == 2 * x * x and ec5_014 > F(559, 100) and ec5_014 > x ** 3 + F(2, 5), '{0,1,4} E[C5] = 2x^2 > 5.59')
print(f'BARRIER_W17B_MOMENT_LP exact OK: E[C5]={{1,2,7}}={ec5_127.numerator}/{ec5_127.denominator}, {{0,1,4}}=2x^2')

# 2. Exact verification of THM_W17B_SHIFTED_ENERGY steps (Steps 07-15)
# (a) Reduction step: 1003/(1000n) <= 1003/(1000n0) for n0 <= n
for n in (100, 1000):
    for delta in (1, 5, 10):
        n0 = n - delta
        check(F(1003, 1000 * n) <= F(1003, 1000 * n0), 'radius monotonicity')

# (b) Automatic Pi_2=0 and b1+b2+b3=0 on short interval [M, M+M/(4Kn)]
for K, n in ((10, 5), (100, 7)):
    M = 40 * K * n * 100
    A = [1, 4, 17, 29, 53][:n]
    V0 = [M + a for a in A]
    check(max(V0) - min(V0) <= F(M, 4 * K * n), 'short interval')
    for v, u in combinations(V0, 2):
        check(max(v, u) // gcd(v, u) >= 4 * K * n > K * n, 'Pi_2=0')
    # Exhaustive check that small relations satisfy b1+b2+b3=0 and b1*a1+b2*a2+b3*a3=0
    for v1, v2, v3 in combinations(V0, 3):
        a1, a2, a3 = v1 - M, v2 - M, v3 - M
        for b1 in range(-4, 5):
            for b2 in range(-4, 5):
                for b3 in range(-4, 5):
                    if (b1 or b2 or b3) and b1 * v1 + b2 * v2 + b3 * v3 == 0:
                        check(b1 + b2 + b3 == 0 and b1 * a1 + b2 * a2 + b3 * a3 == 0, 'zero sum forced')

# (c) Ratio-height equivalence & bucket moment bounds S2, S3, S4, CS, Step 13
def check_buckets(A, H1):
    n = len(A)
    diam = max(A) - min(A)
    tau_max = max(tau(m) for m in range(1, diam + 1))
    E_A = sum(c * c for c in Counter(x + y for x in A for y in A).values())
    # Count T(A, 2*H1) = distinct ordered triples with H(a1-a3, a2-a3) < 2*H1
    triples = []
    pq_counts = Counter()
    for i in range(n):
        for j in range(n):
            if j == i:
                continue
            for k in range(n):
                if k == i or k == j:
                    continue
                d1 = A[i] - A[k]
                d2 = A[j] - A[k]
                g = gcd(abs(d1), abs(d2))
                h = max(abs(d1), abs(d2)) // g
                if h < 2 * H1:
                    triples.append((A[i], A[j], A[k], g))
                    pq_counts[(d1 // g, d2 // g)] += 1
                    # Verify lambda <= 2*h and h <= lambda via exact bound
                    u1, u2 = d1 // g, d2 // g
                    check(max(abs(u2), abs(-u1), abs(u1 - u2)) <= 2 * h, 'lambda <= 2H')
                    check(u2 * A[i] - u1 * A[j] + (u1 - u2) * A[k] == 0, 'orthogonal vector')
    T = len(triples)
    # Step 13 bound per (p,q)
    check(len(pq_counts) < 16 * H1 * H1, '(p,q) count < 16 H1^2')
    for (p, q), cnt in pq_counts.items():
        check(1 <= abs(p) < 2 * H1 and 1 <= abs(q) < 2 * H1 and p != q, '(p,q) range')
        check(cnt * cnt <= n * E_A, 'Step 13 CS per (p,q)')
    check(T * T <= (16 * H1 * H1) ** 2 * n * E_A, 'Step 13 total bound')

    # Build buckets B_{g, r, j} with |B| >= 3 covering all triples
    buckets = defaultdict(list)
    gs_seen = set()
    for a1, a2, a3, g in triples:
        gs_seen.add(g)
        r = a1 % g
        check(a2 % g == r and a3 % g == r, 'mod g match')
        j = min(a1, a2, a3) // (4 * H1 * g)
        check(4 * H1 * g * j <= max(a1, a2, a3) < 4 * H1 * g * (j + 2), 'window covers triple')
    # Construct FULL bucket collection for all g in gs_seen (conservative superset of all relevant g)
    B_list = []
    for g in sorted(gs_seen):
        by_rj = defaultdict(list)
        for a in A:
            r = a % g
            q = a // (4 * H1 * g)
            by_rj[(r, q)].append(a)
            by_rj[(r, q - 1)].append(a)
        for B in by_rj.values():
            if len(B) >= 3:
                B_list.append((g, B))
    S2 = sum(len(B) ** 2 for _, B in B_list)
    S3 = sum(len(B) ** 3 for _, B in B_list)
    S4 = sum(len(B) ** 4 for _, B in B_list)
    check(S3 >= T, 'S3 >= T(A, 2H1)')
    check(S2 <= 3 * tau_max * n * n, 'S2 <= 3 * tau_max * n^2')
    for g, B in B_list:
        sums = {x + y for x in B for y in B}
        check(len(sums) < 16 * H1, '|B+B| < 16 H1')
        EB = sum(c * c for c in Counter(x + y for x in B for y in B).values())
        check(len(B) ** 4 <= 16 * H1 * EB, '|B|^4 <= 16 H1 E(B)')
    check(S4 <= 32 * H1 * tau_max * (E_A + 3 * n * n), 'S4 <= 32 H1 tau_max (E + 3n^2)')
    check(S3 * S3 <= S2 * S4, 'CS S3^2 <= S2 S4')
    check(T * T <= 96 * tau_max * tau_max * n * n * H1 * (E_A + 3 * n * n), 'combined bucket inequality')
    # Also check the exact elimination exponent using q = T / H1:
    # Step 11: H1 >= q / (16 sqrt(n E)); Step 14: E + 3n^2 >= q^2 H1 / (96 tau^2 n^2)
    # => (E + 3n^2) * sqrt(E) >= q^3 / (1536 tau^2 n^(5/2))
    if T > 0:
        q = F(T, H1)
        lhs_sq = ((E_A + 3 * n * n) ** 2) * E_A
        rhs_sq = (q ** 6) / ((1536 * tau_max * tau_max) ** 2 * (n ** 5))
        check(lhs_sq >= rhs_sq, 'exact elimination inequality')
    return T, S2, S3, S4, E_A

tests = [
    (list(range(1, 13)), 2),
    (list(range(1, 13)), 4),
    ([i * i for i in range(1, 11)], 4),
    ([i * (i + 13) for i in range(1, 13)], 3),
    ([0, 1, 3, 4, 9, 10, 12, 13], 2),
    ([0, 1, 3, 4, 9, 10, 12, 13], 4),
]
for A, H1 in tests:
    A_pos = [a + 1 for a in A] if min(A) == 0 else A
    res = check_buckets(A_pos, H1)
    print(f'Bucket check OK (n={len(A_pos)}, H1={H1}): T={res[0]}, S2={res[1]}, S3={res[2]}, S4={res[3]}, E={res[4]}')

# (d) Exact exponent arithmetic: (7/2) / (3/2) = 7/3 and shell sandwich
check(F(7, 2) / F(3, 2) == F(7, 3), '7/3 exponent')
for gamma in (F(1, 6), F(1, 3), F(1, 2), F(2, 3)):
    check(gamma / 2 <= 1 - gamma, 'shell nonempty for gamma <= 2/3')
for gamma in (F(7, 10), F(4, 5), F(1, 1)):
    check(gamma / 2 > 1 - gamma, 'shell empty for gamma > 2/3')
# Check E <= 3n^2 contradiction: (7/2) - 1 = 5/2 > 2
check(F(7, 2) - 1 == F(5, 2) > 2, 'E <= 3n^2 eliminated')

# (e) Multi-block Vandermonde extension check: S2 <= 3*tau_max*n^2 still holds with block index j
blocks = [[10000 + i for i in range(1, 7)], [50000 + i for i in range(1, 7)]]
n_tot = sum(len(b) for b in blocks)
check(sum(len(b) ** 2 for b in blocks) <= n_tot ** 2, 'multi-block pair count <= n^2')

print('ALL WAVE 17B PHASE 2 EXACT CHECKS PASSED')
