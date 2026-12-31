"""Phase 8. Exact checks of the degree selector and common-midpoint comparison."""
from collections import Counter
from fractions import Fraction as F
from itertools import accumulate, combinations
from math import lcm
from pathlib import Path
import sys

for parent in Path(__file__).resolve().parents:
    root = next((q for q in (parent, parent / "base")
                 if (q / "native" / "oracle.py").is_file()), None)
    if root is not None:
        sys.path.insert(0, str(root))
        break
from native.oracle import CANONICAL_SETS, exact_L, exact_p_N


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def energy(S):
    return sum(c*c for c in Counter(a-b for a in S for b in S).values())


def ranks(V, N):
    m = len(V)
    check(0 < m <= N and len(set(V)) == m and min(V) > 0, "domain")
    f = Counter(a+b for a in V for b in V)
    d = {v: sum(f[v+a] for a in V) for v in V}  # units of 1/N^2
    check(sum(d.values()) == energy(V) <= N**3, "ordered energy")
    ranked = sorted(V, key=lambda v: (d[v], v))
    star = sorted(list(d.values()) + [0]*(N-m), reverse=True)[N//2]
    for q in set(d.values()) | {1, star+1}:
        check((star >= q) == (2*sum(d[v] >= q for v in V) > N), "padding")
    return ranked, d, star


def selector(V, N):
    order, d, star = ranks(V, N)
    check(order == ranks(V[::-1], N)[0], "tie order")
    for i, v in enumerate(order, 1):
        S = order[:i]
        e = energy(S)
        mixed = sum(d[w] for w in S)
        check(e <= mixed <= i*d[v], "prefix energy")
        check(mixed**4 <= e * sum(d.values())**3, "mixed bound")
        check(i**4 <= e*len({a+b for a in S for b in S}), "sumset")
        check(2*i <= N or star <= d[v], "strict majority")


def marks(S, N):
    # The positive-part sum is the maximum over initial speed segments.
    check(N >= 5 and N < 2*len(S) <= 2*N, "majority domain")
    x = max(F(5*i - N - 3*len(S), 5*s)
            for i, s in enumerate(accumulate(sorted(S)), 1))
    b = {v: max(0, 1-x*v) for v in S}
    r = F(2, N)*sum(b.values())
    check(x > 0 and sum(min(x*v, 1) for v in S) == F(2*len(S)-N, 5), "root")
    check(r == F(2*N + 6*len(S), 5*N), "raw benchmark")
    return x, b, r


def widths(U, W, N, left, right):
    x, b, r = left
    y, c, s = right
    e = len(U ^ W)
    d = [b[v]-c[v] for v in U & W]
    check(all(z*(y-x) >= 0 for z in d) and abs(sum(d)) == sum(map(abs, d)), "sign")
    outer = sum(b[v] for v in U-W) - sum(c[v] for v in W-U)
    check(sum(d) + outer == F(3*(len(U)-len(W)), 5), "signed change")
    norm = sum(abs(b.get(v, 0)-c.get(v, 0)) for v in U | W)
    check(5*abs(sum(d)) <= 3*e and norm <= 2*e, "total change")
    check(N*abs(r**3-s**3) <= 10*e, "cube")
    return norm


def tall():
    for N in (20, 21, 60, 61, 100, 101):
        h = N//2
        V = tuple(range(1, h+1)) + tuple((3**i) << (N*N) for i in range(h))
        order, d, star = ranks(V, N)
        small = frozenset(order[:h])
        check(star == 4*h-1 and min(small) > N, "small padded median")
        check(8*d[order[h]] >= (2*h)**2, "first strict majority hits the progression")
        check(all(d[v] >= 1 for v in V), "tiny moving threshold includes all")
        U = small | {1}
        W = small | {h}
        widths(U, W, N, marks(U, N), marks(W, N))
        first = F(d[order[h]], N*N)
        median = F(star, N*N)
        filler = tuple(3**i for i in range(N))
        order, d, star = ranks(filler, N)
        check(tuple(order) == filler and set(d.values()) == {2*N-1}, "all tied")
        check(energy(filler) == 2*N*N-N, "subsequence extension")
        print("tall", N, "m", len(V), "bits", max(V).bit_length(),
              "median", median, "majority max", first)


def fall(z):
    return z*(z-1)*(z-2)


def cells(V, N, K=4):
    """Integrate on a common integer endpoint grid without scanning its ticks."""
    order, d, _ = ranks(V, N)
    S = frozenset(V)
    prefixes = [frozenset(order[:l]) for l in range(N//2+1, len(V)+1)]
    reverse = sorted(V, key=lambda v: (d[v], -v))
    changes = [frozenset(reverse[:len(U)]) for U in prefixes]
    tests = list(dict.fromkeys(prefixes + changes + [S-{v} for v in V if 2*(len(V)-1) > N]))
    params = {U: marks(U, N) for U in tests}
    P = N*lcm(*V, *(x.denominator for x, b, r in params.values()))
    shift = {U: (params[U][0]*P)//N for U in tests}
    check(all(h*N == params[U][0]*P for U, h in shift.items()), "grid integrality")
    edges = {0, P}
    for v in V:
        R = P//(N*v)
        offsets = {-R, R}
        for U, h in shift.items():
            offsets.update((h-R, h+R))  # full count at shifted start
            if v in U and R > h:
                offsets.update((R-h, h-R))
        edges.update((j*(P//v)+s) % P for j in range(v) for s in offsets)

    # u has denominator 2P. Nearest numerator k may lift through 0 or 1.
    def raw(u):
        hits = {}
        for v in V:
            k = (v*u+P)//(2*P)
            error = v*u-2*P*k
            if N*abs(error) < 2*P:
                hits[v] = ((k*(P//v)) % P, error)
        return hits

    sums = {U: [0]*6 for U in tests}
    pairs = list(combinations(tests, 2))
    drift = {pair: [0, 0] for pair in pairs}
    gaps = 0
    edges = sorted(edges)
    for a, b in zip(edges, edges[1:]):
        u, size = a+b, b-a
        full = raw(u)
        owners = {full[v][0]: v for v in sorted(full, reverse=True)}
        D = len(owners)
        gaps += size*(D == 0)
        counts = {}
        for U, h in shift.items():
            direct = {v for v in U & full.keys()
                      if N*abs(full[v][1]) < 2*P*params[U][1][v]}
            lifted = {v for v in U & full.keys()
                      if N*max(abs(full[v][1]+s*2*h*v) for s in (-1, 1)) < 2*P}
            check(direct == lifted, "same numerator, opposite shifts")
            z = sum(owners[full[v][0]] == v for v in direct)
            w = len({full[v][0] for v in direct})
            internal = len({full[v][0] for v in U & full.keys()})
            start = len({c for c, err in raw(u-2*h).values()})
            check(z <= w <= internal <= D and (U != S or (z, D) == (w, internal)), "election")
            counts[U] = (z, w)
            vals = (fall(z)*(D <= K), fall(w)*(D <= K), fall(w)*(internal <= K),
                    fall(z)*(start <= K), fall(z), z)
            for i, val in enumerate(vals):
                sums[U][i] += size*val
        for pair in pairs:
            U, W = pair
            for i in (0, 1):
                drift[pair][i] += size*abs(counts[U][i]-counts[W][i])
    check(F(gaps, P) == exact_p_N(V, N), "oracle miss")
    scores = {U: tuple(F(t, P) for t in vals) for U, vals in sums.items()}
    wins = {v: F(sum(all(j*w % v for w in V if w < v) for j in range(v)), v) for v in V}
    for U, (B, C, T, start, uncut, mean) in scores.items():
        check(mean == F(2, N)*sum(wins[v]*params[U][1][v] for v in U), "original mean")
        check(B <= C <= T and B <= uncut and mean <= params[U][2], "moment comparison")
    for U, W in pairs:
        norm = widths(U, W, N, params[U], params[W])
        for i in (0, 1):
            cost = F(drift[U, W][i], P)
            left = scores[U][i]-params[U][2]**3
            right = scores[W][i]-params[W][2]**3
            check(N*cost <= 2*norm, "coupled counts")
            check(abs(scores[U][i]-scores[W][i]) <= 3*K*K*cost, "common cutoff")
            check(N*abs(left-right) <= (12*K*K+10)*len(U ^ W), "score stability")
    return scores, prefixes, len(edges)-1, len(pairs)


def rounding():
    # Stress only the algebra for mock inputs, without claiming a universal K.
    for K in (4, 51):
        M = 12*K*K+10
        eta = F(1, 2000*M)
        J = 2*eta.denominator+1
        for gamma in (F(3, 5), F(1)):
            lo, hi = gamma-2*eta, gamma-eta
            j = (J*lo)//1+1
            check(F(1, 2)+eta < lo < F(j, J) < hi, "interior mesh")
            for N in (10**12, 10**12+1, (1 << 512)+37):
                first, last, m = (N*t//1 for t in (lo, hi, gamma))
                check(2*first > N and first <= N*j//J <= last < m, "floored ranks")
                check(F(3, 200)-F(M*(m-first), N) > F(13, 1000), "strict lower margin")


def main():
    for V, N in CANONICAL_SETS.values():
        selector(V, N)
    trials = 0
    for N in range(5, 9):
        for m in range(1, N+1):
            for V in combinations((1, 2, 3, 5, 8, 13, 21, 34), m):
                selector(V, N)
                trials += 1
    print("selector canonical", len(CANONICAL_SETS), "additional", trials)
    tall()
    rounding()
    equality = (1, 3, 4, 7)
    check(exact_L(equality)[0] == F(1, 5) and exact_p_N(equality, 5) == 0, "strict endpoint")
    check(exact_p_N(tuple(range(1, 212)), 400) > F(1, 10**14), "gain equality in size")
    print("strict equality, size threshold and rank arithmetic passed")
    hostile = (23, 24, 25, 26, 28, 29, 30)
    base = (1, 2, 3, 4, 5)
    check([max(V)*marks(V, 6)[0] for V in (base+(j,) for j in (74, 75, 76))]
          == [F(444, 445), F(1), F(76, 75)], "both sides of saturation")
    V = base+(76,)
    check(marks(base, 6)[0] > marks(V, 6)[0] > marks(V[1:], 6)[0], "opposite root motions")
    print("root motions both signs and kink 444/445 1 76/75")
    total = pairs = 0
    for V, N in [(equality, 5), (hostile, 7), (base+(75,), 6), (base+(76,), 6)]:
        scores, prefixes, count, pair_count = cells(V, N)
        total += count
        pairs += pair_count
        if V == hostile:
            U = prefixes[-2]
            B, C, T, start, uncut, mean = scores[U]
            check(U == frozenset(V)-{25} and B < C < T and start != B < uncut, "hostile gates")
            print("N 7 K 4 V", V, "prefix", tuple(sorted(U)))
            print("B", B, "reelect", C, "T", T, "at start", start, "uncut", uncut, "mean", mean)
            first, other = prefixes[0], frozenset((23, 28, 29, 30))
            check(first == frozenset((23, 24, 29, 30)) and scores[first][0] != scores[other][0],
                  "speed direction breaks a degree tie")
            print("length 4 tie ascending vs descending", scores[first][0], scores[other][0])
    print("common cells", total, "pairs", pairs, "PASS")


if __name__ == "__main__":
    main()
