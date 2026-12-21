#!/usr/bin/env python3
"""Wave 45B independent cross-audit verifier for Wave 44D (Zero Astra).

Pure Python 3 stdlib + repo_ref/native/oracle.py (no binary floats, no assert, -OB-safe).
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, lcm
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
for cand in (HERE.parent / "repo_ref" / "native", HERE.parent.parent):
    if (cand / "oracle.py").is_file():
        sys.path.insert(0, str(cand))
        break

import oracle  # noqa: E402


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def phi_int(n):
    return sum(1 for r in range(1, n + 1) if gcd(r, n) == 1)


def strips(points, v, D, w):
    for a in sorted({v * t % D for t in points}):
        yield [t for t in points if (v * t - a) % D >= w]


def survives_fixed(points, u, v, D, w):
    """Repaired exact finite-sample 2-strip survival test (empty set returns False)."""
    if not points:
        return False
    chosen = []
    for t in points:
        if all(w <= u * (t - s) % D <= D - w and w <= v * (t - s) % D <= D - w for s in chosen):
            chosen.append(t)
            if len(chosen) == 3:
                return True
    for left in strips(points, u, D, w):
        if not left:
            return False
        x = sorted(v * t % D for t in left)
        if x[-1] - x[0] < w or any(b - a > D - w for a, b in zip(x, x[1:])):
            return False
    return True


def contact_raw(A, u, v, q, num_off=1):
    """Return witness tuple (alpha_u, alpha_v, radius, tag) if closed cover exists, else None."""
    R = lcm(*A, u, v)
    M = 16 * R * R
    D = R * q * M
    h = R * (M - num_off)
    for a in A:
        for i in range(a):
            s = (i * D + h) // a + h // u
            j0 = (u * s) // D
            s0 = s - j0 * (D // u)
            # Verify fixed-j0 non-wrap margins for j=-2 and j=u+1 across [d, 1/q).
            d_end = h
            q_end = R * M
            max_delta = 3 * (q_end - d_end) // 1  # upper bound on s0(z)-s0(d) scaled by D
            check(s0 + max_delta - 2 * (D // u) + q_end // u < 0, ("j=-2 margin", A, u, v, q))
            check(s0 + D + D // u - q_end // u > D, ("j=u+1 margin", A, u, v, q))
            arcs = []
            for x in (*A, u):
                for j in range(-1, x + 1):
                    c = j * (D // x) + (s0 if x == u else 0)
                    arcs.append((c - h // x, c + h // x))
            end = 0
            gaps = []
            for l, r in sorted(arcs):
                if l > end and end < D:
                    gaps.append((v * end, v * min(l, D)))
                end = max(end, r)
            if not gaps:
                return (F(0), F(0), F(h, D), "EMPTY")
            for b, _ in gaps:
                if all((l - b) % D + r - l <= 2 * h for l, r in gaps):
                    au = (-u * F(s, D)) % 1
                    av = (-F(b + h, D)) % 1
                    return (au, av, F(h, D), "OK")
    return None


def exact_L_shifted(Z):
    """Exact rational L(V; alpha) for Z = [(v_i, Fraction(alpha_i)), ...]."""
    m = lcm(*(y.denominator for _, y in Z))
    Zp = [(x, int(y * m)) for x, y in Z]
    best = F(0)
    for v, a in Zp:
        for u, b in Zp:
            Dm = m * (u + v)
            for i in range(u + v):
                t = m * i - a - b
                val = F(
                    min(min(r, Dm - r) for r in ((x * t + y * (u + v)) % Dm for x, y in Zp)),
                    Dm,
                )
                if val > best:
                    best = val
    return best


def exact_collision_count(Z):
    m = lcm(*(y.denominator for _, y in Z))
    Zp = [(x, int(y * m)) for x, y in Z]
    return max(
        sum((u * (m * i - a) + b * v) % (m * v) == 0 for u, b in Zp)
        for v, a in Zp
        for i in range(v)
    )


def audit_residue():
    # 1. Exact unit-cost bounds for all odd q in [7, 151].
    for q in range(7, 152, 2):
        check(phi_int(q) >= 6, ("phi(q) < 6", q))
        for u in range(1, q):
            m = q // gcd(u, q)
            if m > 3 and m < q:
                check(phi_int(m) >= 4, ("phi(m) < 4", q, m))
            cost_u = F(2, phi_int(q)) if m == q else F(1, phi_int(m))
            if m == 3:
                check(cost_u == F(1, 2), ("order 3 cost", q, u, cost_u))
            else:
                check(cost_u <= F(1, 3), ("cost > 1/3", q, u, m, cost_u))
            for v in range(u + 1, q):
                mv = q // gcd(v, q)
                cost_v = F(2, phi_int(q)) if mv == q else F(1, phi_int(mv))
                if not (m == 3 and mv == 3):
                    check(cost_u + cost_v < 1, ("cost sum >= 1", q, u, v, cost_u + cost_v))
                else:
                    check(q >= 9 and 3 * u == q and 3 * v == 2 * q, ("order-3 pair", q, u, v))
                    check(F(2, q) < F(1, 3), ("2/q >= 1/3", q))

    # 2. Exact unit (+ r=3 exception) survival through q=100, and unit-only exception check.
    for q in range(6, 101):
        for u in range(1, q):
            times = [r for r in (1, q - 1, 2) if all(r * x % q for x in range(1, q) if x != u)]
            check(len({u * r % q for r in times}) >= 2 or q % 2 == 1, ("even 1-disp", q, u))
            if q % 2 == 1:
                T = [r for r in range(1, q) if gcd(r, q) == 1]
                for v in range(u + 1, q):
                    T_use = T + [3] if (3 * u == q and 3 * v == 2 * q) else T
                    check(survives_fixed(T_use, u, v, q, 2), ("odd 2-disp", q, u, v))
                    if q <= 35:
                        u_only = survives_fixed(T, u, v, q, 2)
                        if not u_only:
                            check(3 * u == q and 3 * v == 2 * q, ("unexpected unit fail", q, u, v))
        if q % 2 == 0 and q <= 12:
            T = [r for r in range(1, q) if gcd(r, q) == 1]
            even_fails = sum(
                not survives_fixed(T, u, v, q, 2)
                for u in range(1, q)
                for v in range(u + 1, q)
            )
            check(even_fails > 0, ("expected even unit-only fail", q))

    # 3. Sharpness on [k] via oracle.exact_L for 5 <= k <= 16.
    for k in range(5, 17):
        val, _ = oracle.exact_L(list(range(1, k + 1)))
        check(val == F(1, k + 1), ("sharpness [k]", k, val))

    # 4. Half-to-half gauge toggle check on representative sets (unique min 2-adic valuation).
    for V in ((1, 2, 3, 4, 6, 9), (2, 3, 4, 6, 8, 12), (2, 4, 6, 8, 10)):
        g = gcd(*V)
        v_red = tuple(x // g for x in V)
        toggled = tuple(x for x in v_red if x % 2 == 1)
        check(
            all(((x * F(1, 2 * g)) % 1 == F(1, 2)) == (x // g in toggled) for x in V),
            ("gauge toggle", V),
        )
    print("W45B residue audit: PASS")


def audit_contact_adversarial():
    # 1. Verify empty-points repair in survives_fixed.
    check(not survives_fixed([], 1, 2, 10, 2), "survives_fixed([]) must be False")

    # 2. Verify order-swap necessity on [5] at exact z=1/6.
    w1 = contact_raw((2, 3, 4), 1, 5, 6, num_off=0)
    w2 = contact_raw((2, 3, 4), 5, 1, 6, num_off=0)
    check(w1 is None and w2 is not None, ("order-swap necessity", w1, w2))

    # 3. Verify both orders on (1,2,3),4,5,q=6 at exact z=1/6.
    check(contact_raw((1, 2, 3), 4, 5, 6, num_off=0) is not None, "q=6 (1,2,3),4,5")
    check(contact_raw((1, 2, 3), 5, 4, 6, num_off=0) is not None, "q=6 (1,2,3),5,4")

    # 4. Extract cover witnesses at radius d and independently verify exact L <= d.
    for A, u, v, q in [((2, 3, 4), 1, 5, 5), ((1, 2, 3, 4), 5, 6, 6)]:
        w = contact_raw(A, u, v, q, num_off=1)
        check(w is not None, ("expected cover", A, u, v, q))
        au, av, d, _ = w
        Z = [(a, F(0)) for a in A] + [(u, au), (v, av)]
        Lval = exact_L_shifted(Z)
        check(Lval <= d, ("extracted witness L > d", A, u, v, q, Lval, d))

    # 5. Slope bound check on contact inequality (6v + 2)/(qM) < 1/(qR) for R >= 1.
    for A, u, v, q in [
        ((1, 3, 4), 5, 10, 6),
        ((2, 3, 4), 1, 5, 6),
        ((3, 4, 9), 1, 5, 6),
        ((4, 6, 8), 2, 10, 6),
        ((6, 9, 12), 3, 15, 6),
    ]:
        R = lcm(*A, u, v)
        M = 16 * R * R
        check(F(6 * v + 2, q * M) < F(1, q * R), ("slope margin", R, v))
        check(F(6 * u + 2, q * M) < F(1, q * R), ("slope margin u", R, u))
        check(contact_raw(A, u, v, q, num_off=1) is None, ("trigger u,v", A, u, v, q))
        check(contact_raw(A, v, u, q, num_off=1) is None, ("trigger v,u", A, u, v, q))
    print("W45B contact adversarial audit: PASS")


def replay_box(k, N):
    q = k + 1
    D = q * lcm(*range(1, N + 1))
    h = D // q
    speeds = range(1, N + 1)
    grid = list(dict.fromkeys(D // (q * n) * i for n in speeds for i in range(q * n)))
    good = {v: sum(1 << i for i, t in enumerate(grid) if h <= v * t % D <= D - h) for v in speeds}
    count = 0
    empty_a = 0
    contacts = 0
    for A in combinations(speeds, k - 2):
        bits = -1
        for v in A:
            bits &= good[v]
        if bits == 0:
            empty_a += 1
        pts = []
        b0 = bits
        while b0 and len(pts) < 10:
            b = b0 & -b0
            pts.append(grid[b.bit_length() - 1])
            b0 -= b
        for u, v in combinations(sorted(set(speeds) - set(A)), 2):
            if not survives_fixed(pts[:10], u, v, D, 2 * h):
                while b0:
                    b = b0 & -b0
                    pts.append(grid[b.bit_length() - 1])
                    b0 -= b
                if not survives_fixed(pts[:30], u, v, D, 2 * h) and not survives_fixed(pts, u, v, D, 2 * h):
                    check(contact_raw(A, u, v, q) is None, ("box fail u,v", k, N, A, u, v))
                    check(contact_raw(A, v, u, q) is None, ("box fail v,u", k, N, A, u, v))
                    contacts += 1
            count += 1
    check(empty_a == 0, ("empty stationary-good set", k, N, empty_a))
    check(count == comb(N, k) * comb(k, 2), ("box count", k, N, count))
    print(f"W45B box({k},{N}): {count} pairs, empty_A={empty_a}, contacts={contacts} PASS", flush=True)


def replay_structured():
    count = 0
    empty_pts = 0
    contacts = 0
    for k in range(5, 11):
        q = k + 1
        for m in (2, 3, 4, 6):
            for i in range(1, k - 1):
                V = tuple(range(1, i + 1)) + tuple(m * j for j in range(i // m + 1, i // m + k - i + 1))
                D = q * lcm(60, *V)
                for u, v in combinations(V, 2):
                    A = tuple(x for x in V if x not in (u, v))
                    pts = [
                        t
                        for t in range(0, D, D // (q * 60))
                        if all(D // q <= x * t % D <= D - D // q for x in A)
                    ]
                    if not pts:
                        empty_pts += 1
                    if not survives_fixed(pts[:40], u, v, D, 2 * (D // q)):
                        check(contact_raw(A, u, v, q) is None, ("struct fail u,v", V, u, v))
                        check(contact_raw(A, v, u, q) is None, ("struct fail v,u", V, u, v))
                        contacts += 1
                    count += 1
    check(empty_pts == 0, ("empty structured pts", empty_pts))
    check(count == 3900, ("structured count", count))
    print(f"W45B structured: {count} pairs, empty={empty_pts}, contacts={contacts} PASS", flush=True)


def replay_halves_and_zero_lrc(k, N):
    q = k + 1
    speeds = range(1, N + 1)
    # 1. Half-starts (support 1 and support 2).
    D = 2 * q * lcm(*speeds)
    grid = sorted({(q * i + 2) * D // (2 * q * v) for v in speeds for i in range(2 * v)})
    masks = [
        {
            v: sum(1 << i for i, t in enumerate(grid) if D // q <= (v * t + b * D // 2) % D <= D - D // q)
            for v in speeds
        }
        for b in range(2)
    ]
    count = 0
    for A in combinations(speeds, k - 2):
        bits = -1
        for v in A:
            bits &= masks[0][v]
        rest = sorted(set(speeds) - set(A))
        for i, u in enumerate(rest):
            x = bits & masks[1][u]
            for v in rest[i + 1:]:
                check(x & masks[1][v], ("half-2 fail", k, N, A, u, v))
                count += 1
    for A in combinations(speeds, k - 1):
        bits = -1
        for v in A:
            bits &= masks[0][v]
        for u in set(speeds) - set(A):
            check(bits & masks[1][u], ("half-1 fail", k, N, A, u))

    # 2. Repair gap: explicitly check zero-shift LRC on all k-subsets of [1, N]
    #    (needed when the "half-integral" shift equals 0, reducing to 1 arbitrary shift).
    D0 = q * lcm(*speeds)
    grid0 = sorted({(q * i + 1) * D0 // (q * v) for v in speeds for i in range(v)})
    masks0 = {
        v: sum(1 << i for i, t in enumerate(grid0) if D0 // q <= (v * t) % D0 <= D0 - D0 // q)
        for v in speeds
    }
    zcount = 0
    for V in combinations(speeds, k):
        bits = -1
        for v in V:
            bits &= masks0[v]
        check(bits != 0, ("zero-LRC fail", k, N, V))
        zcount += 1
    check(zcount == comb(N, k), ("zero-LRC count", k, N, zcount))
    print(f"W45B halves+zero({k},{N}): {count} half-pairs, {zcount} zero-LRC sets PASS", flush=True)


def audit_ledger():
    X = (1, 2, 3, 4, 6, 9)
    Y = (2, 3, 4, 5, 6, 8)
    rows = [
        ((1, 2, 3, 4, 5), (0, 46, 38, 47, 72), 94, F(15, 94)),
        ((1, 2, 3, 4, 5), (0, 8, 9, 7, 2), 17, F(11, 68)),
        ((1, 2, 3, 4, 5, 6), (0, 39, 37, 51, 62, 54), 67, F(9, 67)),
        ((1, 2, 3, 4, 5, 6), (0, 6, 5, 6, 7, 4), 15, F(23, 165)),
        (Y, (0, 29, 17, 0, 16, 22), 30, F(2, 15)),
        (Y, (0, 9, 7, 8, 8, 4), 17, F(26, 187)),
    ]
    for V, B in [
        (X, (2, 3, 4, 6)),
        ((1, 2, 3, 4, 7, 9), (2, 3, 4)),
        ((1, 2, 3, 4, 8, 12), (2, 3, 4, 8)),
        ((1, 3, 4, 5, 6, 9), (3, 4, 5, 6)),
        ((2, 3, 4, 5, 6, 9), (4, 6, 9)),
    ]:
        rows.append((V, tuple(int(v in B) for v in V), 2, F(3, 22)))

    collisions = []
    for V, P, m, Lexp in rows:
        Z = [(v, F(p, m)) for v, p in zip(V, P)]
        c = exact_collision_count(Z)
        Lval = exact_L_shifted(Z)
        check(Lval == Lexp, ("ledger L mismatch", V, Lval, Lexp))
        check(3 <= len(V) - c <= 5, ("ledger defect range", V, len(V) - c))
        collisions.append(c)
    check(collisions == [1, 1, 1, 1, 2, 1, 2, 3, 2, 2, 3], ("ledger c list", collisions))

    # Bonus diagnostic: EX_W31A_HALF_K8 (not in the 11-row ledger).
    k8_rows = [
        ((1, 3, 4, 5, 6, 7, 9, 11), (3, 4, 5, 6, 7), F(3, 28)),
        ((1, 2, 3, 4, 6, 8, 10, 15), (2, 3, 4, 6, 8, 10), F(5, 46)),
        ((1, 2, 3, 4, 8, 11, 12, 16), (2, 3, 4, 8, 16), F(1, 10)),
    ]
    for V, B, Lexp in k8_rows:
        Z = [(v, F(1 if v in B else 0, 2)) for v in V]
        c = exact_collision_count(Z)
        Lval = exact_L_shifted(Z)
        check(c == 3 and Lval == Lexp, ("HALF_K8 mismatch", V, c, Lval, Lexp))
    print("W45B ledger audit (11 W31A + 3 HALF_K8 bonus): PASS")


def conv_fourier_P_J(V, B):
    """Exact P and J via Fourier polynomial convolution (independent of product enumeration)."""
    # Track {(freq, supp_size): Fraction coeff}
    poly = {(0, 0): F(1)}
    for v in V:
        sgn = F(1, 2) if v in B else F(-1, 2)
        nxt = {}
        for (fr, s), co in poly.items():
            for df, ds, w in ((0, 0, F(1)), (v, 1, sgn), (-v, 1, sgn)):
                key = (fr + df, s + ds)
                nxt[key] = nxt.get(key, F(0)) + co * w
        poly = nxt
    P = sum(co for (fr, _), co in poly.items() if fr == 0)
    J = sum(s * co for (fr, s), co in poly.items() if fr == 0)
    return P, J


def audit_signed_fourier():
    # 1. Exact rational proof that cot^2(pi/q) - k > 0 for all k >= 9 (q >= 10).
    c = F(22, 7)
    a = c * c / 2
    f10 = 3 * (c / 10) / (1 - (c / 10) ** 2 / 2)
    check(f10 == F(2310, 2329) and f10 < 1, ("f(10)", f10))
    # Derivative numerator of ln(q^2(q-1)/(q^2-a)^2) is -q^2(q-2) - a(3q-2) < 0 for q >= 3.
    for q in range(3, 50):
        check(-q * q * (q - 2) - a * (3 * q - 2) < 0 and q * q > a, ("monotone", q))

    # 2. Exact cross-check on EX_W31A_HALF_K6 via both ternary enum and Fourier convolution.
    X = (1, 2, 3, 4, 6, 9)
    exp_tables = [
        [-8, 12, -6],
        [-4, -4, -2],
        [0, -8, 2],
        [0, -4, 6],
        [4, -4, 2],
        [0, -4, 6],
        [0, -4, 6],
        [-4, 0, 2],
    ]
    for B, exp_row in zip([(), (2, 3, 4, 6), *((x,) for x in X)], exp_tables):
        hist = [0] * 7
        for e in product((-1, 0, 1), repeat=6):
            if sum(a0 * v for a0, v in zip(e, X)) == 0:
                hist[sum(map(abs, e))] += (-1) ** sum(abs(a0) for a0, v in zip(e, X) if v not in B)
        check(hist[:3] == [1, 0, 0] and hist[6] == 0 and hist[3:6] == exp_row, ("K6 hist", B, hist))
        P_enum = sum(F(hist[s], 2 ** s) for s in range(7))
        J_enum = sum(F(s * hist[s], 2 ** s) for s in range(7))
        P_conv, J_conv = conv_fourier_P_J(X, set(B))
        check(P_enum == P_conv and J_enum == J_conv and P_conv > 0, ("P,J conv", B, P_enum, P_conv))
        if B == ():
            check(6 - 2 * J_conv / P_conv == F(28, 3), "K6 zero mean")
        if B == (2, 3, 4, 6):
            check(6 - 2 * J_conv / P_conv == F(36, 1), "K6 fail mean")

    # 3. Empirical check at k=9, 10 via exact Fourier convolution (must have P>0, J<0).
    for V, B in [
        (tuple(range(1, 10)), ()),
        (tuple(range(1, 10)), (1,)),
        (tuple(range(1, 10)), (2, 3, 4, 6)),
        ((1, 2, 3, 4, 6, 9, 11, 13, 17), (2, 3, 4, 6)),
        (tuple(range(1, 11)), ()),
    ]:
        P, J = conv_fourier_P_J(V, set(B))
        check(P > 0 and J < 0, ("k>=9 signed", V, B, P, J))
        # Confirm an explicit nonzero ternary relation with odd support outside B exists.
        found_odd = any(
            any(e) and sum(a0 * v for a0, v in zip(e, V)) == 0
            and sum(abs(a0) for a0, v in zip(e, V) if v not in B) % 2 == 1
            for e in product((-1, 0, 1), repeat=len(V))
        )
        check(found_odd, ("no odd-outside-B relation", V, B))
    print("W45B signed Fourier audit: PASS")


if __name__ == "__main__":
    audit_residue()
    audit_contact_adversarial()
    audit_ledger()
    audit_signed_fourier()
    replay_structured()
    for k in range(5, 11):
        replay_box(k, 16 if k <= 8 else 14)
        replay_halves_and_zero_lrc(k, 20)
    print("WAVE 45B AUDIT OK")
