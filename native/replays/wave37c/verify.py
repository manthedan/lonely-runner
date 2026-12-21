#!/usr/bin/env python3
"""Wave 37C independent cross-audit verifier (Helium) for Wave 34B (Astra) and Wave 33A (Fable 5.2).

Exact int / Fraction arithmetic only. No assert statements, no binary floats, no eval/exec.
Works both standalone in ./wave37c/ (beside ./repo_ref/native) and merged inside native/replays/wave37c/.
"""
import ast
import json
import sys
import time
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _find_native():
    for cand in (HERE.parent / "native", HERE.parent.parent, HERE.parent / "repo_ref" / "native"):
        if (cand / "oracle.py").is_file() and (cand / "replays").is_dir():
            return cand
    raise FileNotFoundError("Could not locate native/ directory containing oracle.py and replays/")


NATIVE = _find_native()
sys.dont_write_bytecode = True
sys.path.insert(0, str(NATIVE))
import oracle  # noqa: E402


def check(cond, msg):
    if not cond:
        raise ValueError("AUDIT CHECK FAILED: " + str(msg))


def _extract_string_constant(py_path, name):
    tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == name:
                    if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                        return node.value.value
    raise ValueError(f"String constant {name} not found in {py_path}")


def _extract_oracle_binary_contact_signed(oracle_path):
    tree = ast.parse(oracle_path.read_text(encoding="utf-8"), filename=str(oracle_path))
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "binary_contact":
            for stmt in node.body:
                if isinstance(stmt, ast.Assign):
                    for target in stmt.targets:
                        if isinstance(target, ast.Name) and target.id == "signed":
                            if isinstance(stmt.value, ast.Constant) and isinstance(stmt.value.value, str):
                                return stmt.value.value
    raise ValueError("Could not extract signed Q/D/L table from oracle.py binary_contact()")


def _extract_w33a_data(py_path):
    tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "DATA":
                    call = node.value
                    if (
                        isinstance(call, ast.Call)
                        and isinstance(call.func, ast.Attribute)
                        and call.func.attr == "loads"
                        and len(call.args) == 1
                        and isinstance(call.args[0], ast.Constant)
                        and isinstance(call.args[0].value, str)
                    ):
                        return json.loads(call.args[0].value)
    raise ValueError(f"DATA json.loads string not found in {py_path}")


# ---------------------------------------------------------------- Wave 34B
def audit_w34b_barrier_and_qdl():
    # EX_W34B_PARITY: f_odd = 1/4, f_even = 3/4 on (0,2), 0 elsewhere.
    f_odd, f_even = F(1, 4), F(3, 4)
    mass = 2 * (f_odd + f_even) / 2
    check(mass == 1, "EX_W34B_PARITY mass != 1")

    # 1. Check ALL 182 linear Q/D/L rows of THM_BINARY_CONTACT directly on EX_W34B_PARITY.
    signed = _extract_oracle_binary_contact_signed(NATIVE / "oracle.py")
    m = 28
    H = 5 * m // 2  # 70 bins covering [0, 5/2)
    kinds = [0, 0, 0, 0]
    terms = 0
    min_row_val = None
    for line in signed.splitlines():
        key, *parts = line.split()
        i, *p, a, b, w = map(int, parts)
        check(0 <= a < 4 and 0 <= b < 4 and (a | b) & 1 and w > 0, "Q/D/L header")
        images = []
        if key == "Q":
            K = 2 if 4 * (i + 1) <= m else 3
            images = [(j, 0, j * i, j * (i + 1)) for j in range(1, K + 1)]
            kinds[0] += 1
        elif key == "D":
            num, den = p
            for j in range(1, (H - 1) // i + 1):
                for n in range(j + 1):
                    if m * abs(j * num - n * den) < (i + 1) * den:
                        images.append((j, -n, j * i, j * (i + 1)))
            kinds[1] += 1
        else:
            h, s = p
            check(key == "L" and abs(s) == 4, "L header")
            if m <= i < 2 * m:
                pairs = [(0, 1), (0, 2)] + [(1, k) for k in range(-3, 4)]
                kinds[2] += 1
            else:
                pairs = [(j, k) for j in (1, 2) for k in range(-2, 2)]
                kinds[3] += 1
            for j, k in pairs:
                left = j * h + k * i
                images.append((j, k, left, left + j * s + k))
        check(bool(images), "nonempty Q/D/L images")
        terms += len(images)
        # Evaluate the row expectation under EX_W34B_PARITY (support [0, 2m) = bins 0..55).
        row_val = F(0)
        for j, k, left, right in images:
            check(left != right, "non-flat Q/D/L image")
            g = gcd(j, k)
            d = 4 * (g & -g)
            check(32 % d == 0, "dyadic step divides 32")
            c = (j * a + k * b) % d
            n_odd = 0
            n_even = 0
            for z in range(c, 32, d):
                if z & 1:
                    n_odd += d
                else:
                    n_even += d
            check(n_odd + n_even == 32, "parity mass sum")
            avg_mark = F(n_odd, 32) * f_odd + F(n_even, 32) * f_even
            low, high = sorted((left, right))
            in_supp = 0
            for t in range(low, high):
                v = t if t >= 0 else -1 - t
                if v < 2 * m:
                    in_supp += 1
            row_val += F(in_supp, high - low) * avg_mark
        check(row_val >= 1, ("EX_W34B_PARITY failed Q/D/L row", line, row_val))
        if min_row_val is None or row_val < min_row_val:
            min_row_val = row_val
    check(tuple(kinds) == (19, 53, 45, 65) and terms == 1139, ("Q/D/L counts", kinds, terms))

    # 2. Check THM_FOUR_RAYS, THM_TERNARY_CARRY, THM_ODD_TRIPLES, THM_SCALAR_MIDPOINT, sharpness & failures.
    for cap in (F(9, 4), F(17, 8), F(2001, 1000)):
        q = F(9, 5)
        h = F(1, 5) + (cap - 2) / 2
        check(1 < q < 2 and 0 < h < q / 2 and 0 < q - h < 2, "midpoint frame range")
        check(2 < q + h < cap and 2 * q - h > cap and 2 * q > cap, "q+h eligible above 2, 2q-h above cap")
        for n in (3, 4):
            for k in range(1, n + 1):
                for t in (F(0), F(1, 4), F(1, 3) - F(1, 10000)):
                    s = k * (1 - t) + (n - k) * t
                    mx = 1 - t
                    check(s + mx >= 2, "THM_ODD_TRIPLES / S+m>=2")
                    check(s >= F(4, 3) or s + mx >= 2, "THM_TERNARY_CARRY")
                    check(mx > F(2, 3) or s >= F(8, 5), "THM_FOUR_RAYS")
                    check(s >= 1, "THM_SCALAR_MIDPOINT")
        # Sharpness at t = 1/3: S = 4/3, m = 2/3 violates THM_FOUR_RAYS.
        t_cut = F(1, 3)
        check(F(1) + t_cut == F(4, 3) and 1 - t_cut == F(2, 3) and F(1) + t_cut < F(8, 5), "t=1/3 sharp")
        # Inverse failure & strengthened odd price failure at t = 1/4: S = 5/4, m = 3/4, S+m = 2.
        s4, m4 = F(1) + F(1, 4), F(1) - F(1, 4)
        check(s4 + m4 == 2 and s4 < F(4, 3) and s4 + m4 < 2 + min(F(1, 50), 4 * (1 - m4)), "t=1/4 failures")
        check(m4 != 1 and (s4 != F(8, 5) or m4 != F(2, 5)), "t=1/4 not full or balanced 2/5")

    # 3. Check Step 3 two-direction exclusion algebraic identity (including U < 1/2!).
    # 1 = xV + yU = (x-y)V + y(U+V) > (x-y)/2 + y = (x+y)/2 > 1 when x>=y>0, x+y>2, U+V>1, V>1/2, U>0.
    for x, y, U, V in (
        (F(3, 2), F(3, 5), F(1, 5), F(9, 10)),
        (F(7, 5), F(61, 100), F(99, 200), F(51, 100)),
        (F(11, 10), F(101, 100), F(1, 10), F(91, 100)),
    ):
        lhs = x * V + y * U
        decomp = (x - y) * V + y * (U + V)
        check(lhs == decomp and decomp > (x + y) / 2 and (x + y) / 2 > 1, "two-dir algebraic repair")

    # 4. Midpoint frame determinants and mod-6 quarter branch screen.
    forms = ((1, 0), (0, 1), (1, -1), (1, 1))
    check(sorted(abs(a * d - b * c) for (a, b), (c, d) in combinations(forms, 2)) == [1] * 5 + [2], "midpoint dets")
    triples = [(a, b, (a + b) % 6) for a, b in product(range(6), repeat=2) if gcd(a, b, 6) == 1]

    def ok4(x, y, z):
        s, mx = x + y + z, max(x, y, z)
        return s + mx >= 8 and (3 * mx > 8 or 5 * s >= 32)

    survivors = []
    for A in product(range(5), repeat=6):
        if any(A[i] + A[(2 * i) % 6] < 4 for i in range(6)):
            continue
        lo = [0] * 6
        for i in range(6):
            lo[(2 * i) % 6] = max(lo[(2 * i) % 6], 4 - A[i])
        for a, b, c in triples:
            while lo[c] <= 4 and not ok4(A[a], A[b], lo[c]):
                lo[c] += 1
        if sum(lo) + sum(A) > 24:
            continue
        for B in product(*(range(i, 5) for i in lo)):
            if sum(A) + sum(B) <= 24 and all(ok4(A[a], B[b], B[c]) for a, b, c in triples):
                survivors.append((A, B))
    expected = {((4, 0) * 3,) * 2, ((3, 1) * 3,) * 2, ((4,) * 6, (0,) * 6), ((3,) * 6, (1,) * 6)}
    check(set(survivors) == expected, "branch screen survivors")
    return len(survivors), min_row_val, terms


def audit_w34b_binary_lifts():
    primes = (5, 7, 11, 13, 17, 19, 23)
    cells = []
    for bits in product((0, 1), repeat=len(primes)):
        w = prod(F(1 if i else q - 1, q) for i, q in zip(bits, primes))
        r = prod(1 - F(1, q) for i, q in zip(bits, primes) if i)
        cells.append((w, r))
    check(sum(w for w, _ in cells) == 1, "tail probability sum")
    cuts = (1, 8, 355, 1428, 2247, 2344, 2500)
    for a, b in zip(cuts, cuts[1:]):
        bound = sum(w * min(F(1), 21 * (F(5400 + b, 10000) / r) ** 90) for w, r in cells)
        check(bound < F(a, 10000), ("tail bound", a, b, bound))

    # Step 7 deficit control: t <= 3W^2 => W >= 10t for 0 < t <= 1e-4.
    H = F(9999, 10000)
    T = F(1539, 1000)
    check(300 * (1 - H) < 1, "W >= 10t")

    # Step 8: exact exhaustive test over all 13575 first-digit mod-5 heavy masks.
    pts5 = [(x, y, (x + y) % 5) for x, y in product(range(5), repeat=2) if x or y]
    check(len(pts5) == 24, "punctured F_5^2 size")
    masks5 = [s for s in range(32) if s.bit_count() <= 3]
    check(len(masks5) == 26, "subsets of F_5 of size <= 3")
    tested = 0
    for h in product(masks5, repeat=3):
        B = sum(s.bit_count() for s in h)
        if not (1 <= B <= 7):
            continue
        N = [pt for pt in pts5 if not any((s >> x) & 1 for s, x in zip(h, pt))]
        freq = [v for col in zip(*N) for v in Counter(col).values()]
        check(any(16 * len(N) - 10 * sum(max(v - d, 0) for v in freq) >= d * (77 - 10 * B) for d in range(1, 6)), ("mod5", h))
        tested += 1
    check(tested == 13575, ("mask count", tested))
    check(5 * T + 7 * (1 - H) < F(77, 10) and 4 * H > 5 * F(3, 4) and 8 * H > 5 * T, "mod5 rounding caps")
    # Pairwise determinants of (x, y, x+y, x+2y) are units at all primes >= 5.
    forms4 = ((1, 0), (0, 1), (1, 1), (1, 2))
    check(all(abs(a * d - b * c) in (1, 2) for (a, b), (c, d) in combinations(forms4, 2)), "x+2y dets")

    # Step 9 & 10: higher ternary & binary incidences + carry obstruction.
    for p in (2, 3):
        pts = [(x, y, (x + y) % p) for x, y in product(range(p), repeat=2)]
        for h in product(range(2**p - 1), repeat=3):
            k = sum(s.bit_count() for s in h)
            N = [pt for pt in pts if not any((s >> x) & 1 for s, x in zip(h, pt))]
            if p == 3 and k == 2 and max(s.bit_count() for s in h) == 1:
                check(len(N) == 4 and all(max(Counter(col).values()) <= 2 for col in zip(*N)), "F_3 corners")
            if p == 3 and k == 3:
                check(len(N) >= 2, "F_3 k=3")
            if p == 3 and k == 4:
                check(len(N) >= 1, "F_3 k=4")
            if p == 2 and k == 3 and not N:
                check(any(all((s >> x) & 1 for s, x in zip(h, pt)) for pt in pts), "F_2 concurrence")
                # Check exclusive points: each heavy line has 1 exclusive point, each nonheavy symbol appears on 2.
                excl = [pt for pt in pts if sum((s >> x) & 1 for s, x in zip(h, pt)) == 1]
                check(len(excl) == 3, "F_2 exclusive points")
                nh_counts = [sum(1 for pt in excl if not ((h[r] >> pt[r]) & 1)) for r in range(3)]
                check(nh_counts == [2, 2, 2], "each nonheavy symbol seen twice => 3+0.8V >= 3+0.7V")

    check(min(2 * H + 2 * T, 3 * H + 2 * T - 1, 4 * H + T, 5 * H) > 3 * T, "Step 9 ternary bounds")
    d = T - F(3, 2)
    m_bound = F(3, 4) + 2 * d
    check(min(2 * H + F(3, 2), 2 * H + 3 - 2 * m_bound, 3 * H + F(3, 2)) > 3 + 8 * d, "Step 10 sibling bounds")
    check(2 * d / F(7, 10) < F(1, 5) and (1 + 2 * d / F(7, 10)) / 2 < F(3, 4), "Step 10 lift and mean bounds")
    # Also verify exact stronger 0.8V constant (2*0.1 = 0.2 deficit bound).
    check(2 * d / F(8, 10) < 2 * d / F(7, 10) and F(3, 4) + d < m_bound, "Step 10/11 conservative margins")

    lifts = 0
    for bits in product(range(2), repeat=6):
        v = [idx % 2 + 2 * z for idx, z in enumerate(bits)]
        if all((v[x] + v[2 + y] - v[4 + (x + y) % 2]) % 4 == 0 for x, y in product(range(2), repeat=2)):
            lifts += 1
    check(lifts == 0, "mod-4 binary carry obstruction")

    # Step 13: ternary Haar averaging + unary price identities.
    law = [pt for pt in ((i, j, (i + j) % 3) for i, j in product(range(3), repeat=2) if i or j) if 0 in pt]
    check(len(law) == 6 and all(Counter(col) == {0: 2, 1: 2, 2: 2} for col in zip(*law)), "ternary Haar")
    check(2 * H - 1 == F(4999, 5000) and F(3, 2) + 3 * F(13, 1000) == T and 1 + F(539, 1000) == T, "unary prices")
    check(F(3, 2) + F(539, 1000) * F(3, 2) >= T, "mod-12 concurrent bound")
    check((1 - H) / (1 - F(999, 1000)) == F(1, 10), "conditional Markov 9/10")
    return tested


def audit_w34b_packing():
    rows_txt = _extract_string_constant(NATIVE / "replays" / "wave34b" / "verify.py", "ROWS")
    A, B, Y = [], [], []
    R = [F(0)] * 64
    denom = 542878200
    for line in rows_txt.strip().splitlines():
        key, *args = line.split()
        *v, w = map(int, args)
        check(w > 0, "positive row weight")
        y = F(w, denom)
        z = [F(0)] * 64
        if key == "P":
            (i,) = v
            check(0 <= i < 6 or 12 <= i < 16, "pure bin range at C=9/4")
            for t in (i, 32 + i, 32 + 2 * i, 33 + 2 * i):
                z[t] += F(1, 2)
            B.append(F(1))
        else:
            l, u, vv, ww, a, b = v
            check((a, b) in ((0, 1), (1, 0), (1, 1)), "primitive parity pair")
            for x, h in ((l, vv), (u, ww)):
                check(x >= 0 and h >= 0 and x + h <= 32, "support in [0,2]")
                if key == "M":
                    check(h >= 18 and x + 2 * h <= 48 and x + h >= 16, "mixed region at C=9/4")
                else:
                    check(key == "O" and 2 * x + h >= 36 and x + 2 * h >= 36, "ordinary region at C=9/4")
            for i0, j0, c0 in ((l, u, a), (vv, ww, b), (l + vv, u + ww, (a + b) % 2)):
                check(i0 != j0, "non-flat triple segment")
                for t in range(min(i0, j0), max(i0, j0)):
                    z[32 * (1 - c0) + t] += F(1, abs(j0 - i0))
            R = [r + y * t for r, t in zip(R, z)]
            B.append(F(3, 2))
        A.append(z)
        Y.append(y)
    check(len(A) == 57, ("row count", len(A)))
    c = [F(1, 2)] * 64
    obj = oracle.verify_lp_dual_exact(A, B, c, Y)
    check(obj == 16, ("LP dual bound", obj))
    check(all(sum(y * row[t] for y, row in zip(Y, A)) == c[t] for t in range(64)), "LP tightness on all 64 bins")
    triple_mult = sum(y for y, b in zip(Y, B) if b != 1)
    check(triple_mult == F(32, 5), ("triple mult", triple_mult))
    # Verify I subset pure range (0, 3/8) U (3/4, 1) and I disjoint from 2I.
    I = [3, 4, 5, *range(20, 24), *range(48, 64)]
    check(all(0 <= i < 24 or 48 <= i < 64 for i in I), "I inside pure range")
    check(not set(I).intersection({2 * i + j for i in I for j in range(2)}), "I and 2I disjoint")
    L = sum(min(R[i // 4], R[32 + i // 4], 2 * R[32 + i // 2]) for i in I) / 64
    h6 = F(13, 1000) * L / F(539, 1000)
    h12 = F(39, 1000) * (triple_mult / 16) / F(539, 1000)
    check(L == F(27, 640) and h6 == F(351, 344960) and h12 == F(78, 2695), ("measures", L, h6, h12))
    check(h6 > F(1, 1000) and h12 > F(1, 35), "threshold comparisons")
    return len(A), L, h6, h12


# ---------------------------------------------------------------- Wave 33A
def _min_equal(n, W, Y, Z):
    best = [None]
    ones = []

    def rec(i, zr, cost):
        if i == W:
            if best[0] is None or cost < best[0]:
                best[0] = cost
            return
        c = cost + Y[i]
        for k in ones:
            c += Z[k][i]
        ones.append(i)
        rec(i + 1, 0, c)
        ones.pop()
        if zr + 1 < n:
            rec(i + 1, zr + 1, cost)

    rec(0, 0, 0)
    return best[0]


def _valid_words(n, W):
    out = []

    def rec(pref, zr):
        if len(pref) == W:
            out.append(tuple(pref))
            return
        rec(pref + [1], 0)
        if zr + 1 < n:
            rec(pref + [0], zr + 1)

    rec([], 0)
    return out


def _cyclic_law_ok(n, p, W, cert):
    K = 512 * n
    tot = sum(c for _, c in cert)
    check(tot > 0 and all(isinstance(c, int) and c > 0 for _, c in cert), "primal weights")
    mean = 0
    pair = [0] * W
    for hx, c in cert:
        m = int(hx, 16)
        check(0 <= m < (1 << W), "word bit width")
        w = [(m >> (W - 1 - i)) & 1 for i in range(W)]
        check(all(any(w[(i + t) % W] for t in range(n)) for i in range(W)), "cyclic n-window coverage")
        ones = [i for i in range(W) if w[i]]
        s = set(ones)
        mean += c * len(ones)
        for d in range(1, W):
            pair[d] += c * sum(1 for i in ones if (i + d) % W in s)
    mean_f = F(mean, W * tot)
    check(p - p * p / K <= mean_f <= p, ("mean window", n, mean_f, p))
    check(all(F(pair[d], W * tot) <= p * p for d in range(1, W)), ("pair bound", n))
    return mean_f, p - mean_f


def _bathtub_ok(n, j):
    p = F(j, n * n)
    left, mean, r = F(1), F(0), n
    while left > 0 and r >= 1:
        q = min(p, left)
        mean += q * r
        left -= q
        r -= 1
    return left == 0 and mean * p >= 1


def _min_marked(n, Ln, W, YU, YD, ZUU, ZDD, ZUD):
    h1, h2 = n // 2, Ln // 2
    w = [0] * W
    us, ds = [], []
    best = [None]

    def ok(i):
        g = i + 1 - h2
        if g < h2 or g > W - h2:
            return True
        return any(w[k] == 2 for k in range(g - h2, g + h2)) or any(w[k] == 1 for k in range(g - h1, g + h1))

    def rec(i, cost):
        if i == W:
            if best[0] is None or cost < best[0]:
                best[0] = cost
            return
        w[i] = 0
        if ok(i):
            rec(i + 1, cost)
        w[i] = 1
        c = cost + YU[i]
        for k in us:
            c += ZUU[k][i]
        for k in ds:
            c += ZUD[i][k]
        us.append(i)
        if ok(i):
            rec(i + 1, c)
        us.pop()
        w[i] = 2
        c = cost + YD[i]
        for k in ds:
            c += ZDD[k][i]
        for k in us:
            c += ZUD[k][i]
        ds.append(i)
        if ok(i):
            rec(i + 1, c)
        ds.pop()
        w[i] = 0

    rec(0, 0)
    return best[0]


def audit_w33a():
    data = _extract_w33a_data(NATIVE / "replays" / "wave33a_fable" / "verify.py")
    J = {2: 3, 3: 4, 4: 6, 5: 7, 6: 9, 7: 10, 8: 12}

    # S1: equal-length duals (direct min_equal + independent oracle.verify_lp_dual_exact).
    seen_d = {}
    for n, jbad, W, Y, Zl in data["eq_dual"]:
        check(W <= 2 * n * n and jbad == J[n] - 1, "eq_dual target")
        check(len(Y) == W and len(Zl) == W * (W - 1) // 2, "eq_dual dims")
        check(all(isinstance(v, int) and v >= 0 for v in Y + Zl), "eq_dual nonneg")
        Z = [[0] * W for _ in range(W)]
        for (i, k), v in zip(combinations(range(W), 2), Zl):
            Z[i][k] = v
        g = _min_equal(n, W, Y, Z)
        check(g * n**4 > jbad * n * n * sum(Y) + jbad * jbad * sum(Zl), ("eq_dual margin", n))
        p = F(jbad, n * n)
        prs = list(combinations(range(W), 2))
        ws = _valid_words(n, W)
        cr = [p] * W + [p * p] * len(prs)
        A = [[-w[i] for w in ws] + [cr[i]] for i in range(W)]
        A += [[-(w[i] * w[k]) for w in ws] + [cr[W + q]] for q, (i, k) in enumerate(prs)]
        A.append([1] * len(ws) + [0])
        T = p * sum(Y) + p * p * sum(Zl)
        y = [F(v) / T for v in Y + Zl] + [F(g) / T]
        lb = oracle.verify_lp_dual_exact(A, [0] * (len(A) - 1) + [1], [0] * len(ws) + [1], y)
        check(lb == F(g) / T and lb > 1, ("eq_dual oracle", n))
        seen_d[n] = jbad
    check(sorted(seen_d) == list(range(2, 9)), "eq_dual coverage")

    # S2: equal-length primals + bathtub + nine-bits replay.
    seen_p = {}
    slacks = {}
    for n, pn, pd, W, cert in data["eq_primal"]:
        check(W == 2 * n * n and F(pn, pd) == F(J[n], n * n), "eq_primal target")
        _, sl = _cyclic_law_ok(n, F(pn, pd), W, cert)
        seen_p[n] = len(cert)
        slacks[n] = sl
    check(sorted(seen_p) == list(range(2, 9)), "eq_primal coverage")
    check(slacks[3] > 0, "n=3 borderline uses mean window")
    # Nine fair bits (n=2): cell = indicator of nondecrease.
    cnt = [0] * 8
    pr = {}
    for m in range(512):
        b = [(m >> i) & 1 for i in range(9)]
        x = [1 if b[i] <= b[i + 1] else 0 for i in range(8)]
        check(all(x[i] + x[i + 1] >= 1 for i in range(7)), "nine bits cov")
        for i in range(8):
            cnt[i] += x[i]
            for k in range(i + 1, 8):
                pr[(i, k)] = pr.get((i, k), 0) + x[i] * x[k]
    check(all(F(c, 512) == F(3, 4) for c in cnt) and max(pr.values()) * 16 <= 9 * 512, "nine bits moments")
    for n in range(2, 9):
        j = J[n]
        check(j == (3 * n) // 2 and _bathtub_ok(n, j) and not _bathtub_ok(n, j - 1), ("bathtub", n))
        check(F(j - 1, n) < F(3, 2) < F(n + 1) * (j + F(5, 4)) / (n * n), ("straddle", n))

    # S3: two-length word test at n=4 (with explicit upper-triangularity and zero-diagonal checks).
    bad = {6: {(5, 0)}, 8: {(5, 0)}, 12: {(5, 0)}}
    for n, Ln, W, j1, j2, YU, YD, ZUU, ZDD, ZUD in data["mk_dual"]:
        check(n == 4 and Ln in (6, 8, 12) and W <= 2 * n * n, "mk_dual header")
        for M in (ZUU, ZDD):
            check(all(M[i][k] == 0 for i in range(W) for k in range(i + 1)), "ZUU/ZDD strictly upper")
        check(all(ZUD[i][i] == 0 for i in range(W)), "ZUD zero diagonal")
        flat = YU + YD + [v for M in (ZUU, ZDD, ZUD) for row in M for v in row]
        check(all(isinstance(v, int) and v >= 0 for v in flat), "mk_dual nonneg")
        g = _min_marked(n, Ln, W, YU, YD, ZUU, ZDD, ZUD)
        pU, pD = F(j1, n * n), F(j2, n * n)
        rhs = (
            pU * sum(YU)
            + pD * sum(YD)
            + pU * pU * sum(map(sum, ZUU))
            + pD * pD * sum(map(sum, ZDD))
            + pU * pD * sum(map(sum, ZUD))
        )
        check(g > rhs, ("mk_dual margin", Ln, j1, j2))
        bad[Ln].add((j1, j2))
    check(bad[6] == {(5, 0), (3, 1), (2, 2), (0, 3)}, "Ln=6 corners")
    check(bad[8] == {(5, 0), (3, 1), (1, 2)}, "Ln=8 corners")
    check(bad[12] == {(5, 0), (2, 1)}, "Ln=12 corners")
    dom = lambda pt, S: any(pt[0] <= a and pt[1] <= b for a, b in S)
    check(all(dom((a, b), bad[8]) for a in range(6) for b in range(3) if a + 2 * b <= 5), "l=2 grid")
    check(all(dom((a, b), bad[12]) for a in range(6) for b in range(2) if a + 3 * b <= 5), "l=3 grid")
    check(all(dom((a, b), bad[6]) for a in range(6) for b in range(4) if 2 * a + 3 * b <= 10), "l=3/2 grid")
    n, pn, pd, W, cert = data["eq_half"]
    check((n, F(pn, pd), W) == (4, F(11, 32), 32), "eq_half target")
    _cyclic_law_ok(n, F(pn, pd), W, cert)

    # S4: 3/2 ladder and six-point Gram inequality via rational pi bounds 3 < pi < 22/7.
    mu = F(3, 2)
    a, b = F(1, 3), F(1)
    check(mu * (b - a) == 1 and mu * (b * b - a * a) / 2 == 1 / mu, "uniform gap law")
    check(mu + mu * mu * (1 - 2 * a) == F(9, 4), "renewal overshoot 9/4 at r=1")
    for k in range(1, 41):
        lo, hi = F(2 * k - 1, 3), F(2 * k + 1, 3)
        check(mu * (hi - lo) == 1 and (lo + hi) / 2 == k / mu and hi == F(2 * (k + 1) - 1, 3), "covering slot")
        check(F(1, 2) * 2 == 1 and F(2 * k - 1 + 2 * k + 1, 2) == 2 * k, "packing slot")
    grid = [F(i, 6) for i in range(1, 13)]
    for L in (F(1, 2), F(1), F(3, 2)):
        for l1, l2 in product(grid, repeat=2):
            a1, a2 = min(l1, L), min(l2, L)
            u = ((l1 - a1) + (l2 - a2)) / 2
            A0, B0 = abs(l1 - l2) / 2, (l1 + l2) / 2
            lo = max(A0 - u, F(0))
            check(((B0 - u) ** 2 - lo**2) / 2 == a1 * a2 / 2, "pair charge identity")
    c_upper = -F(2) / (3 * F(22, 7))
    c_lower = -F(2) / (3 * F(3))
    check(c_upper == F(-7, 33) and c_lower == F(-2, 9), "rational pi sinc bounds")
    check(1 + 4 * c_lower == F(1, 9) and 1 + 4 * c_lower > 0, "5 points PSD")
    check(1 + 5 * c_upper == F(-2, 33) and 1 + 5 * c_upper < 0, "6 points fail Gram")
    # Lattice n=2 zeros: P(1,1)<=4/9 <=> P(0,0)<=1/9 by inclusion-exclusion.
    check(1 - F(2, 3) - F(2, 3) + F(4, 9) == F(1, 9), "lattice n=2 inclusion-exclusion")
    q = F(1, 3)
    check(q * 3 == 1 and q * (2 + 3 + 4) == 1 / q, "lattice n=2 bathtub")
    phi = F(1 + 2 * (-1), 3)
    check(phi == F(-1, 3) and 1 + 3 * phi == 0 and 1 + 4 * phi == F(-1, 3), "lattice n=2 Gram fails at 5")

    # S5: ratio window, union bound, homogenization falsifiers.
    check(F(19, 12) / F(3, 2) == F(19, 18) and F(8195, 5184) / F(3, 2) == F(8195, 7776), "ratio window")
    for p in (F(1, 2), F(1, 3), F(3, 4)):
        lag1 = (p + p * p) / 2
        check(lag1 > p * p and lag1 / (p * p) == (1 + p) / (2 * p), "subdivision")
    check((F(1, 2) + F(1, 4)) / 2 / F(1, 4) == F(3, 2), "subdivision ratio at 1/2")
    for w in (F(1, 2), F(1, 3), F(9, 10)):
        check((w * F(1, 4)) / (w * F(1, 2)) ** 2 == 1 / w and 1 / w > 1, "scale mixture")
    for a, b in ((F(1, 2), F(3, 2)), (F(2, 3), F(4, 3)), (F(1), F(2))):
        for q_val in (F(1, 2), F(2, 3), F(9, 10)):
            check(2 * (1 - q_val) <= 1 and a + q_val * (b - a) >= (a + b) / 2, "two-length union bound")
    return len(seen_d), len(seen_p), len(data["mk_dual"])


def main():
    t0 = time.perf_counter_ns()
    n_surv, min_qdl, n_terms = audit_w34b_barrier_and_qdl()
    n_masks = audit_w34b_binary_lifts()
    n_rows, L, h6, h12 = audit_w34b_packing()
    print(f"W34B PASS: {n_surv} branch survivors, EX_W34B_PARITY min Q/D/L={min_qdl} ({n_terms} terms), "
          f"{n_masks} mod-5 masks, {n_rows}-row LP L={L} H6>={h6} H12>={h12}")
    nd, np_, nm = audit_w33a()
    print(f"W33A PASS: {nd} equal duals (oracle+exact), {np_} equal primals, {nm} two-length duals, "
          f"6-pt Gram <= -2/33, homogenization witnesses exact")
    ms = (time.perf_counter_ns() - t0) // 10**6
    print(f"WAVE 37C CROSS-AUDIT PASSED in {ms} ms")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
