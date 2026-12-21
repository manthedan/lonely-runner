"""Wave 41E independent cross-audit verifier for Wave 39B (wave39b_fable).

Run: python3 -OB verify.py   (exact int/Fraction only; stdlib + repo_ref/native/oracle.py).
AST-clean: zero binary floats, zero float()/eval()/exec(), zero assert.
"""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction as F
from functools import reduce
from itertools import combinations, product
from math import gcd

HERE = pathlib.Path(__file__).resolve().parent
NATIVE = next(
    (
        d
        for d in (
            HERE.parent / "repo_ref" / "native",
            HERE.parent / "native",
            HERE.parent.parent,
            HERE / "base_native",
        )
        if (d / "oracle.py").is_file() and (d / "claims.jsonl").is_file()
    ),
    None,
)
if NATIVE is None:
    raise SystemExit("native/ (oracle.py, claims.jsonl) not found")
sys.path.insert(0, str(NATIVE))
import oracle  # noqa: E402

WAVE = "wave41e"
H = F(1, 2)
Z = F(0)
FAIL6 = [
    ([1, 2, 3, 4, 6, 9], [2, 3, 4, 6]),
    ([1, 2, 3, 4, 7, 9], [2, 3, 4]),
    ([1, 2, 3, 4, 8, 12], [2, 3, 4, 8]),
    ([1, 3, 4, 5, 6, 9], [3, 4, 5, 6]),
    ([2, 3, 4, 5, 6, 9], [4, 6, 9]),
]
QUARTER = [1, 3, 4, 5, 7, 9, 11, 12]
SOURCE_CLAIMS = [
    "THM_W39B_ONE_DEFECT_FOLD",
    "THM_W39B_COLLISION_COUNT_MIN",
    "BARRIER_W39B_ZERO_SCALE_TWO_DEFECT",
    "FALSE_W39B_TWO_DEFECT_FOLD",
    "OPEN_W39B_DEFECT_NUMBER",
]


def req(cond, msg):
    if not cond:
        raise ValueError(msg)


def lcm(a, b):
    return a * b // gcd(a, b)


def dist_mod1(x):
    r = F(x) % 1
    return min(r, 1 - r)


def eval_f(V, al, t):
    return min(dist_mod1(v * t + a) for v, a in zip(V, al))


def L_exact(V, al):
    """Independent exact L(V;alpha) via peak points and opposite-slope branch crossings."""
    k = len(V)
    D = reduce(lcm, (F(a).denominator for a in al), 1)
    A = [int(F(a) * D) for a in al]
    best_n, best_d = -1, 1
    # Peaks of single runner: v_i t + a_i = m + 1/2  =>  t = (2mD + D - 2A_i) / (2 D v_i)
    for i in range(k):
        M = 2 * D * V[i]
        for m in range(V[i]):
            num = 2 * m * D + D - 2 * A[i]
            r = M
            for x in range(k):
                y = (V[x] * num + A[x] * 2 * V[i]) % M
                if 2 * y > M:
                    y = M - y
                if y < r:
                    r = y
                    if r * best_d <= best_n * M:
                        break
            if r * best_d > best_n * M:
                best_n, best_d = r, M
    # Opposite-slope crossings: (v_i + v_j) t = m - a_i - a_j
    for i in range(k):
        for j in range(i + 1, k):
            s = V[i] + V[j]
            M = D * s
            for m in range(s):
                num = m * D - A[i] - A[j]
                r = M
                for x in range(k):
                    y = (V[x] * num + A[x] * s) % M
                    if 2 * y > M:
                        y = M - y
                    if y < r:
                        r = y
                        if r * best_d <= best_n * M:
                            break
                if r * best_d > best_n * M:
                    best_n, best_d = r, M
    return F(best_n, best_d)


def top_peaks(V):
    L0 = L_exact(V, [Z] * len(V))
    k = len(V)
    cands = set()
    for i in range(k):
        for m in range(V[i]):
            cands.add(F(2 * m + 1, 2 * V[i]) % 1)
    for i in range(k):
        for j in range(i + 1, k):
            for m in range(V[i] + V[j]):
                cands.add(F(m, V[i] + V[j]) % 1)
    out = []
    for t in sorted(cands):
        if eval_f(V, [Z] * k, t) == L0:
            R = [V[i] for i in range(k) if (V[i] * t) % 1 == L0]
            Fl = [V[i] for i in range(k) if (V[i] * t) % 1 == 1 - L0]
            out.append((t, R, Fl))
    return L0, out


def phi_V(peaks, V, al):
    best = None
    for _, R, Fl in peaks:
        inner = None
        for vr in R:
            ir = V.index(vr)
            for vf in Fl:
                jf = V.index(vf)
                val = F(vf * al[ir] - vr * al[jf], vr + vf)
                if inner is None or val < inner:
                    inner = val
        if best is None or inner > best:
            best = inner
    return best


def centres_map(V, al):
    cm = {}
    for v, a in zip(V, al):
        fa = F(a)
        for m in range(v):
            p = ((m - fa) / v) % 1
            cm.setdefault(p, []).append(v)
    return cm


def keff_direct(V, al):
    return sum((F(1, min(vs)) for vs in centres_map(V, al).values()), Z)


def keff_layer_cake(V, al):
    k = len(V)
    req(all(V[i] < V[i + 1] for i in range(k - 1)), "speeds must be strictly increasing")
    total = Z
    seen = set()
    for m in range(k):
        v, a = V[m], F(al[m])
        for n in range(v):
            seen.add(((n - a) / v) % 1)
        w = F(1, v) - (F(1, V[m + 1]) if m + 1 < k else Z)
        req(w > 0, "positive layer-cake weight")
        total += w * len(seen)
    return total


def prime_factors(n):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


class Lcg:
    def __init__(self, seed):
        self.s = seed

    def below(self, n):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (self.s >> 33) % n

    def subset(self, hi, k):
        s = set()
        while len(s) < k:
            s.add(1 + self.below(hi))
        return sorted(s)


def half_vec(V, B):
    return [H if v in B else Z for v in V]


def unit_vec(k, idx, a):
    return [F(a) if i == idx else Z for i in range(k)]


def good_half(V, bits, p, q):
    k = len(V)
    for i in range(k):
        vi = V[i]
        M = 2 * q * vi
        lo = 2 * p * vi
        for n in range(vi):
            for sgn in (1, -1):
                num = 2 * q * n + sgn * 2 * p - q * bits[i]
                for j in range(k):
                    r = (V[j] * num + q * bits[j] * vi) % M
                    if r < lo or r > M - lo:
                        break
                else:
                    return True
    return False


def audit_step2_pointwise():
    pairs = 0
    for N in (120, 7, 11, 13):
        for xi in range(N):
            x = F(xi, N)
            for ai in range(N):
                a = F(ai, N)
                lhs = max(dist_mod1(x + a), dist_mod1(x - a))
                rhs = min(dist_mod1(x), H - dist_mod1(a))
                req(lhs >= rhs, ("step2 fail", N, x, a, lhs, rhs))
                pairs += 1
        # Check phi_0 and phi_{1/2} identities on (1/N)Z
        for xi in range(N):
            x = F(xi, N)
            req(max(dist_mod1(x), dist_mod1(x)) == dist_mod1(x), "phi_0")
            req(max(dist_mod1(x + H), dist_mod1(x - H)) == H - dist_mod1(x), "phi_half")
    # Explicit boundary identity 1/2 - ||a - 1/2|| == ||a||
    for N in (12, 15, 22):
        for ai in range(N):
            a = F(ai, N)
            req(H - dist_mod1(a - H) == dist_mod1(a), ("half shift dist", N, a))
    return pairs


def audit_steps3_5_fold():
    # k=1 edge cases
    for V in ([1], [5]):
        for b in (Z, H):
            for n in range(12):
                a = F(n, 12)
                Lval = L_exact(V, [b + a])
                req(Lval == H, ("k=1 L!=1/2", V, b, a, Lval))
                req(Lval >= min(F(1, 4), H, H), "k=1 floor")
                req(Lval >= min(H, H - dist_mod1(a)), "k=1 arc bound")
    # k=2 edge cases (1/(k+1) = 1/3 > 1/4)
    for V in ([1, 2], [2, 3], [3, 5]):
        L0 = L_exact(V, [Z, Z])
        req(L0 == oracle.exact_L(V)[0], "k=2 oracle")
        for j in range(2):
            for n in range(14):
                a = F(n, 14)
                al = unit_vec(2, j, a)
                Lh = L_exact(V, unit_vec(2, j, H))
                req(L_exact(V, al) >= min(F(1, 4), L0, Lh), ("k=2 fold", V, j, a))
    # EX_W39B_QUARTER_CAP
    Vcap = [2, 3, 4]
    req(L_exact(Vcap, [Z, Z, Z]) == F(1, 3), "cap L(0)")
    req(L_exact(Vcap, unit_vec(3, 1, H)) == F(1, 3), "cap L(e_3/2)")
    req(L_exact(Vcap, unit_vec(3, 1, F(1, 4))) == F(3, 10), "cap L(e_3/4)")
    req(F(1, 4) <= F(3, 10) < F(1, 3), "cap inequalities")
    for a in (F(1, 5), F(2, 9), F(1, 4), F(5, 18), F(3, 10)):
        req(L_exact(Vcap, unit_vec(3, 1, a)) >= min(F(1, 3), H - a), ("cap arc", a))
    # Global uniqueness of failing class on EX_W31A_HALF_K6 -> completes global circle minimality analytically
    for V, B in FAIL6:
        odd_count = sum(v % 2 for v in V)
        req(odd_count >= 2, ("need >=2 odd speeds", V))
        v_mod2 = tuple(v % 2 for v in V)
        fail_bits = tuple(1 if v in B else 0 for v in V)
        fail_twin = tuple((fail_bits[i] + v_mod2[i]) % 2 for i in range(6))
        fail_classes = set()
        for bits in product((0, 1), repeat=6):
            if not good_half(V, list(bits), 1, 7):
                fail_classes.add(min(bits, tuple((bits[i] + v_mod2[i]) % 2 for i in range(6))))
        req(len(fail_classes) == 1, ("unique failing class", V, fail_classes))
        # Flipping any single runner leaves the failing class and gives L >= 1/7 > 3/22
        for j in range(6):
            flipped = list(fail_bits)
            flipped[j] ^= 1
            req(tuple(flipped) != fail_bits and tuple(flipped) != fail_twin, "single flip leaves class")
            req(good_half(V, flipped, 1, 7), ("flipped must pass 1/7", V, j))
        # Origin single-half-defects all >= L(V) and L(V) <= 1/5 < 1/4 -> global circle min
        L0 = oracle.exact_L(V)[0]
        req(L0 == L_exact(V, [Z] * 6) <= F(1, 5), ("L0 EX_W31A_HALF_K6", V, L0))
        for j in range(6):
            Lh = L_exact(V, unit_vec(6, j, H))
            req(Lh >= L0, ("origin circle global min", V, j, Lh, L0))
    # Non-dyadic shifts (denominators 7, 11, 13, 15)
    nondyadic = 0
    for V, base in (
        ([1, 2, 3, 4, 6, 9], [Z] * 6),
        ([1, 2, 3, 4, 6, 9], half_vec([1, 2, 3, 4, 6, 9], [2, 3, 4, 6])),
        ([1, 2, 3, 5], [Z] * 4),
        ([1, 3, 4, 7], half_vec([1, 3, 4, 7], [3])),
        (QUARTER, [Z] * 8),
    ):
        Lb = L_exact(V, base)
        k = len(V)
        for j in range(min(k, 4)):
            Lbh = L_exact(V, [(base[i] + (H if i == j else Z)) % 1 for i in range(k)])
            for D in (7, 11, 13, 15):
                for n in (1, 2, D // 2, D - 1):
                    a = F(n, D)
                    al_p = [(base[i] + (a if i == j else Z)) % 1 for i in range(k)]
                    al_m = [(base[i] - (a if i == j else Z)) % 1 for i in range(k)]
                    Lp = L_exact(V, al_p)
                    Lm = L_exact(V, al_m)
                    req(Lp == Lm, ("nondyadic reflection", V, j, a))
                    req(Lp >= min(Lb, H - dist_mod1(a)), ("nondyadic fold beta", V, j, a))
                    req(Lp >= min(Lbh, dist_mod1(a)), ("nondyadic fold beta'", V, j, a))
                    req(Lp >= min(F(1, 4), Lb, Lbh), ("nondyadic floor", V, j, a))
                    nondyadic += 1
    return nondyadic


def exact_small_d_measure(V, al):
    """Verify lambda{f_alpha < d} == 2*d*k_eff(V;alpha) for d = d0 / 2."""
    cm = centres_map(V, al)
    pts = sorted(cm.keys())
    m_map = {p: min(cm[p]) for p in pts}
    d0 = None
    n = len(pts)
    for i in range(n):
        p = pts[i]
        q = pts[(i + 1) % n]
        gap = (q - p) % 1 if n > 1 else F(1)
        cand = gap / (F(2, m_map[p]) + F(2, m_map[q]))
        if d0 is None or cand < d0:
            d0 = cand
    d = d0 / 2
    intervals = sorted(((p - d / m_map[p]) % 1, 2 * d / m_map[p]) for p in pts)
    # Check pairwise disjointness on circle
    for i in range(n):
        s1, w1 = intervals[i]
        s2, _ = intervals[(i + 1) % n]
        if n > 1:
            req(((s2 - s1) % 1) > w1, ("arcs overlap at d0/2", V, al))
    meas = sum((w for _, w in intervals), Z)
    req(meas == 2 * d * keff_direct(V, al), ("small-d measure mismatch", V, al))


def audit_steps6_8_collision():
    rng = Lcg(41005)
    # Non-dyadic rational stress tests (denominators 7, 11, 13, 15, 17, 19, 23, 35, 77, lcm(V))
    denoms = (7, 11, 13, 15, 17, 19, 23, 35, 77)
    rat_tests = 0
    for _ in range(500):
        k = 2 + rng.below(5)
        V = rng.subset(20, k)
        D = denoms[rng.below(len(denoms))] if rng.below(5) else reduce(lcm, V)
        al = [F(rng.below(D), D) for _ in V]
        kd = keff_direct(V, al)
        kl = keff_layer_cake(V, al)
        req(kd == kl, ("layer-cake mismatch", V, al, kd, kl))
        k0 = keff_direct(V, [Z] * k)
        req(k0 == oracle.exact_k_eff(V), ("oracle k_eff mismatch", V))
        req(kd >= k0, ("k_eff minimality fail", V, al))
        if rat_tests < 40:
            exact_small_d_measure(V, al)
        for m in range(1, k + 1):
            req(len(centres_map(V[:m], al[:m])) >= len(centres_map(V[:m], [Z] * m)), ("prefix union", V, al, m))
        rat_tests += 1

    # Irrational-mimicking shifts in (Q/Z) + Q*sqrt(2) + Q*sqrt(3) + Q*sqrt(5)
    # Two points agree mod 1 iff their irrational triples match AND their Q/Z parts match.
    irr_tests = 0
    for _ in range(300):
        k = 2 + rng.below(6)
        V = rng.subset(24, k)
        # Assign each runner an irrational offset class (c2, c3, c5) in Q^3 plus rational shift
        pool = [(Z, Z, Z), (F(1), Z, Z), (Z, F(1), Z), (Z, Z, F(1))]
        # Because v_i p + (q_i + c_i . s) in Z => p = (m - q_i)/v_i - (c_i/v_i) . s
        union_pts = set()
        union_0 = set()
        for v in V:
            tag = pool[rng.below(len(pool))]
            q = F(rng.below(15), 15)
            ir = (tag[0] / v, tag[1] / v, tag[2] / v)
            for m in range(v):
                union_pts.add((ir, (F(m) - q) / v % 1))
                union_0.add(F(m, v))
        req(len(union_pts) >= len(union_0), ("irrational coset compression", V))
        # Also test full k_eff layer-cake inequality for irrational-mimicking shifts
        seen = set()
        k_irr = Z
        for m in range(k):
            v = V[m]
            tag = pool[rng.below(len(pool))]
            q = F(rng.below(11), 11)
            ir = (tag[0] / v, tag[1] / v, tag[2] / v)
            for n in range(v):
                seen.add((ir, (F(n) - q) / v % 1))
            w = F(1, v) - (F(1, V[m + 1]) if m + 1 < k else Z)
            k_irr += w * len(seen)
        req(k_irr >= oracle.exact_k_eff(V), ("irrational k_eff minimality", V))
        irr_tests += 1

    # Step-by-step prime-box fiber compression verification
    box_tests = 0
    for _ in range(50):
        V = rng.subset(18, 4)
        D = (6, 10, 12, 15, 30)[rng.below(5)]
        al = [F(rng.below(D), D) for _ in V]
        N = reduce(lcm, (D * v for v in V))
        pf = prime_factors(N)
        mods = [p ** e for p, e in sorted(pf.items())]
        # Represent each coset as list of frozensets, one per prime factor mod p^e
        boxes = []
        for v, a in zip(V, al):
            x = int((-a / v % 1) * N)
            step = N // v
            b = []
            for p, e in sorted(pf.items()):
                pe = p ** e
                # Subgroup of Z/peZ of size gcd(v, pe)
                h_size = gcd(v, pe)
                h_step = pe // h_size
                b.append(frozenset((x + t * h_step) % pe for t in range(h_size)))
            boxes.append(b)
        def union_size(cur_boxes):
            pts = set()
            for b in cur_boxes:
                for tup in product(*b):
                    pts.add(tup)
            return len(pts)
        prev = union_size(boxes)
        for pi, (p, e) in enumerate(sorted(pf.items())):
            pe = p ** e
            new_boxes = []
            for v, b in zip(V, boxes):
                h_size = gcd(v, pe)
                h_step = pe // h_size
                nb = list(b)
                nb[pi] = frozenset((t * h_step) % pe for t in range(h_size))
                new_boxes.append(nb)
            nxt = union_size(new_boxes)
            req(nxt <= prev, ("prime compression increased union", V, al, p, prev, nxt))
            prev = nxt
            boxes = new_boxes
        req(prev == len(centres_map(V, [Z] * len(V))), "final box != H union")
        box_tests += 1

    # Non-cyclic counterexamples: (Z/2)^2 (4 vs 3) and (Z/3)^2 (9 vs 7)
    z2 = [(0, 0), (1, 0), (0, 1), (1, 1)]
    h2 = [{(0, 0), g} for g in z2[1:]]
    s2 = [h2[0], h2[1], {(1, 0), (0, 1)}]
    req(len(set().union(*h2)) == 4 and len(set().union(*s2)) == 3, "Klein four-group")
    gens3 = [(1, 0), (0, 1), (1, 1), (1, 2)]
    h3 = [frozenset(((t * gx) % 3, (t * gy) % 3) for t in range(3)) for gx, gy in gens3]
    # Shift <1,1> by (1,0) and <1,2> by (1,0) -> check union avoids (0,2) and (2,2)? Compute directly.
    s3 = [
        h3[0],
        h3[1],
        frozenset(((1 + p[0]) % 3, p[1]) for p in h3[2]),  # {(1,0),(2,1),(0,2)}
        frozenset(((2 + p[0]) % 3, p[1]) for p in h3[3]),  # {(2,0),(0,1),(1,2)}
    ]
    req(len(set().union(*h3)) == 9 and len(set().union(*s3)) == 7, ("(Z/3)^2", len(set().union(*s3))))
    return rat_tests, irr_tests, box_tests


def audit_steps9_11():
    exp_k0 = [F(11, 3), F(88, 21), F(11, 3), F(253, 60), F(119, 30)]
    exp_kf = [F(50, 9), F(362, 63), F(11, 2), F(256, 45), F(241, 45)]
    exp_c = [2, 3, 2, 2, 3]
    exp_eq = [8, 8, 4, 8, 8]
    exp_inv = [F(3, 22), F(21, 176), F(3, 22), F(30, 253), F(15, 119)]
    exp_L0 = [F(1, 5), F(1, 5), F(1, 5), F(2, 13), F(1, 5)]
    for (V, B), k0, kf, c, eq_exp, inv_e, l0_e in zip(FAIL6, exp_k0, exp_kf, exp_c, exp_eq, exp_inv, exp_L0):
        al = half_vec(V, B)
        req(keff_direct(V, [Z] * 6) == k0 == oracle.exact_k_eff(V), ("k0", V))
        req(keff_direct(V, al) == kf, ("kf", V))
        req(F(1, 2) / k0 == inv_e <= F(3, 22) < F(1, 7), ("1/(2 k_eff)", V))
        req(L_exact(V, [Z] * 6) == l0_e == oracle.exact_L(V)[0], ("L0", V))
        req(L_exact(V, al) == F(3, 22), ("L_fail", V))
        req(max(len(vs) for vs in centres_map(V, al).values()) == c, ("collision num", V))
        eq_got = 0
        moved_sets = []
        L_vals = set()
        for bits in product((0, 1), repeat=6):
            ah = [F(b, 2) for b in bits]
            kv = keff_direct(V, ah)
            req(kv >= k0, ("half keff min", V, bits))
            if kv == k0:
                eq_got += 1
                moved_sets.append(tuple(V[i] for i in range(6) if bits[i]))
                if V == [1, 2, 3, 4, 6, 9]:
                    L_vals.add(L_exact(V, ah))
        req(eq_got == eq_exp, ("eq count", V, eq_got, eq_exp))
        if V == [1, 2, 3, 4, 6, 9]:
            req(set(moved_sets) == {tuple(s) for s in [[], [1], [3], [9], [1, 3], [1, 9], [3, 9], [1, 3, 9]]}, "moved 123469")
            req(L_vals == {F(1, 5), F(1, 4)}, ("L_vals 123469", L_vals))
    # Step 10: top peaks, Phi_V, strict saddle axes, and exact two-defect values
    V1 = [1, 2, 4]
    L1, p1 = top_peaks(V1)
    req(L1 == F(1, 3) and p1 == [(F(1, 3), [1, 4], [2]), (F(2, 3), [2], [1, 4])], ("peaks 124", L1, p1))
    req([L_exact(V1, [x, y, Z]) for x, y in product((Z, H), repeat=2)] == [F(1, 3)] * 4, "corners 124")
    for n in (12, 48, 1000):
        for sgn in (1, -1):
            e = F(sgn, n)
            req(phi_V(p1, V1, [e, e, Z]) == -abs(e) / 3, "phi 124")
            req(L_exact(V1, [e, e, Z]) == F(1, 3) - abs(e) / 3, ("L 124 saddle", e))
            req(L_exact(V1, [Z, e, Z]) == F(1, 3) + abs(e) / 3, ("L 124 up", e))
            req(L_exact(V1, [e, Z, Z]) == F(1, 3) and L_exact(V1, [Z, Z, e]) == F(1, 3), ("L 124 flat", e))
    V2 = [1, 2, 3, 5]
    L2, p2 = top_peaks(V2)
    req(L2 == F(1, 4) and p2 == [(F(1, 4), [1, 5], [3]), (F(3, 4), [3], [1, 5])], ("peaks 1235", L2, p2))
    req([L_exact(V2, [x, Z, y, Z]) for x, y in product((Z, H), repeat=2)] == [F(1, 4), F(1, 3), F(2, 7), F(1, 4)], "corners 1235")
    for n in (24, 48, 1000):
        for sgn in (1, -1):
            e = F(sgn, n)
            req(phi_V(p2, V2, [e, Z, e, Z]) == -abs(e) / 2, "phi 1235")
            req(L_exact(V2, [e, Z, e, Z]) == F(1, 4) - abs(e) / 2, ("L 1235 saddle", e))
            req(L_exact(V2, [Z, Z, e, Z]) == F(1, 4) + abs(e) / 4, ("L 1235 up", e))
            req(L_exact(V2, [e, Z, Z, Z]) == F(1, 4) and L_exact(V2, [Z, e, Z, Z]) == F(1, 4) and L_exact(V2, [Z, Z, Z, e]) == F(1, 4), ("L 1235 flat", e))
    v12 = L_exact(V2, [F(1, 12), Z, F(1, 12), Z])
    req(v12 == F(17, 72) and F(1, 5) <= v12 < F(1, 4), ("17/72 witness", v12))
    # Step 11: 1/k floor witness and [k] k<=16 single-half-defect check
    req(L_exact([1, 2, 4], unit_vec(3, 2, H)) == F(3, 10) < F(1, 3), "1/k witness")
    for k in range(1, 17):
        Vk = list(range(1, k + 1))
        for j in range(k):
            req(good_half(Vk, [int(i == j) for i in range(k)], 1, k + 1), ("[k] single half defect", k, j))
    # Small gcd-1 boxes independently spot-verified
    for k, N in ((3, 20), (4, 16)):
        for V in combinations(range(1, N + 1), k):
            if reduce(gcd, V) != 1:
                continue
            for j in range(k):
                req(good_half(V, [int(i == j) for i in range(k)], 1, k + 1), ("box single half defect", V, j))
    return v12


def audit_source_manifest():
    src = HERE.parent / "wave39b_fable"
    mp = src / "manifest.json"
    if not mp.is_file():
        return "not colocated"
    data = json.loads(mp.read_text("utf-8"))
    for name, digest in data["files"].items():
        got = hashlib.sha256((src / name).read_bytes()).hexdigest()
        req(got == digest, ("wave39b_fable sha256 mismatch", name, got, digest))
    return "5/5 exact SHA256"


def audit_merged_dag():
    claims = [json.loads(x) for x in (HERE / "delta_claims.jsonl").read_text("utf-8").splitlines() if x.strip()]
    objs = json.loads((HERE / "delta_objects.yaml").read_text("utf-8"))
    req([c["id"] for c in claims] == SOURCE_CLAIMS, "claim id list mismatch")
    for c in claims:
        req(c["evidence_paths"] == [
            "native/replays/wave39b_fable/blueprint.md",
            "native/replays/wave39b_fable/reproduce.sh",
            "native/replays/wave41e/blueprint.md",
            "native/replays/wave41e/reproduce.sh",
        ], ("evidence_paths mismatch", c["id"]))
    for o in objs["objects"]:
        req(o["status"] == "audited" and "evidence_paths" not in o, ("object card", o["id"]))
    for ex in objs["counterexamples"]:
        req("evidence_paths" not in ex and "status" not in ex, ("counterexample card", ex["id"]))
    base_claims = (NATIVE / "claims.jsonl").read_text("utf-8")
    base_rows = {json.loads(x)["id"]: json.loads(x) for x in base_claims.splitlines() if x.strip()}
    base_objs = json.loads((NATIVE / "objects.yaml").read_text("utf-8"))
    base_obj_ids = {o["id"] for sec in base_objs.values() for o in sec}
    new_obj_ids = {o["id"] for sec in objs.values() for o in sec}
    already_claims = set(SOURCE_CLAIMS) & set(base_rows.keys())
    already_objs = new_obj_ids & base_obj_ids
    with tempfile.TemporaryDirectory() as td:
        tp = pathlib.Path(td)
        shutil.copy(NATIVE / "query_graph.py", tp / "query_graph.py")
        if already_claims or already_objs:
            req(already_claims == set(SOURCE_CLAIMS), ("partial claim collision", sorted(already_claims)))
            req(already_objs == new_obj_ids, ("partial object collision", sorted(already_objs)))
            for c in claims:
                req(base_rows[c["id"]] == c, ("merged claim mismatch", c["id"]))
            (tp / "claims.jsonl").write_text(base_claims, "utf-8")
        else:
            (tp / "claims.jsonl").write_text(
                base_claims.rstrip("\n") + "\n" + "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in claims),
                "utf-8",
            )
            for sec in ("objects", "counterexamples"):
                base_objs[sec].extend(objs.get(sec, []))
        (tp / "objects.yaml").write_text(json.dumps(base_objs, indent=2, ensure_ascii=False), "utf-8")
        run = subprocess.run(
            [sys.executable, "-OB", str(tp / "query_graph.py"), "--validate", "--assurance", "--dir", str(tp)],
            capture_output=True,
            text=True,
        )
        req(run.returncode == 0, ("query_graph failed", run.stdout[-800:], run.stderr[-800:]))
        lines = run.stdout.splitlines()
        for cid in ("THM_W39B_ONE_DEFECT_FOLD", "THM_W39B_COLLISION_COUNT_MIN", "BARRIER_W39B_ZERO_SCALE_TWO_DEFECT"):
            req(f"unconditional: {cid}" in lines, ("claim not unconditional", cid))
        return lines[0], lines[1]


def audit_self_manifest():
    mp = HERE / "manifest.json"
    if not mp.is_file():
        return "pending"
    data = json.loads(mp.read_text("utf-8"))
    req(data["wave_id"] == WAVE, "wave_id mismatch")
    for name, digest in data["files"].items():
        got = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
        req(got == digest, ("wave41e sha256 mismatch", name, got, digest))
    return f"{len(data['files'])} files"


if __name__ == "__main__":
    print("source manifest:", audit_source_manifest())
    print("step2 pointwise pairs:", audit_step2_pointwise())
    print("steps3-5 non-dyadic fold tests (+k=1,2,cap,EX_W31A_HALF_K6 global):", audit_steps3_5_fold())
    print("steps6-8 collision (rational, irrational, prime-box):", *audit_steps6_8_collision())
    print("steps9-11 exact audit, two-defect witness =", audit_steps9_11())
    d0, d1 = audit_merged_dag()
    print("merged DAG:", d0)
    print("assurance:", d1)
    print("self manifest:", audit_self_manifest())
    print("WAVE 41E AUDIT OK")
