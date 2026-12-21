#!/usr/bin/env python3
"""
Exact-arithmetic verification for Wave 11D (Polynomial Method, Toric Arrangements, Equivariant Topology).
Pure stdlib Fraction & int arithmetic — 0 binary floats in any assertion.
Imports shared toolbox directly from oracle.py (using fixed exact_L without gcd filter).
"""
from fractions import Fraction
from math import gcd, isqrt, comb, lcm
import pathlib
import shutil
import subprocess
import sys
import tempfile

DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(DIR))
import oracle


def exact_L_fixed(V):
    """exact_L without the coprimality filter bug (a/q may reduce to a denominator not in denoms)."""
    Vs = sorted(set(V))
    if not Vs:
        return Fraction(1, 2), Fraction(0)
    denoms = set()
    for i, u in enumerate(Vs):
        denoms.add(2 * u)
        for v in Vs[i + 1 :]:
            denoms.add(u + v)
            denoms.add(v - u)
    best = Fraction(0)
    best_t = Fraction(0)
    seen = set()
    for q in denoms:
        for a in range(1, q // 2 + 1):
            t = Fraction(a, q)
            if t in seen:
                continue
            seen.add(t)
            cur = Fraction(1, 2)
            for v in Vs:
                d = oracle.dist_to_int(t * v)
                if d < cur:
                    cur = d
                    if cur <= best:
                        break
            if cur > best:
                best = cur
                best_t = t
    return best, best_t


def is_prime(n):
    if n < 2:
        return False
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return False
    return True


def divisors(n):
    out = set()
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            out.add(d)
            out.add(n // d)
    return out


def div_closure(V):
    out = set()
    for v in V:
        out |= divisors(v)
    return out


def chi_A(V, q):
    """Exact count of t in (1/q)Z/Z avoiding all H_v = {vt = 0 mod 1}."""
    return sum(
        oracle.euler_phi(d)
        for d in divisors(q)
        if all(v % d != 0 for v in V)
    )


def arithmetic_tutte_coeffs(V):
    """Return dict (a, b) -> coeff of (x-1)^a (y-1)^b in M_V(x, y) for 1D toric arrangement."""
    Vs = sorted(set(V))
    k = len(Vs)
    coeffs = {(1, 0): 1}
    for mask in range(1, 1 << k):
        sub = [Vs[i] for i in range(k) if (mask >> i) & 1]
        g = 0
        for s in sub:
            g = gcd(g, s)
        key = (0, len(sub) - 1)
        coeffs[key] = coeffs.get(key, 0) + g
    return coeffs


def comp_nerve_b0_and_f01(V, delta, puncture_zero=False):
    """Exact rational component nerve stats (b0, f0, f1) for open arcs of length 2*delta/v."""
    comps = []
    segs_all = []
    for v in sorted(set(V)):
        start = 1 if puncture_zero else 0
        for j in range(start, v):
            l = Fraction(j, v) - delta / v
            r = Fraction(j, v) + delta / v
            if l < 0:
                s = [(l + 1, Fraction(1)), (Fraction(0), r)]
            elif r > 1:
                s = [(l, Fraction(1)), (Fraction(0), r - 1)]
            else:
                s = [(l, r)]
            comps.append(s)
            segs_all.extend(s)
    f0 = len(comps)
    f1 = 0
    for i in range(f0):
        si = comps[i]
        for j in range(i + 1, f0):
            sj = comps[j]
            if any(max(a, c) < min(b, d) for a, b in si for c, d in sj):
                f1 += 1
    segs_all.sort()
    merged = []
    for l, r in segs_all:
        if merged and l < merged[-1][1]:
            if r > merged[-1][1]:
                merged[-1] = (merged[-1][0], r)
        else:
            merged.append((l, r))
    if not puncture_zero:
        if len(merged) == 1 and merged[0] == (Fraction(0), Fraction(1)):
            b0 = 0
        elif len(merged) >= 2 and merged[0][0] == 0 and merged[-1][1] == 1:
            b0 = len(merged) - 1
        else:
            b0 = len(merged)
    else:
        b0 = len(merged)
    return b0, f0, f1


def verify_polynomial_barriers():
    # P0: exact lonely set of [k] mod M = m(k+1)+1 (both prime and composite!)
    for k in range(1, 9):
        for m in range(k, k + 12):
            M = m * (k + 1) + 1
            if M > 180:
                continue
            strict_lonely = [
                x for x in range(M)
                if all(min((v * x) % M, M - (v * x) % M) > m for v in range(1, k + 1))
            ]
            assert strict_lonely == [], f"Strict lonely non-empty for k={k}, m={m}, M={M}"
            weak_lonely = [
                x for x in range(M)
                if all(min((v * x) % M, M - (v * x) % M) >= m for v in range(1, k + 1))
            ]
            assert weak_lonely == [m, M - m], f"Weak lonely mismatch for k={k}, m={m}, M={M}: {weak_lonely}"

    # P1: subgroup folding x -> x^d for all d | (p-1)
    for k, p in [(2, 13), (3, 17), (3, 41), (4, 31), (4, 101), (5, 31), (5, 61), (6, 43)]:
        assert is_prime(p) and (p - 1) % (k + 1) == 0
        m = (p - 1) // (k + 1)
        B_nz = list(range(1, m + 1)) + list(range(p - m, p))
        Bp_nz = list(range(1, m)) + list(range(p - m + 1, p))
        for d in divisors(p - 1):
            codim = (p - 1) // d
            img_B = {pow(b, d, p) for b in B_nz}
            assert Fraction(k * len(img_B), codim) >= Fraction(2 * k, k + 1)
            assert Fraction(k * len(img_B), codim) > 1
            img_Bp = {pow(b, d, p) for b in Bp_nz}
            assert Fraction(k * len(img_Bp), codim) >= Fraction(2 * k * (m - 1), m * (k + 1))
            if (k - 1) * m > 2 * k:
                assert Fraction(k * len(img_Bp), codim) > 1

    # P2: exact reduced degree of P_{[k], B'}(x) mod (x^p - x) & arbitrary-map bound
    for k, p in [(3, 13), (4, 11), (4, 31), (5, 13), (5, 31), (6, 29)]:
        m = (p - 1) // (k + 1)
        B = list(range(-(m - 1), m))
        # Direct evaluation over all x in F_p
        sum_P = 0
        sum_xP = 0
        sum_ind = 0
        for x in range(p):
            prod = 1
            for v in range(1, k + 1):
                vx = (v * x) % p
                for b in B:
                    prod = (prod * (vx - b)) % p
            if x in (m, p - m):
                assert prod != 0
                sum_ind = (sum_ind + 1) % p
            else:
                assert prod == 0
            sum_P = (sum_P + prod) % p
            sum_xP = (sum_xP + x * prod) % p
        c_top = (-sum_P) % p
        c_sub = (-sum_xP) % p
        assert (-sum_ind) % p == (p - 2) % p  # deg(1~_lonely) == p-1
        if k % 2 == 0:
            assert c_top != 0, f"Even k={k}, p={p} should have deg P~ = p-1"
        else:
            assert c_top == 0 and c_sub != 0, f"Odd k={k}, p={p} should have deg P~ = p-2"

    # P3(a): multinomial lifting barrier C(D; d_1, ..., d_r) == 0 mod p for D >= p, 0 <= d_j < p
    for p in (5, 7, 11):
        for D in range(p, 2 * p):
            for d1 in range(max(0, D - (p - 1)), p):
                assert comb(D, d1) % p == 0
        # r = 3 check
        for d1 in range(p):
            for d2 in range(p):
                d3 = p + 1 - d1 - d2
                if 0 <= d3 < p:
                    # (p+1)! / (d1! d2! d3!)
                    num = 1
                    for t in range(1, p + 2):
                        num *= t
                    den = 1
                    for d in (d1, d2, d3):
                        for t in range(1, d + 1):
                            den *= t
                    assert (num // den) % p == 0

    # P3(b): subspace CN box condition k(|G|-1) >= (k-1)(p-1) <=> |B| <= (p-1)/k
    for k in range(2, 10):
        for m in range(1, 8):
            p = m * (k + 1) + 1
            B_sz = 2 * m + 1
            G_sz = p - B_sz
            assert k * (G_sz - 1) - ((k - 1) * (p - 1)) == (p - 1) - k * B_sz
            assert k * (G_sz - 1) < (k - 1) * (p - 1)

    # P3(c): Z/p^aZ vanishing identically whenever k * floor(|B|/p) >= a
    for p, a, k in [(3, 3, 4), (5, 3, 6), (7, 2, 4)]:
        M = p ** a
        m = (M - 1) // (k + 1)
        B = list(range(-m, m + 1))
        assert k * (len(B) // p) >= a
        # Test all x in Z/M Z
        for x in range(M):
            vp = 0
            for v in range(1, k + 1):
                for b in B:
                    val = v * x - b
                    if val == 0:
                        vp = a
                        break
                    while val % p == 0:
                        vp += 1
                        val //= p
                if vp >= a:
                    break
            assert vp >= a

    print("[PASS] P0-P3: Polynomial method exact lonely set & triple barrier verified.")


def verify_toric_and_nerve_barriers():
    # T1: EX_COPRIME_1347 vs EX_COPRIME_1257
    A, B = [1, 3, 4, 7], [1, 2, 5, 7]
    for V in (A, B):
        for i in range(len(V)):
            for j in range(i + 1, len(V)):
                assert gcd(V[i], V[j]) == 1
    assert len(A) == len(B) == 4 and sum(A) == sum(B) == 15
    assert arithmetic_tutte_coeffs(A) == arithmetic_tutte_coeffs(B)
    LA, tA = exact_L_fixed(A)
    LB, tB = exact_L_fixed(B)
    assert LA == Fraction(1, 5) and LB == Fraction(1, 3) and tB == Fraction(1, 3)
    assert exact_L_fixed([1, 2, 3, 4])[0] == Fraction(1, 5)
    assert exact_L_fixed([2, 3, 4, 6])[0] == Fraction(1, 4)

    # T2: closed form chi_A(q) == sum_{d|q, d notin D_V} phi(d)
    for V in (A, B, [1, 2, 3, 4], [2, 3, 4, 6], oracle.E12A_CAP):
        DV = div_closure(V)
        for q in range(1, 45):
            direct = sum(1 for a in range(q) if all((v * a) % q != 0 for v in V))
            assert direct == chi_A(V, q) == sum(oracle.euler_phi(d) for d in divisors(q) if d not in DV)

    # EX_DIV60_PAIRS: fixed k, identical D_V = div(60), identical chi_A(q) for ALL q >= 1
    d60 = divisors(60)
    pairs = [
        ([1, 2, 3, 4, 5, 60], Fraction(10, 61), [1, 3, 5, 15, 20, 60], Fraction(1, 4)),
        ([1, 2, 3, 4, 5, 6, 60], Fraction(1, 7), [1, 4, 5, 10, 12, 30, 60], Fraction(3, 13)),
    ]
    for V1, L1_exp, V2, L2_exp in pairs:
        assert len(V1) == len(V2)
        assert div_closure(V1) == div_closure(V2) == d60
        assert all(chi_A(V1, q) == chi_A(V2, q) for q in range(1, 181))
        L1, _ = exact_L_fixed(V1)
        L2, _ = exact_L_fixed(V2)
        assert L1 == L1_exp and L2 == L2_exp, f"Mismatch: {L1} vs {L1_exp}, {L2} vs {L2_exp}"

    # Unbounded q_min(V) at fixed k
    for k in (4, 5):
        Q = 20
        V = list(range(1, k)) + [lcm(*range(1, Q + 1))]
        assert all(chi_A(V, q) == 0 for q in range(1, Q + 1))
        assert chi_A(V, 23) == 22

    # T3: Component nerve b0 and 1-skeleton truncation barrier (full & punctured)
    assert exact_L_fixed(oracle.E12A_CAP)[0] == Fraction(1, 12)
    b0, f0, f1 = comp_nerve_b0_and_f01([1, 2, 3, 4], Fraction(1, 5))
    assert (b0, f0, f1) == (4, 10, 9) and oracle.euler_phi(5) == 4
    b0, f0, f1 = comp_nerve_b0_and_f01([1, 3, 4, 7], Fraction(1, 5))
    assert (b0, f0, f1) == (4, 15, 16) and f0 - f1 == -1
    b0, f0, f1 = comp_nerve_b0_and_f01(list(range(1, 6)), Fraction(1, 6))
    assert b0 == oracle.euler_phi(6) == 2
    b0, f0, f1 = comp_nerve_b0_and_f01(list(range(1, 7)), Fraction(1, 7))
    assert b0 == oracle.euler_phi(7) == 6
    b0, f0, f1 = comp_nerve_b0_and_f01(oracle.E12A_CAP, Fraction(1, 12))
    assert b0 == 4 and b0 % 2 == 0
    b0, f0, f1 = comp_nerve_b0_and_f01(oracle.E12A_CAP, Fraction(1, 13))
    assert (b0, f0, f1) == (8, 145, 244) and f0 - f1 == -99
    _, f0s, f1s = comp_nerve_b0_and_f01(oracle.E12A_CAP, Fraction(1, 13), puncture_zero=True)
    assert (f0s, f1s, f0s - f1s) == (133, 166, -33)
    b0_w32_32, _, _ = comp_nerve_b0_and_f01(oracle.W32_OUTLIER, Fraction(1, 32))
    b0_w32_33, f0w, f1w = comp_nerve_b0_and_f01(oracle.W32_OUTLIER, Fraction(1, 33), puncture_zero=True)
    b0_w32_33_full, _, _ = comp_nerve_b0_and_f01(oracle.W32_OUTLIER, Fraction(1, 33))
    assert b0_w32_32 == 20 and b0_w32_33_full == 48
    assert (f0w, f1w, f0w - f1w) == (860, 1273, -413)

    print("[PASS] T1-T3: Toric Tutte/quasi-poly blindness & component nerve stats verified.")


def verify_pl_dm_loop(V, m, waypoints, bound=Fraction(0)):
    """
    Verify an exact rational piecewise-linear D_m-equivariant loop on [0, 1/(2m)]
    with waypoints = list of k-tuples of Fractions from 0 to v/(2m).
    Checks:
      1. waypoints[0] == 0, waypoints[-1] == v/(2m), monotone non-decreasing per coordinate.
      2. On EVERY segment [p, q] and EVERY 2m orbit branches (x + a*v/m and (a+1)*v/m - x),
         there exists a coordinate i held constant at a value whose ||.|| <= bound identically!
    """
    k = len(V)
    assert waypoints[0] == tuple(Fraction(0) for _ in V)
    assert waypoints[-1] == tuple(Fraction(v, 2 * m) for v in V)
    for seg_idx in range(len(waypoints) - 1):
        p, q = waypoints[seg_idx], waypoints[seg_idx + 1]
        for i in range(k):
            assert q[i] >= p[i], f"Non-monotone at seg {seg_idx}, coord {i}"
        # Every D_m branch must have some constant coordinate with dist_to_int <= bound
        for a in range(m):
            ok_pos = any(
                p[i] == q[i] and oracle.dist_to_int(p[i] + Fraction(a * V[i], m)) <= bound
                for i in range(k)
            )
            ok_neg = any(
                p[i] == q[i] and oracle.dist_to_int(Fraction((a + 1) * V[i], m) - p[i]) <= bound
                for i in range(k)
            )
            assert ok_pos and ok_neg, f"Branch a={a} failed on seg {seg_idx} for V={V}, m={m}, bound={bound}"


def build_3stage_two_even(V, m, r_val, s_val):
    assert r_val != s_val and r_val % (2 * m) == 0 and s_val % m == 0
    w0 = tuple(Fraction(0) for _ in V)
    w1 = tuple(Fraction(0) if v in (r_val, s_val) else Fraction(v, 2 * m) for v in V)
    w2 = tuple(Fraction(0) if v == s_val else Fraction(v, 2 * m) for v in V)
    w3 = tuple(Fraction(v, 2 * m) for v in V)
    return [w0, w1, w2, w3]


def verify_equivariant_barriers():
    # (b) Two-even 3-stage exact zero-clearance D_m loops:
    verify_pl_dm_loop([1, 2, 3, 4], 2, build_3stage_two_even([1, 2, 3, 4], 2, 4, 2), Fraction(0))
    verify_pl_dm_loop(list(range(1, 13)), 6, build_3stage_two_even(list(range(1, 13)), 6, 12, 6), Fraction(0))
    verify_pl_dm_loop(oracle.E12A_CAP, 4, build_3stage_two_even(oracle.E12A_CAP, 4, 16, 4), Fraction(0))
    verify_pl_dm_loop([2, 3, 4, 6], 2, build_3stage_two_even([2, 3, 4, 6], 2, 4, 2), Fraction(0))

    # (c) Subcase 3b (m=2, single even 4|v_r, rest odd, k>=3): {1,3,4} and EX_COPRIME_1347={1,3,4,7}
    for V, r_val, a_val in [([1, 3, 4], 4, 3), ([1, 3, 4, 7], 4, 3)]:
        w0 = tuple(Fraction(0) for _ in V)
        w1 = tuple(Fraction(1, 2) if v == a_val else Fraction(0) for v in V)
        w2 = tuple(
            Fraction(1, 2) if v == a_val else (Fraction(v, 4) if v == r_val else Fraction(0))
            for v in V
        )
        w3 = tuple(Fraction(v, 4) for v in V)
        verify_pl_dm_loop(V, 2, [w0, w1, w2, w3], Fraction(0))

    # (c) Subcase 2b (m=2, no 4|v, some odd, some 2 mod 4): {1,2} and {1,2,3} achieve exact 1/4 = L_2(V)
    for V in ([1, 2], [1, 2, 3], [1, 2, 5, 6]):
        r_val = next(v for v in V if v % 4 == 2)
        w0 = tuple(Fraction(0) for _ in V)
        w1 = tuple(Fraction(0) if v == r_val else Fraction(v, 4) for v in V)
        w2 = tuple(Fraction(v, 4) for v in V)
        verify_pl_dm_loop(V, 2, [w0, w1, w2], Fraction(1, 4))
        L2 = max(
            min(oracle.dist_to_int(Fraction(a * v, 4)) for v in V)
            for a in (1, 2)
        )
        assert L2 == Fraction(1, 4)

    # E1 boundary case: V={1,4}, m=2 has L_2=0 (yet inf = 1/4)
    assert max(min(oracle.dist_to_int(Fraction(a * v, 4)) for v in [1, 4]) for a in (1, 2)) == 0
    # Verify upper bound 1/4 on {1,4}
    verify_pl_dm_loop(
        [1, 4], 2,
        [(Fraction(0), Fraction(0)), (Fraction(1, 4), Fraction(0)), (Fraction(1, 4), Fraction(1))],
        Fraction(1, 4),
    )

    print("[PASS] E1-E2: Exact rational D_m-equivariant loops & m=2 classification verified.")


def verify_merged_dag():
    with tempfile.TemporaryDirectory() as tmp:
        tp = pathlib.Path(tmp)
        shutil.copy2(DIR / "query_graph.py", tp / "query_graph.py")
        merged_claims = (DIR / "claims.jsonl").read_text().rstrip() + "\n" + (DIR / "delta_claims.jsonl").read_text()
        (tp / "claims.jsonl").write_text(merged_claims)
        # Merge objects and counterexamples sections cleanly (text-level insertion)
        base_obj = (DIR / "objects.yaml").read_text()
        delta_obj = (DIR / "delta_objects.yaml").read_text()
        d_objs, d_ce = delta_obj.split("counterexamples:\n", 1)
        d_objs_body = d_objs.split("objects:\n", 1)[1]
        base_objs_part, base_ce_part = base_obj.split("counterexamples:\n", 1)
        merged_obj = base_objs_part + d_objs_body + "\ncounterexamples:\n" + base_ce_part + "\n" + d_ce
        (tp / "objects.yaml").write_text(merged_obj)
        res = subprocess.run(
            [sys.executable, str(tp / "query_graph.py"), "--validate"],
            capture_output=True, text=True, check=True,
        )
        print("[PASS] Merged DAG:", res.stdout.strip())


def main():
    # Smoke-call shared oracle toolbox
    assert oracle.verify_g2_barrier_exact()
    assert oracle.verify_f_kill_mass()
    verify_polynomial_barriers()
    verify_toric_and_nerve_barriers()
    verify_equivariant_barriers()
    verify_merged_dag()
    bp_lines = len((DIR / "blueprint.md").read_text().splitlines())
    assert bp_lines <= 150, f"blueprint.md has {bp_lines} lines (> 150)!"
    print(f"[PASS] blueprint.md line count = {bp_lines} <= 150")
    print("ALL WAVE 11D EXACT CHECKS PASSED (0 binary floats in assertions).")


if __name__ == "__main__":
    main()
