#!/usr/bin/env python3
"""Wave 16B Phase 2 exact replay: width floor refuted on V'_N = [N-1] u {N+1}; class floors.

int/Fraction only; every check raises ValueError on failure (safe under python3 -OB).
Imports ../native/oracle.py unmodified and the Phase 1 engine verify.py unmodified.
Step numbers refer to blueprint_phase2.md.
"""
import pathlib
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "native"))
sys.path.insert(0, str(HERE))

from fractions import Fraction as F
from functools import reduce
from itertools import combinations
from math import gcd, lcm

from oracle import euler_phi, exact_L  # noqa: E402
from verify import check, killers  # noqa: E402


def comps_int(V, q):
    """Components of G_{1/q}(V) in [0,1] as (na, nb, u, i, v, i2) in units of 1/den, den = q*lcm(V)."""
    V = sorted(V)
    Lc = lcm(*V)
    ev = sorted(((q * j - 1) * (Lc // v), (q * j + 1) * (Lc // v), v, j) for v in V for j in range(v + 1))
    out = []
    _, cr, cv, cj = ev[0]
    for l, r, v, j in ev[1:]:
        if l < cr:
            if r > cr:
                cr, cv, cj = r, v, j
        else:
            out.append((cr, l, cv, cj, v, j))
            cr, cv, cj = r, v, j
    return out, q * Lc


def stats(V):
    """(W*H, mu, number of nondegenerate components, components, den) at d = 1/(|V|+2)."""
    q = len(V) + 2
    cs, den = comps_int(V, q)
    nd = [c for c in cs if c[0] < c[1]]
    check(nd, f"no nondegenerate component for {V}")
    W = max(c[1] - c[0] for c in nd)
    return F(W * max(V), den), F(sum(c[1] - c[0] for c in nd), den), len(nd), cs, den


def least_coprime(N):
    p = 2
    while gcd(p, N) != 1:
        p += 1
    return p


def family(N):
    return list(range(1, N)) + [N + 1]


# ---------- Steps 30-33: class floors ----------

def check_class_floors():
    n_sets = n_gap = n_prime = n_pts = 0
    for n, Hmax in ((2, 30), (3, 20), (4, 14), (5, 12)):
        k = n + 1
        q = k + 1
        for V in combinations(range(1, Hmax + 1), n):
            if reduce(gcd, V) != 1:
                continue
            n_sets += 1
            WH, mu, nd, cs, den = stats(V)
            H, S = V[-1], sum(V)
            check(nd <= S and WH * S >= mu * H and WH * (k - 1) >= mu, f"Step 30 arc count {V}")
            Lc = den // q
            res = {v % q for v in V}
            unit_gap = 0 not in res and any(gcd(e, q) == 1 and e not in res for e in range(1, q))
            for c in range(1, q):
                if gcd(c, q) != 1 or 0 in res:
                    continue
                rho = [v * c % q for v in V]
                a, b = min(rho), q - max(rho)
                home = [x for x in cs if x[0] <= c * Lc <= x[1]]
                check(len(home) == 1, "Step 31 point c/q lies in one component")
                check(F(home[0][1] - home[0][0], den) * H >= F(a + b - 2, q), f"Step 31 clearance {V} c={c}")
                n_pts += 1
            if unit_gap:
                n_gap += 1
                check(WH * q >= 1, f"Step 32 unit gap {V}")
            if 0 not in res and all(q % x for x in range(2, q)):
                n_prime += 1
                check(unit_gap, f"Step 32 prime modulus {V}")
            if n <= 3 and H <= 12:
                L = exact_L(list(V))[0]
                check(WH >= 2 * (L - F(1, q)), f"Step 33 near-extremal reduction {V}")
    check(n_gap > 1000 and n_prime > 100, "Step 32 hypotheses occur")
    return n_sets, n_gap, n_pts


# ---------- Steps 34-37: the family V'_N ----------

def predicted_components(N):
    q, k = N + 2, N + 1
    out = []
    for j in range(1, N):
        if gcd(j, N) != 1:
            continue
        e = pow(j, -1, N)
        em, ep = (k, N - 1) if e == 1 else (N - 1, k) if e == N - 1 else (e, N - e)
        out.append((F(j, N) - F(2, N * q * em), F(j, N) + F(2, N * q * ep), em, ep))
    return out


def check_family():
    values = {}
    for N in list(range(4, 66, 2)) + [210]:
        q, k, V = N + 2, N + 1, family(N)
        WH, mu, nd, cs, den = stats(V)
        got = sorted((F(c[0], den), F(c[1], den), c[2], c[4]) for c in cs if c[0] < c[1])
        check(got == sorted(predicted_components(N)), f"Step 35 components N={N}")
        check(sorted(F(c[0], den) for c in cs if c[0] == c[1])
              == [F(c, q) for c in range(1, q) if gcd(c, q) == 1], f"Step 34 isolated points N={N}")
        check(nd == euler_phi(N) and len(cs) == euler_phi(N) + euler_phi(q), f"Step 35 count N={N}")
        rs = sorted(q * (c[5] * c[2] - c[3] * c[4]) - c[2] - c[4] for c in cs if c[0] < c[1])
        check(rs == [2] * (nd - 2) + [4, 4], f"Step 35 r-values N={N}")
        units = [e for e in range(2, N - 1) if gcd(e, N) == 1]
        p = least_coprime(N)
        W = F(2, q * p * (N - p)) if units else F(4, q * k * (N - 1))
        check(WH == W * k, f"Step 36 width N={N}")
        check(mu == F(8, q * k * (N - 1)) + sum(F(2, q * e * (N - e)) for e in units), f"Step 36 measure N={N}")
        check(exact_L(V)[0] == F(1, N) if N <= 20 else True, f"Step 34 L(V'_N)=1/N N={N}")
        if units:
            val = k * WH
            check(val == F(2 * k * k, (k + 1) * p * (N - p)) and val * p > 2, f"Step 36 closed form N={N}")
            if 4 * p <= N:
                check(val * p <= 3, f"Step 36 upper bound 3/p N={N}")
            values[N] = val
    check(values[30] == F(961, 2576) and values[210] == F(44521, 232034), "Step 36 values at 30, 210")
    # Step 37: closed form along primorials (sweep replayed up to N = 210, formula only beyond).
    prev = None
    for N, p in ((30, 7), (210, 11), (2310, 13), (30030, 17), (510510, 19), (9699690, 23)):
        check(least_coprime(N) == p, "least prime not dividing the primorial")
        k = N + 1
        val = F(2 * k * k, (k + 1) * p * (N - p))
        check(F(2, p) < val <= F(3, p) and (prev is None or val < prev), f"Step 37 decay N={N}")
        prev = val
    check(prev < F(1, 11), "Step 37 value below 1/11 at N = 9699690")
    # Scan of [k] minus {m}, 5 <= k <= 40: the minimum of k*W*H is the family value at k = 31.
    best = min((stats([v for v in range(1, k + 1) if v != m])[0] * k, k, m)
               for k in range(5, 41) for m in range(1, k + 1))
    check(best == (F(961, 2576), 31, 30), f"Step 37 scan minimum {best}")


# ---------- Steps 38-41: killer ladder, tight sets, refutations ----------

def check_ladder():
    for N in range(4, 42, 2):
        q, V, p = N + 2, family(N), least_coprime(N)
        d = F(1, q)
        Kw, cs, W = killers(V, d, False)
        check(Kw == [m * N for m in range(1, N) if 2 * m <= p], f"Step 38 weak spectrum N={N}")
        check(killers(V, d, True)[0] == [], f"Step 38 strict spectrum N={N}")
        if euler_phi(N) > 2:
            check(2 * d / W == p * (N - p), f"Step 40 width ceiling N={N}")
            check(2 * Kw[-1] >= (p - 1) * N, f"Step 40 top killer N={N}")
    for N, m, tight in ((6, 2, True), (12, 2, True), (30, 2, True), (30, 3, True), (12, 3, False), (30, 4, False)):
        L = exact_L(family(N) + [m * N])[0]
        check((L == F(1, N + 2)) == tight and L >= F(1, N + 2), f"Step 39 oracle T_({N},{m}): {L}")
    check(exact_L(family(30) + [120])[0] == F(4, 127) and exact_L(family(12) + [36])[0] == F(3, 41),
          "Step 39 first non-tight rungs")
    # Step 39: T_{30,3} refutes the mediant conjecture: w = 90 > 2H = 62 and is no component mediant.
    V, d = family(30), F(1, 32)
    Kw, cs, W = killers(V, d, False)
    mediants = {c[2] + c[4] for c in cs if c[0] < c[1]}
    check(Kw == [30, 60, 90] and mediants == {30, 60} and 90 > 2 * max(V), "Step 39 non-mediant killer")
    # Step 42: in the killer equation w = 90 has A = B = 3 on every nondegenerate component of V'_30.
    for a, b, u, i, v, i2 in cs:
        if a < b:
            x = 90 * a
            fl = x.numerator // x.denominator
            AB = [(j * u - i * 90, i2 * 90 - j * v) for j in (fl, fl + 1)
                  if j * u - i * 90 <= d * (90 + u) and i2 * 90 - j * v <= d * (90 + v)]
            check(AB == [(3, 3)], f"Step 42 balanced killer on ({u},{v})")
    # Step 41: bounce-back. Adding the shadow speed N+p raises q and reopens a component bound by speed 1.
    for N, p in ((12, 5), (30, 7), (60, 7)):
        V = family(N) + [N + p]
        WH, mu, nd, cs, den = stats(V)
        q = len(V) + 2
        check(WH == F(N + p, q * (N + 1)) and WH * q >= 1, f"Step 41 bounce-back N={N}")
        check(any((c[2], c[4]) == (1, N + 1) and c[1] - c[0] == den // (q * (N + 1)) for c in cs),
              f"Step 41 component bound by (1, N+1) with r=1, N={N}")
    # Step 41: keep 1 and replace 2..R by k..k+R-2 gives k*W*H >= 5/2 on the instances tried.
    for k in (13, 19, 25, 31):
        vals = [stats([1] + list(range(R + 1, k + R - 1)))[0] * k for R in range(2, k // 2)]
        check(min(vals) >= F(5, 2), f"Step 41 keep-1 replacement k={k}")


def main():
    n_sets, n_gap, n_pts = check_class_floors()
    print(f"[PASS] Steps 30-33 arc-count floor, two-sided clearance, unit-gap floor "
          f"({n_sets} sets, {n_gap} with a unit gap, {n_pts} points c/q)")
    check_family()
    print("[PASS] Steps 34-37 components of [N-1] u {N+1} for even 4 <= N <= 64 and N = 210; decay along primorials")
    check_ladder()
    print("[PASS] Steps 38-41 killer ladder {mN : 2m <= p(N)}, tight sets T_(N,m), non-mediant killer 90, bounce-back")
    print("ALL WAVE 16B PHASE 2 CHECKS PASSED (int/Fraction only)")


if __name__ == "__main__":
    main()
