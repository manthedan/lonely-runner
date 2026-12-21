#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 LC_ALL=C PYTHONOPTIMIZE=1
work=$(mktemp -d "$PWD/.replay.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
export TMPDIR="$work"
mkdir -p "$work/graph"

python3 -OB - "$work" <<'PY'
import hashlib
import json
import shutil
import subprocess
import sys
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, factorial, floor, gcd
from pathlib import Path
import yaml

root = Path(sys.argv[1])
base = Path('base_native').resolve()
sys.path.insert(0, str(base))
import oracle
import query_graph

def check(cond, msg):
    if not cond:
        raise ValueError(msg)

# 0. Pin SHA-256 of base_native files @ 27d86ed7ae674a2be5691ec6c7a62e2551846a07
pins = {
    'PROTOCOL.md': 'c2660eb798bf953f81685fb9437c3398aefa82cc64a4b7dd3a6bc274f86b3f24',
    'claims.jsonl': '995818fcda1c0c882125c4473aaa67adce5d7e56333f3ffaaf316f740e834d36',
    'objects.yaml': 'a8e59bc08f3334c57381615c5b6fa0e8822c7bed896730d22d69148cff23b744',
    'oracle.py': 'e230a856fdea5f7fa7ce2ebad50a84ce091c52a25d85450b3d6cd6985cfda1b6',
    'query_graph.py': 'b5a69ec48f83376f5d728e4839771509b31db0a29d68448ee3126da62dd88c69',
}
for name, digest in pins.items():
    got = hashlib.sha256((base / name).read_bytes()).hexdigest()
    check(got == digest, f'sha256 mismatch for {name}: {got}')

check(oracle.run_all_checks(verbose=False), 'native oracle checks failed')
bp_lines = len(Path('blueprint.md').read_text().splitlines())
check(bp_lines <= 150, f'blueprint.md line cap exceeded: {bp_lines}')

# 1. Merge delta_objects.yaml and delta_claims.jsonl (replace by ID, append new) & validate DAG
base_obj = yaml.load((base / 'objects.yaml').read_text(), Loader=query_graph.CardLoader)
delta_obj = yaml.load(Path('delta_objects.yaml').read_text(), Loader=query_graph.CardLoader)
check(base_obj.keys() == delta_obj.keys(), 'objects.yaml section mismatch')
merged_obj = {}
for sec in base_obj:
    by_id = {c['id']: c for c in base_obj[sec]}
    check(len(by_id) == len(base_obj[sec]), f'dup base {sec}')
    seen_d = set()
    for c in delta_obj[sec]:
        check(c['id'] not in seen_d, f'dup delta {sec}: {c["id"]}')
        seen_d.add(c['id'])
        by_id[c['id']] = c
    merged_obj[sec] = list(by_id.values())

base_claims = {}
for line in (base / 'claims.jsonl').read_text().splitlines():
    if line.strip():
        c = json.loads(line, object_pairs_hook=query_graph.unique_mapping)
        base_claims[c['id']] = c
delta_claims = {}
for line in Path('delta_claims.jsonl').read_text().splitlines():
    if line.strip():
        c = json.loads(line, object_pairs_hook=query_graph.unique_mapping)
        check(c['id'] not in delta_claims, f'dup delta claim: {c["id"]}')
        delta_claims[c['id']] = c

w13a_ids = {
    'THM_W13A_JITTER_INTERPOLATION', 'THM_W13A_EXACT_JITTER', 'THM_W13A_PALETTE',
    'BARRIER_W13A_FORCED_DELAY', 'THM_W13A_LAYERED_SPAN', 'THM_W13A_BALANCED_CYCLES',
    'THM_W13A_SECOND_THRESHOLD', 'BARRIER_W13A_FLIP_COMPRESSION', 'THM_W13A_TERNARY_ENTROPY',
}
check(all(delta_claims[k]['status'] == 'AUDITED' for k in w13a_ids), 'W13A audit status')
merged_claims = dict(base_claims)
merged_claims.update(delta_claims)

graph = root / 'graph'
shutil.copy(base / 'query_graph.py', graph / 'query_graph.py')
(graph / 'objects.yaml').write_text(yaml.safe_dump(merged_obj))
(graph / 'claims.jsonl').write_text('\n'.join(json.dumps(c) for c in merged_claims.values()) + '\n')
subprocess.run([sys.executable, '-OB', str(graph / 'query_graph.py'), '--validate'], check=True)

# Helper functions (exact int / Fraction only)
def sums(w, v):
    P = len(w)
    return [sum(w[(i + j) % P] for j in range(v)) for i in range(P)]

def cyclic(w, V, q, p):
    return min(min(x % q, (-x) % q) for v in V for x in sums(w, v)) >= p

# 2. Cross-audit of all 9 Wave 13A cards
# 2a. THM_W13A_JITTER_INTERPOLATION
U = (1, 3, 4, 7)
check(oracle.exact_L(U)[0] == F(1, 5), 'U L=1/5')
check(all(y - x in U for x, y in combinations((0, 3, 4, 7), 2)), 'U clique')
for V_it, eps in [
    (U, [(5, 1, [3, 2, 3, 3, 1, 2, 3, 3], 2), (4, 1, [3, 2, 2, 2, 1, 2, 2, 2], 2)]),
    ((2, 3, 6, 8, 10), [(18, 4, [6, -1, 6, -1, 6, 7, -3, 7], 10), (4, 1, [1, 0, 1, 0, 1, 2, -1, 2], 3)]),
]:
    sigs = []
    for q, p, w, width in eps:
        check(cyclic(w, V_it, q, p) and max(w) - min(w) == width, ('interp', V_it, q))
        sigs.append([[z // q for z in sums(w, v)] for v in V_it])
    check(sigs[0] == sigs[1], ('sig mismatch', V_it))
check(sigs[0] is not None, 'sigs')
for m in (2, 3, 4, 5):
    P = 2 ** m
    Wm = [v for v in range(1, P * P + 1) if v % 2 or v % P == P // 2]
    for p in (1, P // 4):
        f = [i * (P // 2) + p * ((2 * i // P) % 2) for i in range(P + 1)]
        check(all(p <= (f[(i + v) % P] - f[i]) % P <= P - p for i in range(P) for v in Wm), ('Wm', P, p))

# 2b. THM_W13A_EXACT_JITTER (independent 312-branch check on S={2,3,6,8,10})
S = (2, 3, 6, 8, 10)
check(oracle.exact_L(S)[0] == F(2, 9), 'S L=2/9')
check(all(y - x in S for x, y in combinations((0, 2, 8, 10), 2)), 'S clique')

def tighten(A, i, j, c):
    if A[i][j] <= c:
        return A
    if A[j][i] + c < 0:
        return None
    return tuple(tuple(min(x, t + y) for x, y in zip(row, A[j])) if (t := row[i] + c) < row[j] else row for row in A)

def enum_slabs(V, N, scale, margin, strict, span, l):
    def br(A, idx=0):
        if idx == len(V) or V[idx] >= len(A):
            yield A
            return
        v = V[idx]
        for j in range((-A[v][0]) // (scale * N), A[0][v] // (scale * N) + 1):
            C = tighten(A, 0, v, (scale * (j + 1) - margin) * N - strict)
            if C:
                C = tighten(C, v, 0, -(scale * j + margin) * N - strict)
            if C:
                yield from br(C, idx + 1)
    states = {((0,),)}
    for _ in range(2, N + 1):
        nxt = set()
        for A in states:
            row = (0,) + tuple(x + (l + span) * N for x in A[0])
            C = (row,) + tuple((r[0] - l * N,) + r for r in A)
            nxt.update(br(C))
        states = nxt
    return states

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def bellman_neg_cycle(edges, N, key_fn):
    D = [0] * N
    prev = {}
    for _ in range(N):
        x = None
        for e in edges:
            i, j = e[0], e[1]
            c = key_fn(e)
            if D[j] > D[i] + c:
                D[j] = D[i] + c
                prev[j] = (i, e)
                x = j
        check(x is not None, 'expected negative cycle')
    for _ in range(N):
        x = prev[x][0]
    y = x
    out = []
    while True:
        y, e = prev[y]
        out.append(e)
        if x == y:
            break
    return out

def rule_out_S(A):
    N = 19
    edges = []
    for i in range(N):
        if i:
            edges.extend([(i, i - 1, (7, 1, -1)), (i - 1, i, (0, -1, 0))])
        for v in S:
            if i + v >= N:
                continue
            j = A[i][i + v] // (18 * N)
            check(-A[i + v][i] > (18 * j + 4) * N and A[i][i + v] < (18 * j + 14) * N, 'S unique j')
            edges.extend([(i + v, i, (-1, 0, j + 1)), (i, i + v, (-1, 0, -j))])
    P = [(2, -9, 9), (1, -4, 4), (1, 4, 4), (2, 9, 9)]
    while True:
        u = tuple(map(sum, zip(*P)))
        cyc = bellman_neg_cycle(edges, N, lambda e: dot(e[2], u) * (N + 1) - 1)
        T_vec = tuple(map(sum, zip(*(e[2] for e in cyc))))
        check(dot(T_vec, u) <= 0, 'S nonsep cycle')
        if max(dot(T_vec, a) for a in P) <= 0:
            return
        Q = []
        for a, b in zip(P, P[1:] + P[:1]):
            x, y = dot(T_vec, a), dot(T_vec, b)
            if x >= 0:
                Q.append(a)
            if x * y < 0:
                z = tuple(abs(x) * jb + abs(y) * ia for ia, jb in zip(a, b))
                g = gcd(*z)
                Q.append(tuple(c // g for c in z))
        check(len(Q) >= 3, 'S polygon')
        P = Q

s_counts = []
for l in range(-7, 4):
    st = enum_slabs(S, 19, 18, 4, 1, 15, l)
    s_counts.append(len(st))
    for A in sorted(st):
        rule_out_S(A)
check(s_counts == [8, 48, 48, 32, 0, 32, 48, 48, 0, 0, 48], ('S counts', s_counts))

# 2c. THM_W13A_PALETTE
for q in range(3, 18):
    Tf = factorial(q)
    for extra in (1, q * Tf + 1):
        R = [Tf * i for i in range(1, q - 1)] + [extra]
        check(min(oracle.dist_to_int(v * F(Tf + 1, q * Tf)) for v in R) >= F(1, q), 'palette ceiling')
    for b in range(2, q + 1):
        for s in range(1, q // b + 1):
            pal = [set(range(i * q // b, i * q // b + s)) for i in range(b)]
            check(len(set.union(*pal)) == b * s, 'pal disjoint')
            diffs = {(y - x) % q for i in range(b) for x in pal[i] for y in pal[(i + 1) % b]}
            m = 2 * s - 1 + int(q % b != 0)
            check(m < q and diffs == set(range(q // b - s + 1, q // b - s + 1 + m)), 'pal m')
    if q <= 10:
        for s in range(1, q // 2 + 1):
            for A_set in combinations(range(q), s):
                for t in range(1, q):
                    cov = {(i + j) % q for i in A_set for j in range(t)}
                    check(len(cov) >= min(q, t + s - 1), 'pal gap bound')

# 2d. BARRIER_W13A_FORCED_DELAY (all 1243 histories for q=3..13)
def check_trap(q, B, s, unit):
    D = 4 * q
    M = 3 * D + 1
    V = [M * i for i in range(1, q - 1)] + ([1] if unit else [(q - 1) * M + D])
    H = max(V)
    check(gcd(*V) == 1 and len(V) == q - 1, 'trap V')
    b = s or q
    t_lin = (b - F(b - 1, M)) / q
    check(all(oracle.dist_to_int(v * t_lin) >= F(1, q) for v in V), 'trap global')
    check({floor(q * t_lin) % q, ceil(q * t_lin) % q} <= B, 'trap B')
    if unit:
        r = next(x for x in range(q) if x not in B and x != (s + 1) % q)
        h = 0
        X = [x for x in range(q) if x not in {0, (r - s) % q}]
        Z = [0] + X[1:]
        head = []
    else:
        h = 1
        X = [0] + list(range(2, q))
        Z = [0, 1] + X[2:]
        head = [s * j % q for j in range(D)]
    Y = X[1:] + [h]
    sh = lambda arr, c: [(x + c) % q for x in arr]
    cols = [sh(X if j < D - 1 else Z, s * j) for j in range(D)]
    T_lift = Y[:]
    for i in range(1, len(T_lift)):
        if T_lift[i] < T_lift[i - 1]:
            T_lift[i] += q
    off = -s
    for j in range(1, 2 * q + 1):
        off += s - 1
        cols.append(sh([min(x + j, y) for x, y in zip(Z, T_lift)], off))
    for a in sorted(B):
        off += a
        cols.append(sh(Y, off))
    n = M - (D if not unit else 1) - len(cols) + 1
    need = (-off + n * (1 - s) - (s if unit else 0)) % q
    check(n >= q - 1, 'trap pad')
    for j in range(n):
        off += s - 1 + int(j < need)
        cols.append(sh(Y, off))
    if not unit:
        for j in range(1, D):
            cols.append(sh(Y, s * j))
    check(len(cols) == M and cols[-1] == sh(Y, -s), 'trap seam')
    f = head + [c for row in zip(*cols) for c in row]
    check(len(f) == H and all(f[i] != f[i - v] for v in V for i in range(v, H)), 'trap hist')
    check({(y - x) % q for x, y in zip(f, f[1:])} == B, 'trap sat')
    for j in range(D):
        legal = {(f[-1] + a) % q for a in B} - {f[-v] for v in V}
        check(legal == ({(s * j + h) % q} if j < D - 1 else set()), 'trap forced')
        if legal:
            f.append(legal.pop())

trap_cases = 0
for q in range(3, 14):
    for unit in (False, True):
        for m in range(2, q - int(unit)):
            for a in range(q):
                B = {(a + i) % q for i in range(m)} - ({0} if unit else set())
                for s in sorted(B):
                    if (s - 1) % q in B and (s + 1) % q not in B:
                        check_trap(q, B, s, unit)
                        trap_cases += 1
check(trap_cases == 1243, ('trap_cases', trap_cases))

# 2e. THM_W13A_LAYERED_SPAN & THM_W15B_BADIC_LADDER
def badic_layers(V, b):
    exps = set()
    for v in V:
        if v % b == 0:
            e = 0
            x = v
            while x % b == 0:
                x //= b
                e += 1
            exps.add(e)
    return sorted(exps)

def verify_badic(V, b, q):
    es = badic_layers(V, b)
    r = len(es)
    if r == 0:
        check(q >= b, 'r=0 q>=b')
        P = b
        col = lambda n: (q * n) // b
        expected_m = 1 + int(q % b != 0)
        lo_exp, hi_exp = q // b, (q + b - 1) // b
    else:
        check(q >= b ** (r + 1), 'r>=1 q>=b^(r+1)')
        P = b ** (es[-1] + 1)
        col = lambda n: (q * n) // b + sum((b ** (r - 1 - i)) * ((n // (b ** e)) % b) for i, e in enumerate(es))
        expected_m = (b + 1) * (b ** (r - 1))
        q_ceil = (q + b - 1) // b
        lo_exp, hi_exp = q_ceil - (b ** r - 1), q_ceil + b ** (r - 1)
    vals = [col(n) for n in range(P + 1)]
    check((vals[P] - vals[0]) % q == 0, 'badic period mod q')
    steps = [vals[n + 1] - vals[n] for n in range(P)]
    check((min(steps), max(steps)) == (lo_exp, hi_exp), ('badic range', V, b, q, min(steps), max(steps), lo_exp, hi_exp))
    check(max(steps) - min(steps) + 1 == expected_m, 'badic span')
    if r >= 1:
        check(expected_m <= q - 1, 'badic m<=k')
    for v in V:
        for n in range(P):
            d = (col(n + v) - col(n)) % q
            check(1 <= d <= q - 1, ('badic col', V, b, q, v, n, d))
    # Continuous phase check at d = 1 / b^(r+1)
    if r >= 1:
        d0 = F(1, b ** (r + 1))
        th = lambda n: F(n, b) + d0 * sum((b ** (r - 1 - i)) * ((n // (b ** e)) % b) for i, e in enumerate(es))
        tvals = [th(n) for n in range(P + 1)]
        tsteps = [tvals[n + 1] - tvals[n] for n in range(P)]
        check(max(tsteps) - min(tsteps) == (expected_m - 1) * d0, 'badic cont width')
        for v in V:
            for n in range(P):
                check(oracle.dist_to_int(th(n + v) - th(n)) >= d0, 'badic cont clear')
    return expected_m

badic_count = 0
for q in range(4, 22):
    for nus in ((1,), (2,), (5,), (1, 2), (1, 4), (2, 3), (1, 2, 3), (1, 2, 4)):
        r = len(nus)
        if q < 2 ** (r + 1):
            continue
        speeds = [2 ** j for j in nus] + [3 * 2 ** j for j in nus] + [1, 3, 5, 7]
        m = verify_badic(speeds, 2, q)
        check(m == 3 * (2 ** (r - 1)), 'W13A layered span')
        badic_count += 1

for V_b, b, qs in [
    ((1, 2, 3, 4, 5, 6, 7, 8, 12), 4, (16, 17, 18, 19, 20)),
    ((1, 2, 3, 4, 6, 8, 12), 3, (9, 10, 11, 12, 13)),
    ((1, 2, 3, 4, 6, 8, 12), 4, (16, 17, 18)),
    ((1, 2, 4, 6, 9, 18), 3, (27, 28, 29)),
    ((1, 3, 5, 7, 10, 15, 20), 5, (25, 26, 27)),
    ((1, 2, 3, 4, 5, 6, 8, 12, 18), 6, (36, 37)),
    ((1, 3, 5, 7), 2, (2, 3, 4, 5)),
    ((1, 2, 4, 5, 7), 3, (3, 4, 5, 6)),
    ((1, 2, 3, 5, 6, 7, 9, 10), 4, (4, 5, 6, 7)),
]:
    for q in qs:
        verify_badic(V_b, b, q)
        badic_count += 1
# Verify composite b=4 beats b=2 on {1,2,3,4,6,8,12} at q=16 (5 < 12), and b=3 beats b=4 (4 < 5)
V_cmp = (1, 2, 3, 4, 6, 8, 12)
check(verify_badic(V_cmp, 2, 16) == 12 and verify_badic(V_cmp, 4, 16) == 5 and verify_badic(V_cmp, 3, 16) == 4, 'b-adic dominance')

# 2f. THM_W13A_BALANCED_CYCLES + quantization + THM_W13A_SECOND_THRESHOLD
for speeds in ((1,), (2, 3), (1, 2, 4)):
    H = max(speeds)
    for Q in range(2, 11):
        for alpha, width in ((F(-2, 7), F(1, 4)), (F(3, 10), F(0)), (F(1, 6), F(2, 5)), (F(0), F(1))):
            m = floor(Q * width) + 1
            n = m ** (H - 1) + H - 1
            D = [alpha + width * F((i * i + 3 * i) % 11, 10) for i in range(n)]
            y = [ceil(Q * alpha) + floor(Q * (x - alpha)) for x in D]
            check(max(y) - min(y) < m and all(abs(x * Q - e) < 1 for x, e in zip(D, y)), 'quant')
            seen = {}
            for i in range(n - H + 2):
                st = tuple(y[i:i + H - 1])
                if st in seen:
                    w_per = y[seen[st]:i]
                    break
                seen[st] = i
            else:
                raise ValueError('no repeat')
            d = min(oracle.dist_to_int(sum(D[i:i + v])) for v in speeds for i in range(n - v + 1))
            check(cyclic(w_per, speeds, Q, Q * d - H), 'quant periodic')

T = (2, 5, 6, 7, 8, 10)
check(oracle.exact_L(T)[0] == F(1, 6), 'T L=1/6')
wT = [3, 1, 2, 0, 3, 0, 2, 1, 0, 1, 2, 0, 3, 0, 2, 1, 3, 0, 2, 0, 3, 3, 0, 3, 3, 0, 2, 0]
check(sum(wT) % 5 == 0 and cyclic(wT, T, 5, 1) and max(wT) - min(wT) == 3, 'T witness')

def rule_out_T(A):
    N = 25
    edges = []
    for i in range(N):
        if i:
            edges.extend([(i, i - 1, (1, 3, 1)), (i - 1, i, (-1, 0, 1))])
        for v in T:
            if i + v >= N:
                continue
            j = A[i][i + v] // (10 * N)
            check(-A[i + v][i] >= (10 * j + 2) * N and A[i][i + v] <= (10 * j + 8) * N, 'T unique j')
            edges.extend([(i + v, i, (0, 5 * j + 4, 0)), (i, i + v, (0, -5 * j - 1, 0))])
    lo, hi = F(-5), F(5)
    while hi > lo:
        a = (lo + hi) / 2
        cyc = bellman_neg_cycle(edges, N, lambda e: (e[2][0] * a.numerator + e[2][1] * a.denominator) * (N + 1) - e[2][2])
        r = sum(e[2][0] for e in cyc)
        s = sum(e[2][1] for e in cyc)
        t = sum(e[2][2] for e in cyc)
        check(r * a + s < 0 or (t > 0 and r * a + s == 0), 'T cut')
        if r > 0:
            lo = max(lo, F(-s, r))
        elif r < 0:
            hi = min(hi, F(-s, r))
        else:
            return

t_counts = []
for l in range(-3, 2):
    st = enum_slabs(T, 25, 10, 2, 0, 7, l)
    t_counts.append(len(st))
    for A in sorted(st):
        rule_out_T(A)
check(t_counts == [44, 44, 112, 112, 0], ('T counts', t_counts))

# 2g. BARRIER_W13A_FLIP_COMPRESSION
for q in range(4, 12):
    for g in (2, 4):
        P = 2 * g
        f = [(q * n + (1 if (n // g) % 2 == 0 else -1)) // 2 for n in range(P + 1)]
        steps = [f[n + 1] - f[n] for n in range(P)]
        for u in (1, 3, 5):
            for v in (g, 3 * g):
                gap = lambda n, sp: sum(steps[i % P] for i in range(n, n + sp)) // q
                costs = [gap(n, v) - gap(n + u, v) + gap(n + v, u) - gap(n, u) for n in range(P)]
                check(sum(map(abs, costs)) == 2 * min(u % P, (-u) % P), 'flip circ density')
check(oracle.dist_to_int(F(3, 10)) == F(3, 10), '3457 linear')
check(all(min(oracle.dist_to_int(F(i * v, 8)) for v in (3, 4, 5, 7)) < F(1, 5) for i in range(8)), '3457 period 8')

# 2h. THM_W13A_TERNARY_ENTROPY
for q in range(5, 12):
    for g in (2, 4, 8):
        words = set()
        for signs in product((-1, 1), repeat=4):
            P = 8 * g
            col = lambda n: (q * n) // 2 + (0 if (n % (2 * g)) < g else (signs[(n // (2 * g)) % 4] if (q % 2 == 0 or (n % (2 * g)) == g) else 1))
            w = tuple(col(n + 1) - col(n) for n in range(P))
            check(set(w) <= set(range((q + 1) // 2 - 1, (q + 1) // 2 + 2)), 'ent alpha')
            check(cyclic(w, [g, 3 * g] + list(range(1, 4 * g, 2)), q, 1), 'ent valid')
            words.add(w)
        check(len(words) == 16, 'ent injectivity')

print('Audit OK: all 9 Wave 13A cards verified (incl. 312 S + 312 T branches, 1243 trap histories).')

# 3. Mission 2.1 — THM_W15B_BALANCED_DUAL_DICT verification
# 3a. Exact balanced-cycle dictionary on S at both endpoints
for q, p, w in [(18, 4, [6, -1, 6, -1, 6, 7, -3, 7]), (4, 1, [1, 0, 1, 0, 1, 2, -1, 2])]:
    C = (1, 11, 5, 6, 12, 9, 15, 14, 4, 1)
    X = [sum((2 * w)[:i]) for i in range(16)]
    K = R = P_cnt = M_cnt = Rp = Rm = w_tilde = 0
    lam = [0] * len(S)
    idx_S = {v: idx for idx, v in enumerate(S)}
    for i, j in zip(C, C[1:]):
        diff = j - i
        if abs(diff) == 1:
            P_cnt += int(diff > 0)
            M_cnt += int(diff < 0)
        else:
            v = abs(diff)
            eps = 1 if diff > 0 else -1
            lam[idx_S[v]] += eps
            zf = (X[j] - X[i]) if eps == 1 else (X[i] - X[j])
            jv = zf // q
            if eps == 1:
                K += jv + 1
                Rp += 1
            else:
                K += -jv
                Rm += 1
            w_tilde -= eps * jv
            R += 1
    check(P_cnt == M_cnt == 1 and sum(a * b for a, b in zip(lam, S)) == 0, 'S bal in Lambda_S')
    l1 = sum(abs(x) for x in lam)
    S_canc = (R - l1) // 2
    check(lam == [0, -2, 1, 0, 0] and l1 == 3 and S_canc == 2 and w_tilde == 2, 'S dict exact')
    check(2 * K - R == sum(lam) - 2 * w_tilde, 'exact 2K-R identity')
    check(abs(F(w_tilde) - F(sum(lam), 2)) == F(5, 2), 'S sym LHS=5/2')
    # Check reversal identity at d=1/4, w=3/4
    check(F(5, 2) == (F(1, 2) - F(1, 4)) * (l1 + 2 * S_canc) + P_cnt * F(3, 4), 'S tight at d=1/4,w=3/4')

# 3b. Uncancelled walk realization of m in Lambda_V & all-w odd-girth sandwich
def find_min_odd_l1(V, max_l1=9):
    # Exact BFS/enum for small odd relations
    k = len(V)
    for norm in range(3, max_l1 + 1, 2):
        def rec(i, rem, s, acc):
            if i == k - 1:
                if rem % V[i] == 0:
                    return None
                if abs(s) == rem * V[i]:
                    a = -s // V[i]
                    cand = acc + [a]
                    if sum(cand) % 2 == 1:
                        return tuple(cand)
                return None
            for c in range(-rem, rem + 1):
                if abs(c) == rem and i < k - 1 and s + c * V[i] != 0:
                    continue
                res = rec(i + 1, rem - abs(c), s + c * V[i], acc + [c])
                if res is not None:
                    return res
            return None
        # simpler exact check for norm<=7
        if norm <= 7:
            def dfs(i, rem, s, acc):
                if i == k:
                    return tuple(acc) if rem == 0 and s == 0 and sum(acc) % 2 == 1 else None
                for c in range(-rem, rem + 1):
                    r = dfs(i + 1, rem - abs(c), s + c * V[i], acc + [c])
                    if r is not None:
                        return r
                return None
            m = dfs(0, norm, 0, [])
            if m is not None:
                return norm, m
    return None, None

for V in [(1, 2), (2, 3), (2, 3, 5), (3, 4, 5), (1, 3, 4, 7), S, T, (2, 3, 4, 5)]:
    L = oracle.exact_L(V)[0]
    g, m = find_min_odd_l1(V, max_l1=7)
    check(g is not None and sum(a * b for a, b in zip(m, V)) == 0 and sum(m) % 2 == 1, ('odd rel', V))
    # Verify uncancelled walk stays in [0, M] with P=S=0, R=g
    pos = [v for v, c in zip(V, m) for _ in range(max(c, 0))]
    neg = [v for v, c in zip(V, m) for _ in range(max(-c, 0))]
    cur = 0
    M_top = sum(pos)
    for step in pos + [-v for v in neg]:
        cur += step
        check(0 <= cur <= M_top, 'uncancelled walk bounds')
    check(cur == 0 and len(pos) + len(neg) == g, 'walk closed R=g')
    check(F(1, 2) - F(len(V), 2 * g) < L <= F(1, 2) - F(1, 2 * g), ('sandwich', V, L, g))

# 3c. Cutoff without 1 in V: verify Z^k pullback potential F and y in Hom(Lambda_V, Z)
for V in [(2, 3, 5), (2, 3, 7), (3, 4, 5), (2, 3, 4, 5)]:
    d_w, t_w = oracle.exact_L(V)
    check(d_w > F(1, 4), 'cutoff L')
    k = len(V)
    # Test linear phase with periodic zero-sum perturbation <= eps keeping clearance > 1/4
    eps = F(1, 100)
    d = d_w - 2 * eps
    check(d > F(1, 4), 'd>1/4')
    th = lambda n: n * t_w + (eps if n % 3 == 0 else F(0))
    # Build j_i on Z^k box [0..3]^k and check all unit squares commute
    def j_edge(x, i):
        n = sum(a * b for a, b in zip(x, V))
        return floor(th(n + V[i]) - th(n))
    for x in product(range(3), repeat=k):
        for i in range(k):
            for l in range(i + 1, k):
                xi = list(x); xi[i] += 1
                xl = list(x); xl[l] += 1
                circ = j_edge(x, i) + j_edge(xi, l) - j_edge(x, l) - j_edge(xl, i)
                check(circ == 0, ('square circ != 0', V, x, i, l, circ))
    # Integrate axis-ordered F(x) on a box covering small m in Lambda_V
    def F_pot(x):
        cur = [0] * k
        val = 0
        for i in range(k):
            for _ in range(x[i]):
                val += j_edge(cur, i)
                cur[i] += 1
        return val
    # Verify exact dual inequality for primitive 2-speed relations v_b e_a - v_a e_b
    for a in range(k):
        for b in range(a + 1, k):
            gg = gcd(V[a], V[b])
            ma, mb = V[b] // gg, V[a] // gg
            m_pos = [0] * k; m_pos[a] = ma
            m_neg = [0] * k; m_neg[b] = mb
            ym = F_pot(m_pos) - F_pot(m_neg)
            l1 = ma + mb
            check(abs(F(-ym) - F(ma - mb, 2)) <= (F(1, 2) - d) * l1, ('y bound', V, a, b))

# 4. Mission 2.2 — THM_W15B_LRCK_REDUCTIONS & EX_W15B_NONCLIQUE_R0
# 4a. GCD reduction: r=0 -> r=q-1 and r!=0 preserved
def check_lrc_forbid(w, V, q, r):
    P = len(w)
    check(all((w[(i + 1) % P] - w[i]) % q != r for i in range(P)), 'forbidden r hit')
    check(all(w[i] != w[(i + v) % P] for v in V for i in range(P)), 'speed collision')

for Vp, fp, r_p in [
    ((1, 2), [0, 1, 2], 0),
    ((1, 2, 3), [0, 1, 2, 3], 0),
    ((2, 3), [0, 0, 1, 1, 2, 2], 2),
]:
    q = len(Vp) + 1
    for g in (2, 3, q):
        V = tuple(g * v for v in Vp)
        if r_p != 0:
            c = [fp[n // g] for n in range(g * len(fp))]
            check_lrc_forbid(c, V, q, r_p)
        else:
            c = [(fp[n // g] + int(n % g == g - 1)) % q for n in range(g * len(fp))]
            check_lrc_forbid(c, V, q, q - 1)

# 4b. Conditional LRC(k) => r in {1, q-1} on canonical sets (k >= 3)
for name, info in oracle.CANONICAL_SETS.items():
    V = tuple(info[0])
    if len(V) < 3:
        continue
    q = len(V) + 1
    L, t = oracle.exact_L(V)
    check(L >= F(1, q), ('L>=1/q', name))
    t = t % 1
    if t > F(1, 2):
        t = 1 - t
    check(F(0) < t <= F(1, 2), 't in (0,1/2]')
    P = t.denominator
    c = [floor(q * n * t) % q for n in range(P)]
    check_lrc_forbid(c, V, q, q - 1)
    check_lrc_forbid([(-x) % q for x in c], V, q, 1)

# 4c. EX_W15B_NONCLIQUE_R0: V_{q,t} = {2,...,q-1,tq} is K_{q+1}-free, chi(V cup {1})=q+1, yet LRC_2 holds
for q in range(3, 13):
    for t in range(1, 7):
        Vqt = tuple(list(range(2, q)) + [t * q])
        check(1 not in Vqt and len(Vqt) == q - 1, 'Vqt props')
        if q >= 4 or t % 2 == 1:
            check(gcd(*Vqt) == 1, 'Vqt gcd=1')
        if t >= 2:
            E = set(Vqt) | {1}
            # Unique candidate (q+1)-clique with min 0 is {0} U E, which misses edge tq-1
            check((t * q - 1) not in E and q - 1 < t * q - 1 < t * q, 'Vqt K_{q+1}-free')
        t_lin = F(1, q) - F(1, 2 * t * q)
        check(all(oracle.dist_to_int(v * t_lin) >= F(1, q) for v in Vqt), 'Vqt L>=1/q')
        P = 2 * t * q
        c = [floor(q * n * t_lin) % q for n in range(P)]
        incs = {(c[(n + 1) % P] - c[n]) % q for n in range(P)}
        check(incs <= {0, 1}, 'Vqt LRC_2')
        check_lrc_forbid(c, Vqt, q, q - 1)

# Backtracking verification that {1,4,5,6} and {1,6,7,8} are NOT 4-colorable and K_5-free
def is_colorable_seg(E, q, N=30):
    c = [0] * N
    def bt(i):
        if i == N:
            return True
        for col in range(q):
            ok = True
            for v in E:
                if i >= v and c[i - v] == col:
                    ok = False
                    break
            if ok:
                c[i] = col
                if bt(i + 1):
                    return True
        return False
    return bt(1)

for m in (2, 3, 4):
    V = (2 * m, 2 * m + 1, 2 * m + 2)
    E = {1} | set(V)
    has_k5 = any(all(y - x in E for x, y in combinations((0,) + cb, 2)) for cb in combinations(sorted(E), 4))
    check(not has_k5 and not is_colorable_seg(tuple(sorted(E)), 4, N=25), ('q=4 nonclique', V))

# Verify V_{q,t} cup {1} fails q-coloring on [0..tq] directly for q=3..6, t=2..3
for q in range(3, 7):
    for t in (2, 3):
        E = tuple(list(range(1, q)) + [t * q])
        check(not is_colorable_seg(E, q, N=t * q + 1), ('Vqt non-q-col', q, t))

print(f'WAVE 15B OK: 9/9 W13A AUDITED, badic={badic_count} cases, dual/cutoff/girth/LRCk verified, DAG valid, 0 floats.')
PY
