"""Finite controls for the blind sorted-cutoff reconstruction. No asymptotic premise is tested."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import sys


def require(value, msg):
    if not value:
        raise ArithmeticError(msg)


def native_dir():
    for p in (*Path(__file__).resolve().parents, *map(Path, sys.path)):
        for q in (p / "native", p / "base" / "native", p):
            if q.name == "native" and (q / "oracle.py").is_file():
                return str(q)
    raise FileNotFoundError("supply native/oracle.py via PYTHONPATH")


sys.path.insert(0, native_dir())
from oracle import CANONICAL_SETS, exact_L, exact_p_N

counts = Counter()


def safe(V, N):
    return exact_p_N(V, N) if V else F(1)


def sums(V):
    return Counter(a + b for a in V for b in V)


def energy(r):
    return sum(n * n for n in r.values())


def degrees(V, N, measure=True):
    require(1 <= len(V) <= N and len(set(V)) == len(V) and min(V) > 0, "domain")
    r = sums(V)
    e = energy(r)
    d = {v: F(sum(r[v + a] for a in V), N**2) for v in V}
    raw = Counter(b + c - a for a, b, c in product(V, repeat=3))
    require(all(d[v] * N**2 == raw[v] for v in V), "ordered triples")
    require(sum(d.values()) * N**2 == e <= len(V)**3, "energy")
    order = tuple(sorted(V, key=lambda v: (d[v], v)))
    star = sorted([*d.values(), *([0] * (N - len(V)))], reverse=True)[N // 2]
    if measure:
        G = set(sorted(V)[::2])
        pg = safe(G, N)
        pv = safe(V, N)
        if len(V) * 400 <= N * 211:
            require(pv > F(1, 10**14), "small list")
    for a in set(d.values()) | {max(d.values()) + F(1, N**2)}:
        H = {v for v in V if d[v] >= a}
        L = set(V) - H
        require((len(H) > N // 2) == (star >= a), "rank including ties")
        require(set(order[:len(L)]) == L, "strict prefix")
        if L:
            rl = sums(L)
            require(len(L)**4 <= len(rl) * energy(rl), "sumset")
            require(energy(rl) < a * len(L) * N**2, "low degree energy")
        if measure:
            ph = safe(H, N)
            require(pv <= ph <= pg + F(2 * len(G - H), N), "deletion cost")
        counts["thresholds"] += 1
    for j in range(len(V) + 1):
        W = set(sorted(V)[:j])
        mixed = sum(d[v] for v in W) * N**2
        require(mixed**4 <= energy(sums(W)) * e**3, "mixed energy")
        threshold = F(1, 3)
        require(sum(d[v] >= threshold for v in W) * threshold * N**2 <= mixed, "Markov")
        counts["mixed"] += 1
    return order, d, star


def weights(W, N):
    m = len(W)
    require(N >= 5 and N < 2 * m <= 2 * N, "weight domain")
    loss = F(2 * m - N, 5)
    total = sum(W)
    for i, v in enumerate(sorted(W, reverse=True)):
        x = F(loss - i, total)
        if v * x <= 1:
            break
        total -= v
    b = {v: max(F(0), 1 - v * x) for v in W}
    require(x > 0 and sum(min(v * x, 1) for v in W) == loss, "shortening")
    r = F(2 * sum(b.values()), N)
    require(r == 1 + F(3 * (2 * m - N), 5 * N) <= F(8, 5), "raw benchmark")
    return x, b, r


def weight_cost(A, B):
    xa, a, _ = A
    xb, b, _ = B
    require(all((a[v] - b[v]) * (xb - xa) >= 0 for v in a.keys() & b.keys()), "sign")
    h = len(a.keys() ^ b.keys())
    cost = sum(abs(a.get(v, 0) - b.get(v, 0)) for v in a.keys() | b.keys())
    require(5 * cost <= 13 * h, "weight variation")
    counts["weight_pairs"] += 1
    return h, cost


def moments(V, N, b, cutoffs=(4, 8)):
    # Endpoints 0 and 1 supply opposite halves. Point endpoints have measure zero.
    labels = defaultdict(list)
    for v in sorted(V):
        for i in range(v + 1):
            labels[F(i, v)].append(v)
    events = defaultdict(lambda: [0, 0, 0, 0])

    def arc(q, radius, col):
        if radius > 0:
            events[max(0, q - radius)][col] += 1
            events[min(1, q + radius)][col] -= 1

    for q, S in labels.items():
        v = S[0]
        arc(q, F(1, N * v), 0)
        arc(q, F(b.get(v, 0), N * v), 1)
        R = [u for u in S if u in b]
        if R:
            arc(q, F(1, N * R[0]), 2)
            short = max(F(b[u], N * u) for u in R)
            require(short == F(b[R[0]], N * R[0]), "least-speed winner")
            arc(q, short, 3)

    ans = {k: [F(0), F(0)] for k in cutoffs}
    prev = F(0)
    active = [0] * 4
    for t, change in sorted(events.items()):
        D, Z, Dw, Zw = active
        require(0 <= Z <= Zw <= Dw <= D <= len(V), "pointwise counts")
        if len(V) == len(b):
            require((D, Z) == (Dw, Zw), "full equality")
        for k, pair in ans.items():
            for col, (d, z) in enumerate(((D, Z), (Dw, Zw))):
                if d <= k:
                    pair[col] += (t - prev) * z * (z - 1) * (z - 2)
        active = [u + w for u, w in zip(active, change)]
        prev = t
    require(prev == 1 and active == [0] * 4, "closed sweep")
    for B, T in ans.values():
        require(0 <= B <= T, "cutoff ordering")
        counts["positive_B"] += int(B > 0)
        counts["strict_B_T"] += int(B < T)
    if 4 in ans and 8 in ans:
        require(ans[4][0] <= ans[8][0], "increasing K")
        counts["clipped"] += int(ans[4][0] < ans[8][0])
    counts["sweeps"] += 1
    return {k: pair[0] for k, pair in ans.items()}


def prefix_tests(V, N, order):
    if N < 5 or 2 * len(V) <= N:
        return
    start = N // 2 + 1
    # Include a non-prefix challenger, retaining the election in V.
    samples = [order[:m] for m in range(start, len(V) + 1)]
    if start < len(V):
        samples.append(order[-start:])
    records = []
    for U in samples:
        w = weights(U, N)
        records.append((w, moments(V, N, w[1])))
    for (A, y), (B, z) in combinations(records, 2):
        h, cost = weight_cost(A, B)
        for k in y:
            require(N * abs(y[k] - z[k]) <= 6 * k**2 * cost, "cutoff continuity")
            ex = y[k] - A[2]**3 - z[k] + B[2]**3
            require(N * abs(ex) <= (16 * k**2 + 10) * h, "excess continuity")
            counts["excess_pairs"] += 1


def intervals(V, N, order, d):
    # Illustrative eta for exercising all floor changes, independent of unknown xi,K.
    eta, J = F(1, 16), 32
    for a in set(d.values()) | {F(2)}:
        L = {v for v in V if d[v] < a}
        right = F(len(L), N)
        if right <= F(1, 2) + 3 * eta:
            continue
        left = right - eta
        j = (J * left) // 1 + 1
        require(left < F(j, J) < right <= F(len(V), N), "interior grid")
        W = set(sorted(V)[2:])
        for m in range((left * N) // 1, len(L) + 1):
            U = set(order[:m])
            require(F(m, N) > F(1, 2) + eta and U <= L, "floor endpoints")
            require(len(W ^ U) <= len(W ^ L) + eta * N + 1, "uniform distance")
            counts["floor_cases"] += 1


def high_cutoff(high):
    small = [2, 3, 5, 7, 11, 13, 17]
    expected = {7: F(139709, 363545), 8: F(106591, 189805)}
    for last in (256, high):
        V = small + [last]
        order, _, _ = degrees(V, 8, measure=False)
        for m in (7, 8):
            _, b, _ = weights(order[:m], 8)
            require(last == max(V) and b[last] == 0 and len(V) <= 8, "inert label")
            # K=8 cannot cut. The largest speed can never displace a smaller
            # winner and contributes zero. Retain all other ORIGINAL weights.
            if last == 256:
                B = moments(V, 8, b)[8]
            else:
                del b[last]
                B = moments(small, 8, b, (8,))[8]
            require(B == expected[m], "huge-speed moment")
    print("K=8 exact B with a saturated largest speed:", expected[7], expected[8])


def main():
    for name, (V, N) in CANONICAL_SETS.items():
        order, d, star = degrees(V, N)
        prefix_tests(V, N, order)
        if N > 16:
            intervals(V, N, order, d)
        print(name, "N", N, "m", len(V), "star", star, "p", safe(V, N))
    for N, V in [(9, [3]), (12, list(range(1, 7))), (13, list(range(1, 8))),
                 (8, list(range(1, 8))), (8, [1, 2, 3, 4, 8, 9, 10]),
                 (9, [3, 8, 19, 37, 41, 42, 48, 51, 59])]:
        order, d, star = degrees(V, N)
        prefix_tests(V, N, order)
        require((star == 0) == (2 * len(V) <= N), "padding")
    core = list(range(1, 8))
    order, d, star = degrees(core, 8)
    require(exact_L(core)[0] == F(1, 8) and safe(core, 8) == 0, "strict equality")
    require(order == (1, 7, 2, 6, 3, 5, 4) and star == F(33, 64), "tie order")
    require(safe(range(1, 212), 400) > F(1, 10**14), "gain at equality")
    print("Strict radius attained at N=8,m=7 with p=0; size equality 211/400 passed")
    for v in (104, 105, 106):
        V = [1, 2, 3, 4, 5, 6, v]
        order, _, _ = degrees(V, 8)
        prefix_tests(V, 8, order)
        x, b, _ = weights(V, 8)
        require((v * x == 1) == (v == 105) and (b[v] == 0) == (v >= 105), "cap")
    V = list(range(1, 52)) + [211]
    _, d, _ = degrees(V, 100, measure=False)
    require(sum(v >= F(1, 10) for v in d.values()) == 51, "strict size boundary")
    require(safe(V, 100) > F(1, 10**14), "boundary control")
    high = 1 << 1024
    high_cutoff(high)
    P = [a + high * b for a in range(1, 9) for b in range(4)]
    V = P + [high << j for j in range(4, 36)]
    order, d, _ = degrees(V, 64, measure=False)
    require(len(sums(P)) == 15 * 7 <= 4 * len(P), "rank-two doubling")
    require(len(P)**4 <= len(sums(P)) * sum(d[v] for v in P) * 64**2, "tight block")
    intervals(V, 64, order, d)
    H = [weights(order[:m], 64) for m in range(33, 65)]
    for A, B in combinations(H, 2):
        weight_cost(A, B)
    require(any(b == 0 for _, w, _ in H for b in w.values()), "high saturation")
    print("Mixed 1024-bit-scale grid and outliers: degrees, prefixes and weights only")
    for k in (4, 8, 101):
        C = 16 * k**2 + 10
        eta = F(1, 400 * C)
        require(F(3, 200) - C * eta == F(1, 80) > F(1, 100), "strict slack")
    for key in ("positive_B", "strict_B_T", "clipped", "floor_cases"):
        require(counts[key] > 0, key)
    print("Exact controls", *[f"{k}={counts[k]}" for k in sorted(counts)])
    print("PASS finite controls only; K=4,8 diagnostic, no test of stipulated liminfs.")


if __name__ == "__main__":
    main()
