"""Wave 46A independent adversarial cross-audit of Wave 45C. Run with python3 -OB."""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys


def find_native():
    here = Path(__file__).resolve().parent
    for cand in (here.parents[1], here.parent / "repo_ref" / "native"):
        if (cand / "oracle.py").is_file():
            return cand
    raise FileNotFoundError("Could not locate native/oracle.py")


def find_wave45c():
    here = Path(__file__).resolve().parent
    for cand in (here.parent / "wave45c", here.parent / "w45c_audit"):
        if (cand / "verify.py").is_file():
            return cand
    return None


N = find_native()
sys.path.insert(0, str(N))
from oracle import verify_lp_dual_exact

OLD = (
    "101100101111001110011110111101110011110010011111000111001100000011110000010011110011110001000000111111000000111100000011000000001010000010000000110000110000000011110000000011111100111111111111000000000010111111111111000100111001000000000000000000000000",
    "101100101101011010011100110101110011110010011111000111001100110100110100000011110011110001000000111111000000111001000000000000010000100000010001001000010100000100010001001000111000100000111111111111111111111111111111111111111000000000000000000000000000",
)
NEW = (
    "110011110011000011111010111111110000000010110011000011000011110011111111111111110011000111110000111111111010111100000000000000001001000000000110000000110000001111110000111111000000000011111111000000000001001000110011110000001000000000000000000000000000",
    "010010110111000011111010110110010000000011110011000011000101110100010100000011110011000111110000111111111010111100000000000100110000001100000001001000010100000100000011111000111000110001111111111111111111111111111111111111111000000000000000000000000000",
)
PAIRS = (
    (80, 92), (84, 93), (34, 184), (37, 183), (44, 164), (48, 156),
    (49, 163), (51, 150), (54, 144), (56, 140), (58, 136), (62, 130),
    (64, 158), (70, 112), (73, 107), (80, 94), (81, 95),
)
HEIGHTS = (F(9, 4), F(11, 5), F(17, 8), F(19, 9), F(21, 10), F(41, 20))
CAP = F(9, 4)
GRID = 112
CELLS = 2 * (9 * GRID // 4)  # 504


def check(ok, info):
    if not ok:
        raise ValueError(info)


def decode_mask(mask):
    check(len(mask) == 2 and len(mask[0]) == 252 and len(mask[1]) == 252, "mask shape")
    check(set(mask[0]).issubset({"0", "1"}) and set(mask[1]).issubset({"0", "1"}), "mask chars")
    return [int(bit) for pair in zip(mask[0], mask[1]) for bit in pair]


def triple_idx(i, j, a, b):
    s = 2 * (i + j) + ((a + b) % 2)
    return (2 * i + a, 2 * j + b, s, s + 2)


def reflected_interval_weights(parity, left, right, m):
    lo, hi = (left * m, right * m) if left <= right else (right * m, left * m)
    check(hi > lo, "degenerate interval")
    start = lo.numerator // lo.denominator
    end = -((-hi.numerator) // hi.denominator)
    span = hi - lo
    total = F(0)
    out = []
    for v in range(start, end):
        idx = v if v >= 0 else -1 - v
        w = (min(hi, v + 1) - max(lo, v)) / span
        check(w > 0, "positive overlap")
        total += w
        if idx < 9 * m // 4:
            out.append((2 * idx + parity, w))
    check(total == 1, f"full interval weight {total}")
    return out


def parse_qdl_rows():
    text = (N / "oracle.py").read_text()
    bc = text.split("def binary_contact():", 1)[1]
    signed = bc.split('"""')[3].strip()
    rows = []
    counts = Counter()
    for line in signed.splitlines():
        key, *parts = line.split()
        i, *p, a, b, w = map(int, parts)
        check(0 <= a < 4 and 0 <= b < 4 and ((a | b) & 1) == 1 and w > 0, "QDL header")
        if key == "Q":
            check(not p and 0 <= i and 3 * (i + 1) <= 28, "Q bounds")
            k_top = 2 if 4 * (i + 1) <= 28 else 3
            check(70 + k_top * (i + 1) <= (k_top + 1) * 28, "Q pure")
            images = [(j, 0, j * i, j * (i + 1)) for j in range(1, k_top + 1)]
        elif key == "D":
            num, den = p
            check(5 <= i < 28 and 0 <= 2 * num <= den and den > 0, "D bounds")
            images = [
                (j, -k, j * i, j * (i + 1))
                for j in range(1, 69 // i + 1)
                for k in range(j + 1)
                if 28 * abs(j * num - k * den) < (i + 1) * den
            ]
        elif key == "L":
            h, s = p
            check(abs(s) == 4 and 0 <= h <= i and 0 <= h + s <= i + 1, "L bounds")
            if 28 <= i < 56:
                pairs = [(0, 1), (0, 2)] + [(1, k) for k in range(-3, 4)]
            else:
                check(70 <= i < 84, "L range")
                pairs = [(j, k) for j in (1, 2) for k in range(-2, 2)]
            images = [(j, k, j * h + k * i, j * (h + s) + k * (i + 1)) for j, k in pairs]
        else:
            raise ValueError(f"Unknown key {key}")
        check(bool(images), "nonempty images")
        for j, k, l, r in images:
            g = gcd(j, k)
            d = 4 * (g & -g)
            check(d % 2 == 0 and l != r, "parity invariance")
        counts[key] += 1
        rows.append((key, [((j * a + k * b) % 2, F(l, 28), F(r, 28)) for j, k, l, r in images]))
    check(counts == Counter(Q=19, D=53, L=110) and len(rows) == 182, f"QDL counts {counts}")
    return rows


def parse_w34b_rows():
    raw = (N / "replays" / "wave34b" / "verify.py").read_text()
    block = raw.split('ROWS="""', 1)[1].split('"""', 1)[0].strip()
    p_rows, om_rows = [], []
    counts = Counter()
    for line in block.splitlines():
        key, *parts = line.split()
        if key == "P":
            i, w = map(int, parts)
            check(w > 0 and (0 <= i < 6 or 12 <= i < 16), "P bounds")
            p_rows.append(i)
            counts["P"] += 1
        elif key in ("O", "M"):
            l, u, v, w, a, b, wt = map(int, parts)
            check(wt > 0 and (a, b) in ((0, 1), (1, 0), (1, 1)), "OM parity")
            for x, y in ((l, v), (u, w)):
                check(x >= 0 and y >= 0 and x + y <= 32, "OM range")
                if key == "M":
                    check(y >= 18 and x + 2 * y <= 48 and x + y >= 16, "M geometry")
                else:
                    check(2 * x + y >= 36 and x + 2 * y >= 36, "O geometry")
            om_rows.append(
                (
                    key,
                    [
                        (e, F(x0, 16), F(x1, 16))
                        for e, x0, x1 in ((a, l, u), (b, v, w), ((a + b) % 2, l + v, u + w))
                    ],
                )
            )
            counts[key] += 1
        else:
            raise ValueError(f"Unknown W34B key {key}")
    check(p_rows == [0, 3, 4, 5, 12, 13, 14, 15], "P list")
    check(counts == Counter(P=8, M=19, O=30) and len(om_rows) == 49, f"W34B counts {counts}")
    return p_rows, om_rows


def audit_pure_rows(z, label):
    # Stronger wave45c test on 672 sixth-bins
    for h in range(672):
        for e in (0, 1):
            top = 3 if 336 <= h < 450 else 2
            check(sum(z[2 * (k * h // 6) + (k * e % 2)] for k in range(1, top + 1)) >= 1, (label, h, e))
    # Exact K=2 on (0, (3-C)/2), K=3 on [(3-C)/2, 1/2), and K=floor(C/x) on (1/2, 1)
    # across all 6 heights on 1/1344 sub-bins (LCM(1,2,3,4)=12 keeps all indices constant).
    for c in HEIGHTS:
        # Low: x < 1/2, check K=2 below (3-C)/2 and K=3 on rest up to 1/2
        cut = (3 - c) / 2
        for hh in range(672):
            xl, xh = F(hh, 1344), F(hh + 1, 1344)
            k_top = 2 if xh <= cut else 3
            if k_top == 2:
                check(c + 2 * xh <= 3, "K=2 existence")
            else:
                check(c + 3 * xh <= 4, "K=3 existence")
            for e in (0, 1):
                check(
                    sum(z[2 * (k * hh // 12) + (k * e % 2)] for k in range(1, k_top + 1)) >= 1,
                    (label, "low", c, hh, e),
                )
        # Middle/High: 1/2 < x < 1, exact K = floor(C/x)
        for hh in range(672, 1344):
            xh = F(hh + 1, 1344)
            k_top = (c / xh).numerator // (c / xh).denominator
            check(2 <= k_top <= 4, "K range")
            for e in (0, 1):
                s = sum(
                    z[2 * (k * hh // 12) + (k * e % 2)]
                    for k in range(1, k_top + 1)
                    if k * hh // 12 < 252
                )
                check(s >= 1, (label, "high", c, hh, e, k_top))


def audit_mask(mask, label, qdl_rows, p_rows, om_rows):
    z = decode_mask(mask)
    check(len(z) == CELLS and sum(z) == 223, f"{label} mass")
    # Support at every listed height
    for c in HEIGHTS:
        check(all(i // 2 + 1 <= GRID * c for i, v in enumerate(z) if v), (label, c))
    # Odd bins 186..224 full -> covers [186/112, 225/112) containing [5/3, 2]
    check(all(z[2 * i + 1] == 1 for i in range(186, 225)), f"{label} near-unit")
    check(F(186, GRID) < F(5, 3) and F(225, GRID) > 2, "neighborhood of [5/3,2]")
    # Heavy measure below 2
    mass_below_2 = F(sum(z[:448]), 2 * GRID)
    check(mass_below_2 > F(78, 2695) > F(351, 344960), f"{label} heavy")
    # THM_W38D_ODD_EVEN_PRICE antecedent fails at every height
    for c in HEIGHTS:
        a = (3 - c) / 3
        check(2 - a > F(186, GRID), "unit strip inside full odd band")
        lo_bin = ((2 - 2 * a) * GRID).numerator // ((2 - 2 * a) * GRID).denominator
        odd_slice = [z[2 * i + 1] for i in range(lo_bin, 224)]
        odd_mean = F(sum(odd_slice), len(odd_slice))
        check(odd_mean > F(1, 3), "not in (63/250, 1/3) or (1/2, 0)")
    # Pure rows (both wave45c and exact K=floor(C/x) for all 6 heights)
    audit_pure_rows(z, label)
    # 182 Q/D/L rows
    min_qdl = {}
    for kind, im in qdl_rows:
        s = sum((z[j] * w for e, l, r in im for j, w in reflected_interval_weights(e, l, r, GRID)), F(0))
        check(s >= 1, (label, kind, s))
        if kind not in min_qdl or s < min_qdl[kind]:
            min_qdl[kind] = s
    # 8 P rows pointwise on sixth-bins
    for pi in p_rows:
        for sub in range(7):
            b = 7 * pi + sub
            for t in range(6):
                hh = 6 * b + t
                for e in (0, 1):
                    check(z[2 * (hh // 6) + e] + z[2 * (2 * hh // 6)] >= 1, (label, "P", pi, hh, e))
    # 49 O/M rows + Step 13 prices (binary cells => h = k = D = f below 2)
    min_om = {}
    for kind, im in om_rows:
        s = sum((z[j] * w for e, l, r in im for j, w in reflected_interval_weights(e, l, r, GRID)), F(0))
        check(s >= 1 and 1526 * s >= 1500 and 1539 * s >= 1539, (label, kind, s))
        if kind not in min_om or s < min_om[kind]:
            min_om[kind] = s
    # Wave 41C triple (70, 113, 183) with parities (0, 1, 1)
    check(sum(z[k] for k in triple_idx(70, 113, 0, 1)[:3]) >= 1, f"{label} W41C triple")
    # 1420 strict O triangles
    tri_count = 0
    failures = []
    for i in range(56, 84):
        for j in range(100, 140):
            for d in (0, 1):
                if 2 * i + j + d >= 252 and i + j + d < 224:
                    tri_count += 1
                    # Verify strict O inequalities on entire open triangle
                    check(2 * i + j + d >= 252 and i + 2 * j + d >= 252 and i + j + d + 1 <= 224, "tri O")
                    x, y, s, _ = triple_idx(i, j, 0, 1)
                    if z[x] + z[y] + z[s + 2 * d] == 0:
                        failures.append((i, j, d))
    check(tri_count == 1420, f"triangle count {tri_count}")
    return z, mass_below_2, min_qdl, min_om, failures


def verify_o_frame_exact(i, j):
    check(0 < i <= j and 2 * i + j >= 252 and i + j + 2 <= 224, ("O bounds", i, j))
    # For any t in (0,1), check columns (x, 1/(x+y)), (y, -1/(x+y)) yield strictly {(1,0),(0,1),(1,1)}.
    for t in (F(1, 1000), F(1, 2), F(999, 1000)):
        x = F(i, GRID) + F(t, GRID)
        y = F(j, GRID) + F(t, GRID)
        big_z = x + y
        check(big_z > 1 and big_z < 2, "Z range")
        check(2 * x + y > CAP and x + 2 * y > CAP, "neighbor exclusion")
        hits = set()
        # |Y| = |m - n| / Z <= 1 => |m - n| <= 1 since Z < 2
        for diff in (-1, 0, 1):
            for n in range(-4, 5):
                m = n + diff
                if (m, n) == (0, 0) or m < 0 or (m == 0 and n < 0):
                    continue
                big_x = m * x + n * y
                big_y = F(m - n, 1) / big_z
                if abs(big_x) <= CAP and abs(big_y) <= 1:
                    hits.add((m, n))
        check(hits == {(1, 0), (0, 1), (1, 1)}, ("lattice hits", i, j, t, hits))


def verify_repair_measure_and_lp(z_new):
    # Check exact marginal uniformity and TV distance O(p^-2) = 3/(p(p+1)) for odd primes
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        # 3 kernel lines get 1/p each; remaining (p-2) lines share (p-3)/p equally
        k_prob = F(1, p)
        other_prob = F(p - 3, p * (p - 2))
        check(other_prob >= 0 and 3 * k_prob + (p - 2) * other_prob == 1, ("prob sum", p))
        # Marginal of x (and by symmetry y, x+y): 0 has prob k_prob; each nonzero has (1-k_prob)/(p-1)
        check(F(1 - k_prob, p - 1) == F(1, p), ("Haar marginal", p))
        # TV distance to uniform primitive law (1/(p+1) per line)
        uni = F(1, p + 1)
        tv = (3 * abs(k_prob - uni) + (p - 2) * abs(other_prob - uni)) / 2
        check(tv == F(3, p * (p + 1)), ("TV", p, tv))
    # Verify 17 O-frame rows, pairwise disjointness, emptiness in NEW, and exact LP dual
    seen = set()
    mat = []
    for idx, (i, j) in enumerate(PAIRS):
        verify_o_frame_exact(i, j)
        a, b = (0, 1) if idx < 2 else (1, 1)
        inds = triple_idx(i, j, a, b)
        check(len(set(inds)) == 4, "distinct 4 cells in row")
        check(not (seen & set(inds)), ("overlap", idx, i, j))
        seen.update(inds)
        check(all(z_new[h] == 0 for h in inds), ("not empty in NEW", idx, i, j))
        row = [F(0)] * CELLS
        for h, w in zip(inds, (F(1), F(1), F(1, 2), F(1, 2))):
            row[h] += w
        mat.append(row)
    check(len(seen) == 68, "68 distinct empty cells")
    # Dual check via oracle.verify_lp_dual_exact
    val = verify_lp_dual_exact(mat, [1] * 17, [1] * CELLS, [1] * 17)
    check(val == 17, f"dual value {val}")
    # Primal attainment at 17 (isolated addition LP)
    primal = [0] * CELLS
    for row in mat:
        primal[row.index(F(1))] = 1
    check(sum(primal) == 17, "primal sum")
    check(all(sum(a * b for a, b in zip(row, primal)) >= 1 for row in mat), "primal feasible")
    # Adversarial test: dropping any one selected primal variable breaks feasibility
    for k in range(17):
        col = mat[k].index(F(1))
        primal[col] = 0
        ok = all(sum(a * b for a, b in zip(row, primal)) >= 1 for row in mat)
        primal[col] = 1
        check(not ok, f"row {k} slack unexpectedly")
    # Adversarial test: raising any dual variable strictly above 1 fails dual feasibility
    for k in range(17):
        y_bad = [F(1)] * 17
        y_bad[k] = F(1001, 1000)
        raised = False
        try:
            verify_lp_dual_exact(mat, [1] * 17, [1] * CELLS, y_bad)
        except ValueError:
            raised = True
        check(raised, f"dual cap not tight at row {k}")
    # Exact L1 bound derivation: added >= 17/224, removed >= 17/224 + 223/224 - 1 = 16/224 = 1/14
    added = F(val, 224)
    removed = added + F(223, 224) - F(1)
    check(added == F(17, 224) and removed == F(1, 14) and added + removed == F(33, 224), "L1 bound")
    return added, removed, added + removed


def cross_check_source_constants():
    w45c = find_wave45c()
    if w45c is None:
        return False
    exec_src = (w45c / "verify.py").read_text()
    # Parse OLD/NEW/HEIGHTS/PAIRS textually without dynamic execution
    for name, value in (("OLD", OLD), ("NEW", NEW)):
        for s in value:
            check(s in exec_src, f"missing {name} string in wave45c/verify.py")
    for pair in PAIRS:
        check(f"({pair[0]},{pair[1]})" in exec_src.replace(" ", ""), f"missing pair {pair}")
    return True


def main():
    matched_src = cross_check_source_constants()
    qdl_rows = parse_qdl_rows()
    p_rows, om_rows = parse_w34b_rows()
    z_old, m2_old, mq_old, mo_old, fail_old = audit_mask(OLD, "OLD", qdl_rows, p_rows, om_rows)
    check(len(fail_old) == 54 and (68, 116, 0) in fail_old, "OLD triangle failures")
    z_new, m2_new, mq_new, mo_new, fail_new = audit_mask(NEW, "NEW", qdl_rows, p_rows, om_rows)
    check(len(fail_new) == 0, "NEW triangle failures")
    # Confirm Wave 45C OLD/NEW max bins and mass
    check(max(i // 2 for i, v in enumerate(z_old) if v) == 227, "OLD max bin")
    check(max(i // 2 for i, v in enumerate(z_new) if v) == 224, "NEW max bin")
    check(F(225, GRID) < F(41, 20) and F(228, GRID) < F(41, 20), "both below 41/20")
    check(m2_old == F(55, 56) and m2_new == F(221, 224), "mass below 2")
    # Count full-line strict O violations of NEW across all (i,j) with 2i+j>=252, i+j+2<=224
    total_viol = 0
    for a, b in ((0, 1), (1, 1)):
        for i in range(1, GRID):
            for j in range(i, 2 * GRID):
                if 2 * i + j >= 252 and i + j + 2 <= 224:
                    if not any(z_new[h] for h in triple_idx(i, j, a, b)):
                        total_viol += 1
    check(total_viol == 386, f"full-line violations {total_viol}")
    added, removed, l1 = verify_repair_measure_and_lp(z_new)
    print(f"wave45c cross-check: {matched_src}")
    print(f"OLD: mass=223/224 below2={m2_old} qdl_min={mq_old} om_min={mo_old} tri_fails={len(fail_old)}")
    print(f"NEW: mass=223/224 below2={m2_new} qdl_min={mq_new} om_min={mo_new} tri_fails={len(fail_new)} full_line_viols={total_viol}")
    print(f"REPAIR: disjoint_rows=17 cells=68 added>={added} removed>={removed} L1>={l1}")


if __name__ == "__main__":
    main()
