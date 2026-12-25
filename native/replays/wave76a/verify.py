"""Wave 76A. Exact ternary shell checks and exhaustive seven-speed lift tree."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError as exc:
    if exc.name != "oracle":
        raise
    sys.path.insert(0, str(Path(__file__).parents[2]))
    import oracle


def check(cond, *context):
    if not cond:
        raise AssertionError(context)


def clearance():
    samples = [
        ([1], F(1, 2)),
        ([1, 2], F(1, 3)),
        ([1, 3, 6], F(1, 3)),
        ([1, 3, 6, 12], F(1, 3)),
        ([1, 2, 3, 6, 12], F(3, 13)),
        ([1, 2, 3, 6, 12, 15], F(3, 13)),
        ([1, 2, 4, 3, 6, 12, 15], F(1, 6)),
        ([1, 2, 4, 3, 6, 12, 15, 21], F(1, 6)),
        ([1, 2, 4, 5, 3, 6, 12, 15, 21], F(3, 23)),
    ]
    for k, (speeds, expected) in enumerate(samples, 1):
        best, t = oracle.exact_L(speeds)
        check(best == expected == min(oracle.dist_to_int(t*v) for v in speeds), k)
        check((best > F(1, k+1)) == (k >= 3), k)
    witness = [1, 76, 25, 3, 12, 30, 48]
    check(oracle.exact_L(witness) == (F(22, 73), F(33, 73)), witness)
    for Q in (9, 27, 81, 243):
        misses = [a for a in range(Q) if a % 3 and
                  all(not hit(a*v, Q, 8) for v in witness)]
        check((not misses) if Q < 243 else (34 in misses), Q)
    for speeds in ([1, 2, 3, 6, 9, 18, 36, 45, 63],
                   [1, 2, 4, 5, 7, 8, 10, 11, 13] + [3*v for v in range(1, 15) if v % 3]):
        check(oracle.exact_L(speeds)[0] > F(1, len(speeds)+1), speeds)
    return len(samples)+3


def hit(a, Q, N):
    r = a % Q
    return N*r < Q or N*(Q-r) <= Q


def means():
    cases = 0
    for s in range(1, 6):
        B = 3**s
        shells = [3**i for i in range(s)]
        check(sum(shells) == (B-1)//2, B)
        for N in range(B+1, 3*B+1):
            mmax = (N-2)//2
            if N < 2*B:
                check(2*B*mmax < (B-1)*N, N)
            if N == 3*B:
                check(2*mmax < N and F(1, 2*B) < F(2, N), N)
            if 2*B <= N < 3*B:
                for m in range(B+1, mmax+1):
                    upper = F(m*B, N)-F(B-1, 2)
                    check(upper <= F(m+1-B, 2*m+2) < F(m-B, B), N, m)
            for d in range(s+5):
                q = 3**d
                cases += 1
                if N == 3*B:
                    Q = 3*q
                    count = sum(hit(a, Q, N) for a in range(Q) if a % 3)
                    check(F(count, 2*q) == (0 if q < B else
                          F(1, 2*B) if q == B else F(2, N)), B, q)
                    continue
                total = 0
                for l in shells:
                    Q = 3*q*l
                    h = Q//N - (l*q)//N
                    if Q <= 729:
                        check(2*h == sum(hit(a, Q, N) for a in range(Q) if a % 3),
                              Q, N)
                    total += h
                    if N >= 2*B:
                        if l*q < B:
                            check(h == 0, N, q, l)
                        else:
                            r = l*q//B
                            check(r <= Q//N <= (3*r-1)//2 and h <= r, N, q, l)
                            if r == 1:
                                check(h == 1, N, q, l)
                            if l == 1:
                                check(h+q//N >= r, N, q)
                                if N == 8 and r >= 3:
                                    check(h <= F(3*r, 4)+F(2, 3) < r, q)
                check(total == B*q//N-q//N and total*N < B*q, B, q, N)
    return cases


def conditional():
    # Work with one representative per sign pair. Count actual lifts first.
    tests = 0
    for B in (3, 9, 27):
        D = 3*B
        for N in range(2*B, D):
            for q in (3, 9, 27, 81, 243, 729):
                for u in (1, 2, 7, D+1):
                    old = [F(0)]*B
                    l = 1
                    while l < B:
                        Q = 3*l*q
                        counts = [0]*B
                        for a in range(1, max(Q, D), 3):
                            if hit(a*u, Q, N):
                                counts[(a % D)//3] += 1
                        signed = [0]*D
                        for z in range(-(Q//N), Q//N+1):
                            if z % 3:
                                signed[z % D] += 1
                        current = [F(l*c, max(1, Q//D)) for c in counts]
                        for i, value in enumerate(current):
                            check(value == F(B*signed[((3*i+1)*u) % D], q),
                                  N, q, l, u, i)
                            check(value >= old[i], N, q, l, u, i)
                            tests += 1
                        if Q == D:
                            check(current.count(l) == 1 and sum(current) == l, D, u)
                        old = current
                        l *= 3
    return tests


def covers():
    # Force genuine covers outside the majority budget, with coincident entries.
    tests = 0
    for s in (2, 3, 4):
        B = 3**s
        for N in (2*B, 2*B+1, 3*B-1):
            for copies in (1, 2, 4):
                rows = [(B, a) for a in range(1, 3*B, 3)] + [(3*B, 2)]
                for i in range(1, s):
                    rows.extend((B//3**i, a) for a in range(1, 3*B, 3))
                    rows.extend((B//3**i, 1+3*B*j) for j in range(1, copies))
                m = len(rows)
                excess = F(0)
                previous = [F(0)]*B
                for i in range(s):
                    l = 3**i
                    scaled = [F(0)]*B
                    entries = [0]*B
                    for q, u in rows:
                        Q = 3*l*q
                        for a in range(1, Q, 3):
                            if hit(a*u, Q, N):
                                j = (a % (3*B))//3
                                scaled[j] += F(B, q)
                                if Q == 3*B:
                                    entries[j] += 1
                    for c, old, n in zip(scaled, previous, entries):
                        check(c >= l, N, l, c)
                        if i:
                            check(c >= old+n*l and c-l >= n, N, l, n, c)
                            if n:
                                check(c-l >= (n-1)*l+l//3 >= n, N, l, n)
                    excess += F(sum(scaled), B)-l
                    previous = scaled
                toll = sum(F(q//N, q) for q, u in rows)
                check(F(m, B)-1 <= excess+toll < F(m*B, N)-F(B-1, 2), N, m)
                check(excess+toll == sum(F(B*q//N, q) for q, u in rows)-F(B-1, 2),
                      N, m)
                tests += 1
    return tests


def cyclic():
    tests = 0
    for j in range(2, 10):
        Q = 3**j
        M = Q//3
        r = M//3
        units = [pow(4, i, Q) for i in range(M)]
        check(set(units) == set(range(1, Q, 3)), Q)
        check(set(units[::r]) == {1, 1+M, 1+2*M}, Q)
        check(all(units[i] % M == units[i+r] % M == units[i+2*r] % M
                  for i in range(r)), Q)
        for N in range(6, min(Q, 300)):
            if Q % N:
                check(hit(1, Q, N) and not hit(1+M, Q, N), Q, N)
        # Direct cyclic convolution on all binary words for small groups.
        if M <= 9:
            for N in range(6, Q):
                if Q % N == 0:
                    continue
                A = [int(hit(a, Q, N)) for a in units]
                for bits in product((0, 1), repeat=M):
                    C = [sum(bits[i]*A[h-i] for i in range(M)) for h in range(M)]
                    check((C == C[r:]+C[:r]) == (bits == bits[r:]+bits[:r]), M, N)
                    tests += 1
    return tests


def seven():
    # Normalize one outsider to 1. Signs choose all unit parts 1 modulo 3.
    states = {((1, 4, 7), (1, 1, 1, 1))}
    counts = []
    for Q in (27, 81, 243):
        def mask(v):
            return sum(1 << i for i, a in enumerate(range(1, Q, 3))
                       if 8*min(a*v % Q, -a*v % Q) < Q)

        full = (1 << (Q//3))-1
        masks = {v: mask(v) for v in range(1, Q) if v % 9}
        children = set()
        for units, top in states:
            lifts = {tuple(sorted(w+j*(Q//9) for w, j in zip(top, digits)))
                     for digits in product(range(3), repeat=4)}
            for i, j in product(range(3), repeat=2):
                u = (1, units[1]+i*(Q//3), units[2]+j*(Q//3))
                base = masks[1] | masks[u[1]] | masks[u[2]]
                for w in lifts:
                    a, b, c, d = w
                    if base | masks[3*a] | masks[3*b] | masks[3*c] | masks[3*d] == full:
                        children.add((u, w))
        states = children
        counts.append(len(states))
    check(counts == [27, 99, 0], counts)
    return counts


if __name__ == "__main__":
    print("Oracle samples", clearance())
    print("Mean and rounding cases", means())
    print("Conditional cells", conditional())
    print("Covers", covers())
    print("Cyclic convolutions", cyclic())
    print("Seven-speed survivor counts", seven())
