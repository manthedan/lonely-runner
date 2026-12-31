"""Phase 7 bridge audit. Integers for each open time cell, Fraction for averages."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, factorial
from pathlib import Path
import sys

for p in Path(__file__).resolve().parents:
    for root in (p, p / "base"):
        if (root / "native" / "oracle.py").is_file():
            sys.path.insert(0, str(root))
            break
    else:
        continue
    break
from native import oracle


def check(test, where):
    if not test:
        raise ArithmeticError(where)


def participation(V, N):
    check(0 < len(set(V)) == len(V) <= N and min(V) >= 1, "input")
    diff = Counter(a - b for a in V for b in V)
    numer = {a: sum(diff[a - b] for b in V) for a in V}
    sums = Counter(a + b for a in V for b in V)
    check(all(numer[v] == sum(sums[v + w] for w in V) for v in V), "row identity")
    check(sum(numer.values()) == sum(k * k for k in sums.values()), "energy")
    desc = sorted(numer.values(), reverse=True) + [0] * (N - len(V))
    return numer, F(desc[N // 2], N * N)


def captured(V, N, g, R):
    return tuple(w for w in V if w <= R * N * g and g <= R * gcd(g, w))


def scores(V, N):
    counts = Counter(gcd(a, b) for a, b in combinations(V, 2))
    if len(V) * 2 <= N or not counts:
        return None, None, {}
    scores_by_g, by_pair = {}, []
    for g, mult in counts.items():
        values = sorted(max((w - 1) // (N * g) + 1, g // gcd(g, w)) for w in V)
        R = values[N // 2]
        S = captured(V, N, g, R)
        check(2 * len(S) > N >= 2 * len(captured(V, N, g, R - 1)), "strict rank")
        if R <= 128:
            D = lcm(*range(1, R + 1))
            h = g // gcd(g, D)
            check(all(w % h == 0 and w <= R * N * D * h for w in S), "denominators")
            check(D <= factorial(R), "length")
        scores_by_g[g] = R
        by_pair.extend([R] * mult)
    by_pair.sort()
    i = (len(by_pair) - 1) // 4
    check(4 * i < len(by_pair) <= 4 * (i + 1), "quartile")
    return by_pair[0], by_pair[i], scores_by_g


def marks(W, N):
    # Guess the number saturated, solve the linear equation, then verify it.
    target = F(2 * len(W) - N, 5)
    check(0 < target < len(W), "calibration range")
    order = sorted(W)
    roots = set()
    for j in range(1 + target.numerator // target.denominator):
        x = F(target - j, sum(order[:len(W) - j]))
        if sum(min(1, x * v) for v in W) == target:
            roots.add(x)
    check(len(roots) == 1, "unique scale")
    x = roots.pop()
    b = {v: max(0, 1 - v * x) for v in W}
    r = F(2 * sum(b.values()), N)
    check(r == 1 + F(3 * (2 * len(W) - N), 5 * N), "raw normalization")
    return x, b, r


def fall3(k):
    return k * (k - 1) * (k - 2)


def gates(V, W, N, K):
    # Full labels at midpoint and both ends. No pre-merging or re-election to find T.
    # P scales all breakpoints to integers. 2P scales open cell midpoints as well.
    x, b, r = marks(W, N)
    P = N * x.denominator * lcm(*V)
    s = x.numerator * (P // (N * x.denominator))
    check(F(s, P) == F(x, N), "half-shift")
    points = {0, P}
    for v in V:
        half = P // (v * N)
        for j in range(v):
            c = j * (P // v)
            for off in (0, s, -s):
                points.update(((c - half + off) % P, (c + half + off) % P))
    cells = sorted(points)
    total = Counter()
    for l, u in zip(cells, cells[1:]):
        midpoint = l + u
        full, internal, short, elected, start = set(), set(), set(), set(), set()
        for v in V:
            a = (v * midpoint + P) // (2 * P)
            m = (v * (midpoint - 2 * s) + P) // (2 * P)
            rad = 2 * (P // N)
            if abs(v * (midpoint - 2 * s) - 2 * P * m) < rad:
                start.add((m % v) * (P // v))
            err = v * midpoint - 2 * P * a
            if abs(err) >= rad:
                continue
            c = (a % v) * (P // v)
            full.add(c)
            if v not in W:
                continue
            internal.add(c)
            two_hits = abs(err - 2 * s * v) < rad and abs(err + 2 * s * v) < rad
            check(two_hits == (abs(err) < max(0, rad - 2 * s * v)), "same lift")
            if two_hits:
                short.add(c)
                if all(a * w % v for w in V if w < v):
                    elected.add(c)
        check(elected <= short <= internal <= full, "center inclusions")
        D, z, z2 = len(full), len(elected), len(short)
        B = fall3(z) if D <= K else 0
        re = fall3(z2) if D <= K else 0
        T = fall3(z2) if len(internal) <= K else 0
        check(0 <= B <= re <= T, "cellwise domination")
        for name, value in (("B", B), ("re", re), ("T", T),
                            ("start", fall3(z) if len(start) <= K else 0),
                            ("short", fall3(z) if z <= K else 0),
                            ("void", int(D == 0)), ("voidW", int(not internal)),
                            ("h", z), ("D", D), ("T3", fall3(z2) if len(internal) <= 3 else 0)):
            total[name] += (u - l) * value
    a = {key: F(value, P) for key, value in total.items()}
    check(a["void"] == oracle.exact_p_N(V, N), "V void")
    check(a["voidW"] == oracle.exact_p_N(W, N), "W void")
    check(a["D"] == F(2 * oracle.exact_k_eff(V), N), "distinct mean")
    check(a["h"] <= r and a["T3"] <= r * r, "benchmark")
    check(len(V) != len(W) or a["B"] == a["T"], "identity")
    return a, len(cells) - 1


def compare(V, N, K, subsets, counts, witness):
    rows = []
    d, _ = participation(V, N)
    order = tuple(sorted(V, key=lambda v: (d[v], v)))
    for W in sorted({tuple(sorted(w)) for w in subsets}, key=lambda w: (len(w), w)):
        a, cells = gates(V, W, N, K)
        x, b, r = marks(W, N)
        counts["cells"] += cells
        counts["lists"] += 1
        tests = {"owner": a["B"] < a["re"], "cut": a["re"] < a["T"],
                 "start": a["B"] != a["start"], "short": a["B"] != a["short"],
                 "saturation": min(b.values()) == 0, "h_loss": a["h"] < r,
                 "combined": a["B"] < a["re"] < a["T"] and a["B"] != a["start"]}
        tests["combined_prefix"] = tests["combined"] and set(order[:len(W)]) == set(W)
        for name, value in tests.items():
            counts[name] += int(value)
            if value and name in ("combined", "combined_prefix", "start", "cut"):
                record = (len(V), sum(V), V, W, N, K, a["B"], a["re"], a["T"], a["start"], a["short"], r, a["h"])
                if name not in witness or record < witness[name]:
                    witness[name] = record
        for W0, x0, b0, r0, a0 in rows:
            ell = len(set(W0) ^ set(W))
            cost = sum(abs(b0.get(v, 0) - b.get(v, 0)) for v in V)
            check(cost <= 2 * ell, "common calibration")
            check(abs(a["B"] - a0["B"]) <= F(6 * (K - 1) * (K - 2) * cost, N), "cubic")
            # Internal re-election still gives the same bound under the unchanged D_V cut.
            check(abs(a["re"] - a0["re"]) <= F(6 * (K - 1) * (K - 2) * cost, N), "internal cubic")
            check(abs(a["B"] - r**3 - a0["B"] + r0**3) <= F((12*K*K + 10)*ell, N), "A4")
            counts["comparisons"] += 1
            if set(W0) < set(W):
                counts["root_up"] += int(x > x0)
                counts["root_down"] += int(x < x0)
        rows.append((W, x, b, r, a))
    counts["internal_modulus"] += len(rows)*(len(rows)-1)//2


def at_races():
    counts, witness = Counter(), {}
    races = list(oracle.CANONICAL_SETS.values()) + [([1, 3, 4, 7], 5), ([18, 19, 20, 21, 23, 24, 25], 7)]
    races.extend((list(range(offset, offset+n)), n) for n in (6, 8, 11) for offset in (6, 10, 20))
    races.extend([(v, len(v)) for v in ([1, 2, 5, 8, 12, 17, 58, 151],
                   [1, 3, 5, 9, 11, 15, 17, 21], [1, 3, 6, 7, 8, 9, 11, 13, 14, 15],
                   [3, 4, 5, 6, 7, 8, 9, 10, 12, 14], [1, 2, 3, 4, 5, 6, 7, 401])])
    for labels, N in races:
        V = tuple(sorted(labels))
        d, med = participation(V, N)
        best, quarter, _ = scores(V, N)
        check(best <= quarter, "ordered ranks")
        if N < 5:
            continue
        order = tuple(sorted(V, key=lambda v: (d[v], v)))
        subsets = [order[:j] for j in {N // 2 + 1, len(V) - 1, len(V)} if j > N // 2]
        if len(V) <= 12:
            subsets.extend(tuple(v for v in V if v != w) for w in V)
        for K in (4, 6):
            compare(V, N, K, subsets, counts, witness)
    print("races", len(races), "including all canonical, midpoint only N>=5")
    print("gates", sorted(counts.items()))
    for key, data in sorted(witness.items()):
        print(key, "V W N K B reelect_at_DV T start_cut short_cut r h", *data[2:])
    check(all(counts[t] for t in ("owner", "cut", "start", "short", "saturation", "root_up", "root_down", "combined_prefix")), "stress coverage")


def height_races():
    check(scores((1, 2, 5), 6)[:2] == (None, None), "strict half")
    check(participation((1, 2, 5), 6)[1] == 0, "padding")
    for m in (6, 12, 18):
        N = 6 * m + 1
        Q = 2**(64 * N) * 35 + 1
        V = (1,) + tuple(Q * i for i in range(1, N))
        d, med = participation(V, N)
        low, q, tab = scores(V, N)
        check(low == q == 1 and tab[6*Q] == 3 and med > F(2, 5), "tall exact cover")
        check(oracle.exact_p_N(range(1, N), N) == 0, "period reduction")
        captured3 = tuple(v // Q for v in captured(V, N, 6 * Q, 3))
        check(captured3 == tuple(i for i in range(1, N) if gcd(i, 6) > 1), "minimum score")
        retained = oracle.exact_k_eff(captured3)
        miss = oracle.exact_p_N(captured3, N)
        check(retained <= F(26 * m, 9) and miss >= F(1, 27), "strict defect")
        check(len(captured(V, N, 6 * Q, 6)) == N - 1, "recovery")
        print("zero miss, N Qbits median min quartile score(6Q) captured_miss(R=3) miss(R=6)",
              N, Q.bit_length(), med, low, q, tab[6*Q], miss, 0)
    # A minimum-score pair can still need aperture expansion on an exact cover.
    for N in (24, 60, 96):
        Q = 2**(N*39)
        V = (Q // 2,) + tuple(Q*j for j in range(1, N))
        g = gcd(V[0], V[1])
        low, q, tab = scores(V, N)
        one = tuple(v // g for v in captured(V, N, g, 1))
        check(one == (1,) + tuple(range(2, N + 1, 2)), "minimum capture")
        p = oracle.exact_p_N(one, N)
        check(tab[g] == low == q == 1 and p >= F(1,3) - F(2,N), "minimum fails at one")
        check(captured(V, N, g, 2) == V and oracle.exact_p_N(range(1,N),N) == 0, "minimum recovery")
        print("minimum pair, N min quartile size miss(R=1) miss(R=2)", N, low, q, len(one), p, 0)
    # Pair from an outlier and the ladder. The two cleared steps have ratio 1:30.
    N = 61
    Q = 210 * (2**979 + 1)
    V = (Q // 5,) + tuple(Q * j for j in range(1, N))
    g = gcd(V[0], V[1])
    R = scores(V, N)[2][g]
    h = g // gcd(g, lcm(*range(1, R + 1)))
    cap = captured(V, N, g, R)
    overlap = len(set(cap) & set(V[1:]))
    check(R == 3 and h * 30 == Q and overlap == 36, "cross-pair")
    check(max(h, Q) * overlap <= gcd(h, Q) * R * factorial(R) * N, "common multiples")
    check(captured(V, N, g, 5) == V and oracle.exact_p_N(range(1,N),N) == 0, "cross recovery")
    print("outlier pair, N R ratio overlap aperture", N, R, F(h, Q), overlap, 5)
    for N in (12, 24, 48):
        t = N // 2
        A = N * factorial(N)
        G = tuple(range(1, t + 1)) + (N,)
        V = G + tuple(A**i for i in range(1, t))
        d, med = participation(V, N)
        low, q, _ = scores(V, N)
        check(low == 1 and med == F(2*N - 1, N*N), "one above half")
        check(captured(V, N, 1, N) == G, "slow growth")
        miss = oracle.exact_p_N(G, N) * F(N - 2, N)**(t - 1)
        check(miss > F(1, 36), "digit witness")
        print("without coverage, N maxbits median min quartile exact miss via digits",
              N, V[-1].bit_length(), med, low, q, miss)
        power = tuple(A**i for i in range(1, N + 1))
        e, star = participation(power, N)
        check(set(e.values()) == {2*N - 1}, "ties on powers")
        check(sum(e.values()) == 2*N*N - N, "filler")
        print("subsequence filler N maxbits all degrees", N, power[-1].bit_length(), star)
    for N in (8, 13, 19):
        V = tuple(N**3 + j for j in range(1, N + 1))
        d, med = participation(V, N)
        low, q, _ = scores(V, N)
        miss = oracle.exact_p_N(V, N)
        check(med >= F(1, 2) and low > N and miss > 0, "translated progression")
        print("translated N median min quartile exact miss", N, med, low, q, miss)


def menu_rounding():
    # Illustrative values for the conditional inputs, no numerical estimate of K or xi.
    total = 0
    for K in (4, 9, 10**8, 10**60 + 1):
        M = 12*K*K + 10
        for xi in (F(1), F(1, 11), F(1, 10**61 + 1)):
            beta = min(F(xi, 32), F(1, 2000*M))
            check(F(3, 200) - 2*beta*M > F(1,100), "positive margin")
            J = 3 // beta + 1
            for i in range(17):
                gamma = 1 - (1 - xi)*F(i, 32)
                j = (gamma - beta)*J // 1 - 1
                check(1 <= j <= J and gamma - 2*beta < F(j, J) < gamma - beta, "mesh")
                for N in (10*J + 1, 11*J - 1):
                    rank = (j*N) // J
                    check((gamma - 2*beta)*N < rank < (gamma - beta)*N, "floors")
                    check(2*rank > N*(1+F(xi, 2)), "size")
                    total += 1
    print("formal rank roundings", total)


def pressure_checks():
    def gap(z):
        return F(40*z, 7) - F(8*z*z, 5) - (1 + F(3*z, 5))**3
    check(min(gap(F(2, 5)), gap(F(1))) == F(16, 875) > F(3, 200), "large z endpoint")
    for j in range(1, 41):
        z = F(j, 100)
        r = 1 + F(3*z, 5)
        a = r - 1 + F(2*z, 25)
        check(4*a < r and a > 0, "small z derivative")
        t = z * (F(r**4, a) - 2*r*r) - r**3
        check(t == r*r*(F(8,17) - F(71*z,85) + F(9*z*z,17)) and t >= F(58,425), "small z")
    for n in range(128):
        check(fall3(n) - 7*n*(n-1) + 20*n - 20 == (n-1)*(n-4)*(n-5), "integer polynomial")
    # Exact stationary words, uniform origin, including cycles longer than the mesh.
    runs = 0
    J = 5
    def lost(i):
        return sum(min(i * a, 25) for a in (1, 3, 8, 21))
    inc = [lost(i)-lost(i-1) for i in range(1, J+1)]
    words = [w for n in range(1, 9) for w in product((0, 1), repeat=n)] + [(0,) + (1,)*79]
    for w in words:
        n = len(w)
        bound = 0
        for i, di in enumerate(inc, 1):
            residual = [next(j for j in range(n) if w[(s+i+j) % n] == 0)
                        for s in range(n) if w[s] == 0]
            check(sum(residual) <= i * sum(w), "run age")
            bound += di * sum(lost(i+j) for j in residual)
        check(2*bound <= n*(lost(J)**2 + sum(d*d for d in inc)), "departure inequality")
        runs += 1
    print("pressure endpoints", gap(F(2, 5)), gap(F(1)), "small z points", 40, "stationary cycles", runs)


if __name__ == "__main__":
    oracle.verify_f_kill_mass()
    oracle.verify_239_240_exact()
    oracle.verify_g2_barrier_exact()
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5), "distinguished equality")
    print("oracle barriers and 1347 equality passed")
    pressure_checks()
    menu_rounding()
    at_races()
    height_races()
    print("PASS")
