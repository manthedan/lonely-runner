#!/usr/bin/env python3
"""
Wave 13B (Phase 2 of Wave 11B) exact verification: jitter profile above the plateau and the jitter ladder.
Pure int / Fraction arithmetic, no binary floats, no `assert` (safe under `python3 -O`): failures raise ValueError.
Reuses native/oracle.py and the Phase 1 subshift routines in verify.py, both unmodified.
"""
import os
import sys

sys.dont_write_bytecode = True  # never write __pycache__ into ../native or here
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "native"))
sys.path.insert(0, HERE)
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd

from oracle import CANONICAL_SETS, dist_to_int, exact_L
from verify import classify_sft, essential_graph, floor_fr, periodic_word, valid_cyclic


def require(cond, msg):
    if not cond:
        raise ValueError("FAIL: " + msg)


def val2(v):
    c = 0
    while v % 2 == 0:
        v //= 2
        c += 1
    return c


def even_valuations(V):
    return sorted({val2(v) for v in V if v % 2 == 0})


def nonempty(V, q, p, m):
    return [a for a in range(q) if essential_graph(V, q, p, a, m)]


def layered_flip(V, delta):
    """theta(n) = n/2 + sum_i c_i * (-1)^floor(n / 2^nu_i) over the distinct even 2-adic valuations nu_1<...<nu_r.
    Weights c_r = delta/2, c_{r-i} = delta * 2^(i-1). Returns (theta as a function, r, period)."""
    nus = even_valuations(V)
    r = len(nus)
    cs = [delta / 2 if i == r - 1 else delta * 2 ** (r - 2 - i) for i in range(r)]

    def theta(n):
        return Fr(n, 2) + sum(c * (1 if (n >> nu) % 2 == 0 else -1) for c, nu in zip(cs, nus))

    return theta, r, (2 << nus[-1]) if nus else 2


def check_phase(theta, V, delta, period, jitter_bound):
    """Exact clearance delta on V and unit-increment jitter <= jitter_bound, over a full period."""
    for n in range(period):
        for v in V:
            require(dist_to_int(theta(n + v) - theta(n)) >= delta, f"clearance fails V={V} v={v} n={n}")
    incs = [theta(n + 1) - theta(n) for n in range(period)]
    require(max(incs) - min(incs) <= jitter_bound, f"jitter too large V={V}")
    return max(incs) - min(incs)


def ladder_word(theta, V, q, period):
    """F(n) = floor(q*theta(n)); returns the number of consecutive increment values after checking properness."""
    span = 2 * period + 2
    F = [floor_fr(q * theta(n)) for n in range(span + max(V) + 1)]
    for n in range(span):
        for v in V:
            require((F[n + v] - F[n]) % q != 0, f"ladder word not proper V={V} v={v} n={n}")
    incs = [F[n + 1] - F[n] for n in range(span)]
    return max(incs) - min(incs) + 1


HOMOG_NAMED = {
    "EX_COPRIME_1347": [1, 3, 4, 7],
    "{1,3,4,5}": [1, 3, 4, 5],
    "EX_W11A_QUARTER": [1, 3, 4, 5, 7, 9, 11, 12],
    "EX_CHIC_LT_LIN W_2": [v for v in range(1, 17) if v % 2 == 1 or v % 4 == 2],
    "EX_CHIC_LT_LIN W_3": [v for v in range(1, 65) if v % 2 == 1 or v % 8 == 4],
    "EX_COPRIME_POWERS_12": CANONICAL_SETS["EX_COPRIME_POWERS_12"][0],
    "tight {1,3,4,5,9}": [1, 3, 4, 5, 9],
}
LEVELS = [Fr(1, 4), Fr(3, 13), Fr(2, 9), Fr(3, 14), Fr(1, 5), Fr(1, 6), Fr(1, 9), Fr(1, 33)]


# ---------- P1: Theorem C (flip ramp) and Theorem D (LRC_3) on the 2-adically homogeneous class ----------
def p1():
    family = [list(c) for k in (3, 4, 5) for c in combinations(range(1, 13), k)]
    family = [V for V in family if len(even_valuations(V)) == 1]
    family += list(HOMOG_NAMED.values())
    phases = words = 0
    for V in family:
        require(len(even_valuations(V)) == 1, "family must be homogeneous")
        for d in LEVELS:
            theta, r, period = layered_flip(V, d)
            check_phase(theta, V, d, period, 2 * d)  # clearance d at jitter exactly <= 2d, every d <= 1/4
            phases += 1
        if len(V) >= 3:  # Theorem D: explicit proper (k+1)-colouring with 3 consecutive increments
            q = len(V) + 1
            theta, r, period = layered_flip(V, Fr(1, q))
            m = ladder_word(theta, V, q, period)
            require(m <= 3, f"LRC_3 word uses {m} increments V={V}")
            words += 1
    # general Flip Lemma at other base times t0: B = {v : v*t0 integer}, g = gcd(B), all v/g odd
    general = 0
    for V in [list(c) for c in combinations(range(1, 13), 3)]:
        for t0 in (Fr(1, 3), Fr(1, 4), Fr(1, 5), Fr(1, 6), Fr(2, 5)):
            B = [v for v in V if (v * t0).denominator == 1]
            rest = [v for v in V if (v * t0).denominator != 1]
            if not B or not rest:
                continue
            g = gcd(*B)
            if any((v // g) % 2 == 0 for v in B):
                continue
            d = min(dist_to_int(v * t0) for v in rest) / 2
            check_phase(lambda n: n * t0 + (d / 2) * (1 if (n // g) % 2 == 0 else -1), V, d, 2 * g, 2 * d)
            general += 1
    # exact profile cross-check by subshifts on two gap sets: empty at 2p, nonempty at 2p+1, cap at 1/4
    for V in ([1, 3, 4, 7], [1, 3, 4, 5]):
        L = exact_L(V)[0]
        for q in range(4, 14):
            for p in range(1, q // 2 + 1):
                d = Fr(p, q)
                if L < d <= Fr(1, 4):
                    require(not nonempty(V, q, p, 2 * p) and nonempty(V, q, p, 2 * p + 1), f"ramp V={V} d={d}")
                elif d > Fr(1, 4) and q <= 9:
                    require(not nonempty(V, q, p, q), f"cap 1/chi_c = 1/4 fails V={V} d={d}")
    print(f"[PASS] P1 flip ramp: {phases} exact phases (clearance d, jitter <= 2d, d <= 1/4) over {len(family)} "
          f"homogeneous sets; {words} explicit LRC_3 words; {general} general-t0 flips; "
          f"profile max(L, min(w/2, 1/4)) cross-checked")


# ---------- P2: Theorem E (layered flip) for r distinct even valuations ----------
def p2():
    family = [list(c) for k in (4, 5) for c in combinations(range(1, 13), k)]
    family = [V for V in family if len(even_valuations(V)) >= 2]
    rows = []
    for V in family + [s for s, _ in CANONICAL_SETS.values()]:
        nus = even_valuations(V)
        r = len(nus)
        if r == 0:
            continue
        d = Fr(1, 2 ** (r + 1))
        theta, _, period = layered_flip(V, d)
        check_phase(theta, V, d, period, (3 * 2 ** (r - 1) - 1) * d)
    for name, (V, k) in CANONICAL_SETS.items():
        r = len(even_valuations(V))
        q = k + 1
        if r >= 1 and q >= 2 ** (r + 1):
            theta, _, period = layered_flip(V, Fr(1, q))
            check_phase(theta, V, Fr(1, q), period, Fr(3 * 2 ** (r - 1) - 1, q))
            m = ladder_word(theta, V, q, period)
            require(m <= 3 * 2 ** (r - 1) + 1, f"ladder bound fails {name}")
            rows.append(f"{name}: r={r}, k+1={q}, LRC_m with m={m}")
    print(f"[PASS] P2 layered flip: clearance 2^-(r+1) at jitter (3*2^(r-1)-1)*delta on {len(family)} mixed sets "
          f"and all canonical sets; unconditional ladder rungs: " + "; ".join(rows))


# ---------- P3: the Phase 1 guess Lambda_w = min(w/2, 1/chi_c) is false ----------
def p3():
    for V, q, p, grids in (([2, 3, 6, 8, 10], 4, 1, (2, 3)), ([2, 5, 6, 7, 8, 10], 5, 1, (2,))):
        L = exact_L(V)[0]
        d = Fr(p, q)
        require(L < d, "level must beat L")
        hit = nonempty(V, q, p, q)
        require(hit, "circular colouring at d must exist")
        w = periodic_word(essential_graph(V, q, p, hit[0], q))
        require(valid_cyclic(w, V, q, p), "circular witness invalid")
        require(not nonempty(V, q, p, 2 * p + 1), "jitter 2d must fail on the base grid")
        require(nonempty(V, q, p, 3 * p + 1), "jitter 3d must work on the base grid")
        excluded = Fr(0)
        for c in grids:  # rounding lemma: Y(cq,cp;a,m) empty for all a  =>  no phase with jitter <= (m-2)/(cq)
            m_empty = 2 * c * p + c  # jitter (m-1)/(cq) just below 3d
            require(not nonempty(V, c * q, c * p, m_empty), f"certificate grid {c * q} m={m_empty}")
            require(nonempty(V, c * q, c * p, 3 * c * p + 1), f"jitter 3d must work on grid {c * q}")
            excluded = max(excluded, Fr(m_empty - 2, c * q))
        require(excluded >= 2 * d, "certificate must cover jitter 2d")
        print(f"       V={V}: L={L}, chi_c <= {q}; clearance {d} impossible at every jitter <= {excluded} "
              f"(2d = {2 * d}), possible at 3d = {3 * d}; circular witness {w} mod {q}")
    print("[PASS] P3 counterexample: Lambda_w(V) < min(w/2, 1/chi_c(V)) for V={2,3,6,8,10}, w in [1/2, 7/12]")


# ---------- P4: entropy of Y_V(k+1,1;a,m) as m grows (bonus) ----------
def p4():
    for k in (3, 4, 5):  # grids: every colouring is (k+1)-periodic, so no m gives positive entropy
        V, q = list(range(1, k + 1)), k + 1
        for m in range(2, q + 1):
            cls = {classify_sft(essential_graph(V, q, 1, a, m)) for a in range(q)}
            require(cls <= {"EMPTY", "FINITE"}, f"grid [{k}] m={m} classes {cls}")
    rows = []
    for V in ([1, 3, 4, 7], [1, 3, 4, 5, 9], [2, 4, 6, 8], [1, 2, 3, 4, 5, 7, 12], [2, 3, 4, 6], [1, 4, 5]):
        q = len(V) + 1
        L = exact_L(V)[0]
        m_ent = None
        for m in range(2, q + 1):
            cls = {classify_sft(essential_graph(V, q, 1, a, m)) for a in range(q)}
            if "POSENT" in cls:
                m_ent = m
                break
        require((m_ent == 2) == (L > Fr(1, q)), f"m=2 entropy must match strictness V={V}")
        rows.append(f"{V}: L={L}, {'tight' if L == Fr(1, q) else 'strict'}, first m with h_top>0 = {m_ent}")
    print("[PASS] P4 entropy along the ladder: grids [3],[4],[5] are EMPTY/FINITE for every m <= k+1; " + "; ".join(rows))


if __name__ == "__main__":
    p1()
    p2()
    p3()
    p4()
    print("ALL WAVE-13B (PHASE 2) CHECKS PASSED (exact int/Fraction; 0 floats in assertions).")
