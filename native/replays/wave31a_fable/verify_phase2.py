#!/usr/bin/env python3
"""Wave 31A Phase 2 exact replay: half-integer (2-torsion) and m-torsion shifts of the lonely runner.

L_half(V) = min over alpha in {0,1/2}^k of L(V;alpha);  L^(m)(V) = min over alpha in ((1/m)Z/Z)^k.
Exact int/Fraction only (no binary floats). Run: python3 -OB verify_phase2.py [--deep]
Reuses L_alpha and the schema check from the untouched Phase 1 verify.py, and ../native/oracle.py.
--deep widens the boxes (5-sets in [1,36], 6-sets in [1,26], 7-sets in [1,18], 8-sets in [1,16], [k] to 20; about 30 s more).
"""
import sys
from fractions import Fraction as Fr
from functools import reduce
from itertools import combinations, product
from math import gcd, lcm

sys.dont_write_bytecode = True
import verify as p1  # noqa: E402  (Phase 1 module: L_alpha, check, oracle, s8_schema)

check, L_alpha, oracle, HALF, dist = p1.check, p1.L_alpha, p1.oracle, p1.HALF, p1.dist


def half(bits):
    """Shift vector with alpha_i = 1/2 exactly on the runners flagged 1 (the set B); the rest (A) start at 0."""
    return [Fr(b, 2) for b in bits]


# ---------- N1: integer decision for half-integer shifts ----------

def good_exists(V, bits, p, q):
    """Is there t with ||v_i t + bits_i/2|| >= p/q for all i? A nonempty good set has an arc endpoint; t -> -t halves them."""
    k = len(V)
    for i in range(k):
        vi = V[i]
        M = 2 * q * vi
        lo = 2 * p * vi
        hi = M - lo
        for n in range(vi // 2 + 2):
            for sgn in (1, -1):
                num = 2 * q * n + sgn * 2 * p - q * bits[i]  # t = num / (2 q v_i)
                for j in range(k):
                    r = (V[j] * num + q * bits[j] * vi) % M
                    if r < lo or r > hi:
                        break
                else:
                    return True
    return False


def failing_classes(V):
    """Half-integer shifts with L(V;alpha) < 1/(k+1), one per class of the gauge t -> t+1/2 (bits ~ bits + V mod 2)."""
    k = len(V)
    piv = next((i for i in range(k) if V[i] % 2), None)
    return [bits for bits in product((0, 1), repeat=k)
            if not (piv is not None and bits[piv]) and not good_exists(V, bits, 1, k + 1)]


def box(N, k):
    return [list(V) for V in combinations(range(1, N + 1), k) if reduce(gcd, V) == 1]


# ---------- N2: bitmask engine for m-torsion shifts ----------

def comb_masks(V, q, m):
    """Open bad arcs at d = 1/q on the doubled grid 1/(2 m q lcm V): even bits are grid points, odd bits open cells."""
    Lam = reduce(lcm, V)
    W = 2 * m * q * Lam
    full = (1 << W) - 1
    out = []
    for v in V:
        w = Lam // v
        ln = 4 * m * w - 1
        row = []
        for a in range(m):
            M = 0
            for n in range(v):
                lo = (2 * ((m * q * n - q * a) * w - m * w) + 1) % W
                seg = ((1 << ln) - 1) << lo
                M |= (seg & full) | (seg >> W)
            row.append(M)
        out.append(row)
    return out, full


def torsion_cover(V, m):
    """Some a in (Z/m)^k with L(V; a/m) < 1/(k+1), or None. Exhaustive up to the time-shift gauge and t -> -t."""
    k = len(V)
    ms, full = comb_masks(V, k + 1, m)
    piv = next((i for i in range(k) if gcd(V[i], m) == 1), None)
    order = sorted(range(k), key=lambda i: (i != piv, -V[i]))
    cap = [0] * (k + 1)
    for j in range(k - 1, -1, -1):
        cap[j] = cap[j + 1] + ms[order[j]][0].bit_count()
    a = [0] * k
    sym = 1 if piv is not None else 0  # depth at which a ~ -a is used

    def rec(j, U):
        if j == k:
            return U == 0
        if U.bit_count() > cap[j]:
            return False
        i = order[j]
        rng = (0,) if (j == 0 and piv is not None) else (range(m // 2 + 1) if j == sym else range(m))
        for x in rng:
            a[i] = x
            if rec(j + 1, U & ~ms[i][x]):
                return True
        return False

    return tuple(a) if rec(0, full) else None


# ---------- data ----------

HALF6 = [  # (V, B = runners started at 1/2, L(V))
    ([1, 2, 3, 4, 6, 9], [2, 3, 4, 6], "1/5"),
    ([1, 2, 3, 4, 7, 9], [2, 3, 4], "1/5"),
    ([1, 2, 3, 4, 8, 12], [2, 3, 4, 8], "1/5"),
    ([1, 3, 4, 5, 6, 9], [3, 4, 5, 6], "2/13"),
    ([2, 3, 4, 5, 6, 9], [4, 6, 9], "1/5"),
]
HALF8 = [  # (V, B, L(V;alpha), L(V))
    ([1, 3, 4, 5, 6, 7, 9, 11], [3, 4, 5, 6, 7], "3/28", "2/15"),
    ([1, 2, 3, 4, 6, 8, 10, 15], [2, 3, 4, 6, 8, 10], "5/46", "1/6"),
    ([1, 2, 3, 4, 8, 11, 12, 16], [2, 3, 4, 8, 16], "1/10", "1/5"),
]
TORSION = [  # (V, minimal failing m, witness numerators, exact L at the witness)
    ([1, 2, 3, 4, 5], 17, (0, 8, 9, 7, 2), "11/68"),
    ([1, 2, 3, 4, 5, 6], 15, (0, 6, 5, 6, 7, 4), "23/165"),
    ([2, 3, 4, 5, 6, 8], 17, (0, 9, 7, 8, 8, 4), "26/187"),
]
FIVE_FAILING_M = [17, 19] + list(range(23, 49))


def bits_of(V, B):
    return tuple(1 if v in B else 0 for v in V)


# ---------- checks ----------

def s1_coset_dictionary():
    """1 - 2 L(V;alpha) = min over n = sigma mod 2 of max_{i<j} |n_i v_j - n_j v_i|/(v_i+v_j), sigma = 1 - 2 alpha."""
    n_checked = 0
    for V in ([1, 2], [2, 3], [1, 2, 3], [1, 3, 4], [2, 3, 5], [1, 3, 5], [1, 2, 3, 4]):
        k = len(V)
        par = tuple(v % 2 for v in V)
        for bits in product((0, 1), repeat=k):
            sigma = tuple(1 - b for b in bits)
            L = L_alpha(V, half(bits))
            best = None
            for nn in product(*[range(-1, v + 1) for v in V]):
                n = [2 * nn[i] + sigma[i] for i in range(k)]
                cur = max(Fr(abs(n[i] * V[j] - n[j] * V[i]), V[i] + V[j]) for i in range(k) for j in range(i + 1, k))
                if best is None or cur < best:
                    best = cur
            check(1 - 2 * L == best, f"coset dictionary {V} {bits}")
            twin = tuple((b + p) % 2 for b, p in zip(bits, par))
            check(L_alpha(V, half(twin)) == L, f"gauge t->t+1/2 {V} {bits}")
            check((L == HALF) == (sigma == (0,) * k or sigma == par), f"trivial classes {V} {bits}")
            n_checked += 1
    # the minimum lives in the dual coset pi(sigma/2) + L_0, not in the relation lattice Lambda_v:
    # V = {1,2}: Lambda_v = Z(2,-1), odd coset = odd multiples, K_v-gauge of (2,-1) is 10/3, but 1 - 2 L(V) = 1/3.
    V, b = [1, 2], (2, -1)
    check(b[0] * V[0] + b[1] * V[1] == 0 and (b[0] + b[1]) % 2 == 1, "relation vector")
    check(Fr(2 * abs(b[0] * V[1] - b[1] * V[0]), V[0] + V[1]) == Fr(10, 3) and 1 - 2 * p1.L0(V) == Fr(1, 3), "primal coset is wrong")
    return n_checked


def s2_comb_identity():
    """B_v^(1/2)(d) = B_2v(2d) minus B_v(d) for 0 < d < 1/4, and it fails on the boundary at d = 1/4."""
    n = 0
    for v in (1, 2, 3, 5):
        for d in (Fr(1, 5), Fr(1, 7), Fr(3, 14), Fr(6, 25)):
            den = 4 * v * d.denominator
            for a in range(den):
                t = Fr(a, den)
                check((dist(v * t + HALF) <= d) == (dist(2 * v * t) <= 2 * d and dist(v * t) > d), f"comb identity {v} {d} {t}")
                n += 1
        t = Fr(1, 4 * v)
        check(dist(v * t + HALF) <= Fr(1, 4) and not (dist(v * t) > Fr(1, 4)), "boundary at d = 1/4")
    return n


def s3_floors():
    """L^(m)(V) >= L(V)/m.  Equal 2-adic valuation forces L(V;alpha) >= 1/4 on half-integer shifts, sharp on {1,3,5,7}."""
    n = 0
    for V in box(6, 3):
        L = p1.L0(V)
        for m in (2, 3):
            mn = min(L_alpha(V, [Fr(x, m) for x in a]) for a in product(range(m), repeat=3))
            check(L / m <= mn <= L, f"torsion floor {V} {m}")
            n += 1
    odds = [1, 3, 5, 7, 9, 11]
    for k in (2, 3, 4):
        for V0 in combinations(odds, k):
            for scale in (1, 2, 4):
                V = [scale * v for v in V0]
                t = Fr(1, 4 * scale)
                for bits in product((0, 1), repeat=k):
                    check(all(dist(v * t + Fr(b, 2)) == Fr(1, 4) for v, b in zip(V, bits)), f"quarter time {V}")
                n += 1
    lh = min(L_alpha([1, 3, 5, 7], half(bits)) for bits in product((0, 1), repeat=4))
    check(lh == Fr(1, 4) and p1.L0([1, 3, 5, 7]) == HALF, "L_half({1,3,5,7}) = 1/4 = L/2")
    return n


def s4_range(deep):
    """L_half([k]) = 1/(k+1): explicit proof time for k = 1 mod 4, exhaustive for k <= 16 (20 with --deep)."""
    for k in (5, 9, 13):
        h, q = (k + 1) // 2, k + 1
        for bits in product((0, 1), repeat=k):
            e = bits[h - 1]  # use t = 1/(k+1) + e/2: it moves runner h (odd) to the set A
            ok = all(q * oracle.dist_to_int(Fr(i, q) + Fr(e * i + bits[i - 1], 2)) >= 1 for i in range(1, k + 1))
            check(ok, f"proof time fails on [{k}] {bits}")
    top = 20 if deep else 16
    for k in range(2, top + 1):
        V = list(range(1, k + 1))
        check(not failing_classes(V) and p1.L0(V) == Fr(1, k + 1), f"[{k}] has a half-integer shift below 1/(k+1)")
    return top


def s5_boxes(deep):
    """Half-integer shifts: no failure for k <= 5 and k = 7 on the boxes; exactly five 6-sets fail, all at 3/22."""
    sizes = {3: 20, 4: 16, 5: 36 if deep else 20, 6: 26 if deep else 14, 7: 18 if deep else 13, 8: 16 if deep else 13}
    fails = {}
    for k, N in sizes.items():
        fails[k] = [(V, failing_classes(V)) for V in box(N, k)]
        fails[k] = [(V, c) for V, c in fails[k] if c]
    check(not fails[3] and not fails[4] and not fails[5] and not fails[7], "unexpected failure for k in {3,4,5,7}")
    check([V for V, _ in fails[6]] == [r[0] for r in HALF6], f"6-box failures {fails[6]}")
    for (V, B, L), (_, classes) in zip(HALF6, fails[6]):
        bits = bits_of(V, B)
        twin = tuple((b + v) % 2 for b, v in zip(bits, V))
        check(len(classes) == 1 and classes[0] in (bits, twin), f"failing class {V}")
        check(L_alpha(V, half(bits)) == Fr(3, 22) < Fr(1, 7) <= p1.L0(V) == Fr(L), f"value {V}")
    check(Fr(1, 7) - Fr(3, 22) == Fr(1, 154), "gap")
    # twin gauge of the minimal witness: runner 3 alone starts at 0, the other five at 1/2
    check(L_alpha([1, 2, 3, 4, 6, 9], half((1, 1, 0, 1, 1, 1))) == Fr(3, 22), "single-runner form")
    want8 = [r[0] for r in HALF8] if deep else [HALF8[0][0]]
    check(sorted(V for V, _ in fails[8]) == sorted(want8), f"8-box failures {fails[8]}")
    for V, B, val, L in HALF8:
        check(L_alpha(V, half(bits_of(V, B))) == Fr(val) < Fr(1, 9) <= p1.L0(V) == Fr(L), f"8-set {V}")
    return {k: (N, len(box(N, k))) for k, N in sizes.items()}


def s6_torsion(deep):
    """Smallest m with L^(m)(V) < 1/(k+1): 17 on [5], 15 on [6], 17 on {2,3,4,5,6,8}; 2 on the five 6-sets."""
    for V in ([1, 2, 3], [1, 2, 4], [2, 3, 5], [1, 2, 3, 4]):  # bitmask engine against exact L_alpha
        k = len(V)
        for m in (2, 3, 5):
            ms, full = comb_masks(V, k + 1, m)
            for a in product(range(m), repeat=k):
                U = full
                for i, x in enumerate(a):
                    U &= ~ms[i][x]
                check((U == 0) == (L_alpha(V, [Fr(x, m) for x in a]) < Fr(1, k + 1)), f"mask engine {V} {m} {a}")
    for V, m0, a, val in TORSION:
        k = len(V)
        check(L_alpha(V, [Fr(x, m0) for x in a]) == Fr(val) < Fr(1, k + 1), f"torsion witness {V}")
        for m in range(2, m0):
            check(torsion_cover(V, m) is None, f"{V} already fails at m = {m}")
        check(torsion_cover(V, m0) is not None, f"{V} search misses m = {m0}")
    for V, B, _ in HALF6:
        check(torsion_cover(V, 2) is not None, f"2-torsion {V}")
    if deep:
        check([m for m in range(2, 49) if torsion_cover([1, 2, 3, 4, 5], m)] == FIVE_FAILING_M, "[5] failing orders")
    return [(r[0], r[1], r[3]) for r in TORSION]


def s7_schema():
    native, cards, objs = p1.s8_schema()
    text = (p1.HERE / "delta_claims.jsonl").read_text(encoding="utf-8") + (p1.HERE / "delta_objects.yaml").read_text(encoding="utf-8")
    need = ("THM_W31A_HALF_COSET_DICTIONARY", "FALSE_W31A_CHARACTER_COSET_PRIMAL", "FALSE_W31A_HALF_LRC",
            "BARRIER_W31A_REFLECTION_SYMMETRY", "THM_W31A_HALF_SURVIVAL", "THM_W31A_TORSION_ORDER", "OPEN_W31A_HALF_RANGE",
            "OBJ_W31A_LHALF", "EX_W31A_HALF_K6", "EX_W31A_HALF_K8", "EX_W31A_TORSION_WITNESSES", "EX_W31A_CHARACTER_12")
    check(all(text.count(x) >= 1 for x in need), "missing Phase 2 card")
    check(native >= 649, "native claim graph shrank below 674f37db")
    return native, cards, objs


def main():
    deep = "--deep" in sys.argv[1:]
    print("P2-S1 coset dictionary: %d half-integer shifts agree; relation-lattice version refuted on {1,2}" % s1_coset_dictionary())
    print("P2-S2 comb identity: %d points, exact for d < 1/4" % s2_comb_identity())
    print("P2-S3 floors: %d cases of L^(m) >= L/m and of the 1/4 floor" % s3_floors())
    print("P2-S4 range: L_half([k]) = 1/(k+1) for all k <= %d; proof time checked on k = 5, 9, 13" % s4_range(deep))
    sizes = s5_boxes(deep)
    print("P2-S5 boxes (k: N, sets): %s; failures only at k=6 (five sets, all 3/22 < 1/7) and k=8"
          % ", ".join("%d: [1,%d] %d" % (k, N, n) for k, (N, n) in sizes.items()))
    print("P2-S6 minimal failing torsion order: %s" % "; ".join("%s m=%d L=%s" % r for r in s6_torsion(deep)))
    print("P2-S7 schema: native claims %d, delta claims %d, delta objects %d" % s7_schema())
    print("WAVE31A PHASE2 VERIFY OK")


if __name__ == "__main__":
    main()
