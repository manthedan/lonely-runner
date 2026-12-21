#!/bin/sh
set -eu
cd "$(dirname "$0")"
export TMPDIR="$PWD" PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0

# Replay Wave 21B (copied read-only snapshot in w21b_audit/) under python3 -OB
if [ -x w21b_audit/reproduce.sh ]; then
  (cd w21b_audit && ./reproduce.sh)
fi

python3 -OB - <<'PY'
import ast, base64, hashlib, json, shutil, subprocess, sys, tempfile, zlib
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import yaml

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

# 1. Verify pinned base_native (25e8ee98) and w21b_audit/base_native (46bff82e) digests, import oracle / query_graph
base = Path("base_native")
digests = {
    "PROTOCOL.md": "c2660eb798bf953f81685fb9437c3398aefa82cc64a4b7dd3a6bc274f86b3f24",
    "claims.jsonl": "ec2d52ff3fc7f2bf38b60cd15eb3bb460f3ac3ddca9db7c769108c437a0d5758",
    "objects.yaml": "39891c9a6186e6c6eec64731ab937dbcdd33cb38085ee55f56763547f194641a",
    "oracle.py": "f9a57b501ef01ae4e61ced9506ba216ed04276958bc92da35727e4eb57c3a083",
    "query_graph.py": "b5a69ec48f83376f5d728e4839771509b31db0a29d68448ee3126da62dd88c69",
}
for name, d in digests.items():
    check(hashlib.sha256((base / name).read_bytes()).hexdigest() == d, f"base 25e8ee98 digest {name}")
digests_46 = {
    "claims.jsonl": "e0d17fa117fe14baf1c6dcdf033c9699572cba2a418254cdaae1ccc26f7bdb29",
    "objects.yaml": "b5ab3477a0ecbf1b078ef2900854a943fda2141a7f3b1753b9c03f978d953c44",
}
for name, d in digests_46.items():
    check(hashlib.sha256((Path("w21b_audit/base_native") / name).read_bytes()).hexdigest() == d, f"w21b 46bff82e digest {name}")

sys.path.insert(0, str(base.resolve()))
import oracle, query_graph
check(oracle.run_all_checks(verbose=False) is True, "oracle checks")
check(hashlib.sha256(Path("blueprint.md").read_bytes()).hexdigest() == "47ff4d08f17cd5130f37e69ba76fc4574ca3e0cce12bf9408c74a33eae75e4f6", "Phase 1 blueprint untouched")
check(len(Path("blueprint.md").read_text().splitlines()) <= 150, "blueprint line cap")
check(len(Path("blueprint_phase2.md").read_text().splitlines()) <= 100, "blueprint_phase2 line cap")

# 2. AST audit: confirm zero float literals / float() calls in Wave 21B & Wave 25B replay code
for path in (Path("reproduce.sh"), Path("verify_phase2.py")):
    txt = path.read_text()
    code = txt.split("<<'PY'\n", 1)[1].split("\nPY\n", 1)[0] if path.suffix == ".sh" else txt
    tree = ast.parse(code)
    check(not [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)], f"float literal in {path.name}")
    check(not [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"], f"float call in {path.name}")
if Path("w21b_audit/reproduce.sh").exists():
    for name, expected in [
        ("blueprint.md", "cfd423b4e4ca87c0b1cf27db3fb20aeeb1fd1cf7bf7204f164841387c0bd69da"),
        ("blueprint_phase2.md", "a6bc9a2dc49c3f9386d65399a84e41f890874e5e409f8cdd84b7bec7371675c4"),
        ("blueprint_phase3.md", "2ec16d0fc8f34ad737df3b92c4f7cb7ef72e235adc9e7093423b31aaf844ca53"),
    ]:
        check(hashlib.sha256((Path("w21b_audit") / name).read_bytes()).hexdigest() == expected, f"w21b sha {name}")
    for name in ("reproduce.sh", "verify_phase2.py", "verify_phase3.py"):
        txt = (Path("w21b_audit") / name).read_text()
        code = txt.split("<<'PY'\n", 1)[1].split("\nPY\n", 1)[0] if name == "reproduce.sh" else txt
        tree = ast.parse(code)
        check(not [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)], f"float literal in {name}")
        check(not [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"], f"float call in {name}")
    l_h, r_h = F(1, 10), F(1, 9)
    check(0 < l_h < r_h < 2 * l_h < 2 * r_h < F(1, 4) < 4 * l_h < 4 * r_h < 1, "parity half loss intervals")
    sys.path.insert(0, str(Path("w21b_audit").resolve()))
    import verify_phase2 as p2
    for n in (24, 36):
        for e in (8, 9, 10, 11, -12):
            t = (2 * n - e - 1, 2 * n - e - 1) if e > 0 else None
            for v, terms, ab in p2.allrows(n, (0, 6), (0, 6), t, n // 12, 1):
                for r, x, y, u in terms:
                    check((u * 4) % len(p2.classes(r, 1)) == 0 and 0 <= x <= y, "large2 divisibility")
    for n, e in [(24, -12), (24, 8), (36, 9)]:
        t = 2 * n - e - 1 if e > 0 else 0
        for v, terms in p2.macro3(n, 9 * n // 4, [(0, 6)] * 3, t, 2):
            if len(terms) > 2 and terms[1][3] == 6 and terms[2][3] == 4:
                check(terms[0][3] == 12 and terms[2][0] == 0 and terms[2][2] == terms[2][1] + 3 and terms[1][2] == terms[1][1] + 2, "zrows k=3 tag")
            elif len(terms) >= 3 and terms[2][0] == 0 and terms[2][3] == 4:
                raise ValueError("unexpected zrows k=3 row")
    print("Wave 21B cross-audit checks OK (12/12 AUDITED)")

# 3. THM_W25B_SCALAR_DENSITY_BELOW_13_18 & BARRIER_W25B_SCALAR_1D_CEILING (exact Fraction)
def scalar_lb(r):
    c1 = F(11, 6) + F(5, 3) * r
    c2 = F(41, 18) + r + (3 * r - 2) / (18 * r)
    c3 = F(41, 18) + r + (3 * r - 2) / (9 * (6 * r - 1))
    check(r > F(7, 10) and c1 > 3 and c2 >= c3, "scalar case ordering")
    check(c3 - 3 == (12 * r * r - 10 * r + 1) / (2 * (6 * r - 1)), "scalar quadratic identity")
    return min(c1, c2, c3)

check(9 * 13 < 11 * 11, "r_* < 13/18")
check(scalar_lb(F(717, 1000)) == F(4952767, 1651000) < 3, "scalar ceiling at 717/1000")
check(scalar_lb(F(359, 500)) == F(1240893, 413500) > 3, "scalar break at 359/500")
check(scalar_lb(F(18, 25)) == F(12463, 4150) > 3 and F(18, 25) < F(13, 18), "scalar break at 18/25")
r_5_11_101 = F(4, 5) * F(10, 11) * F(100, 101)
check(r_5_11_101 == F(800, 1111) < F(13, 18) and scalar_lb(r_5_11_101) > 3, "S={5,11,101} break")
for C_val, e_val in [(F(9, 4), F(1, 4)), (F(5, 2), F(1, 6)), (F(7, 3), F(2, 9))]:
    check(4 - 5 * e_val >= C_val and 4 - 7 * e_val >= C_val and 3 - 3 * e_val >= C_val, "local support")
    check(2 - F(3, 2) * e_val > 1 >= 4 * e_val, "y > 2d")
print("THM_W25B_SCALAR_DENSITY_BELOW_13_18 OK: r=18/25 ->", scalar_lb(F(18, 25)), "r=800/1111 ->", scalar_lb(r_5_11_101))

# 4. Exact Q=6 LP builders (zero floats)
SCALE = 1000000

def build_q6_local(n, s_vec, keep_s=(0, 1, 2, 3, 4, 5), keep_a=(0, 1, 2, 3, 4, 5)):
    q = 6
    off_L = [i * (2 * n) for i in range(q)]
    off_H = [q * 2 * n + i * (4 * n) for i in range(q)]
    off_M = [q * 6 * n + i * n for i in range(q)]
    nx = q * 7 * n
    A, b = [], []
    def add(terms, rhs):
        row = {}
        for idx, coeff in terms:
            row[idx] = row.get(idx, 0) + coeff
        A.append(row); b.append(rhs)
    for i in range(q):
        for k in range(n):
            add([(off_L[i] + k, 2), (off_L[(2 * i) % q] + 2 * k, 1), (off_L[(2 * i) % q] + 2 * k + 1, 1)], 2)
            add([(off_M[i] + k, 2), (off_H[(2 * i) % q] + n + 2 * k, 1), (off_H[(2 * i) % q] + n + 2 * k + 1, 1)], 2)
            add([(off_M[i] + k, 1), (off_M[(1 - i) % q] + n - 1 - k, 1)], 1)
        for k in range(2 * n):
            add([(off_L[i] + k, 1), (off_H[(1 - i) % q] + 2 * n + k, 1), (off_H[(1 + i) % q] + 2 * n - 1 - k, 1)], 1)
        add([(off_M[i] + k, 2) for k in range(n)] + [(off_H[(2 * i) % q] + z, 1) for z in range(n, 3 * n)], n)
    for i in (1, 5):
        for z in range(n, 2 * n):
            add([(off_H[i] + z, 1)], 1)
    for i in range(q):
        si = s_vec[i]
        for k in range(n - si, n):
            add([(off_L[i] + k, 1)], 1)
        for j in range(q):
            if gcd(i, j, q) > 1:
                continue
            if i in keep_a:
                for z in range(n, 4 * n):
                    add([(off_H[j] + z, 1), (off_H[(j + i) % q] + z, 1), (off_H[(j - i) % q] + z, 1)], 1)
            di = n - si
            if i in keep_s and si < n:
                for z in range(max(n, di), 4 * n - di):
                    add([(off_H[j] + z, 1), (off_H[(j + i) % q] + z - di, 1), (off_H[(j - i) % q] + z + di, 1)], 1)
    return nx, A, b

def verify_local_oracle(nx, A, b, w):
    wt = dict(w)
    check(len(wt) == len(w) and all(type(i) is int and type(v) is int and i >= 0 and v > 0 for i, v in w), "local weights")
    loads = [0] * nx
    mat, rhs, y = [], [], []
    for i, v in wt.items():
        check(i < len(A), "local row idx")
        r_vec = [0] * nx
        for c, u in A[i].items():
            r_vec[c] = u
            loads[c] += u * v
        mat.append(r_vec); rhs.append(b[i]); y.append(F(v, SCALE))
    for c in range(nx):
        if loads[c] > SCALE:
            r_vec = [0] * nx; r_vec[c] = -1
            mat.append(r_vec); rhs.append(-1); y.append(F(loads[c] - SCALE, SCALE))
    return oracle.verify_lp_dual_exact(mat, rhs, [1] * nx, y) / 12

def verify_local_fast(nx, A, b, w):
    wt = dict(w)
    check(len(wt) == len(w) and all(type(i) is int and type(v) is int and i >= 0 and v > 0 for i, v in w), "local weights")
    loads = [0] * nx; rhs = 0
    for i, v in wt.items():
        check(i < len(A), "local row idx")
        rhs += v * b[i]
        for c, u in A[i].items():
            loads[c] += v * u
    return F(rhs + sum(min(0, SCALE - ld) for ld in loads), SCALE * 12)

def build_q6_macro(n, e, enl_list, full_list):
    q, m = 6, (9 * n) // 4
    t = 2 * n - e if e > 0 else 0
    nx = q * m
    A, b = [], []
    def add(terms, rhs):
        row = {}
        for idx, coeff in terms:
            row[idx] = row.get(idx, 0) + coeff
        A.append(row); b.append(rhs)
    for i in range(q):
        for x in range(n // 2, n):
            terms = []
            for k in range(1, (m - 1) // x + 1):
                for u in range(k * x, min(m, k * (x + 1))):
                    terms.append(((k * i % q) * m + u, 12 // k))
            add(terms, 12)
    for z in range(m, 3 * n + 1):
        for i in range(q):
            for j in range(q):
                if gcd(i, j, q) > 1: continue
                for x in range(z // 2):
                    terms = [(i * m + x, 12)]
                    for u in range(2 * x, min(m, 2 * x + 2)):
                        terms.append(((2 * i % q) * m + u, 6))
                    if z - x - 1 < m:
                        terms.append((((j - i) % q) * m + z - x - 1, 12))
                    for u in range(z - 2 * x - 2, min(m, z - 2 * x)):
                        if u >= 0: terms.append((((j - 2 * i) % q) * m + u, 6))
                    add(terms, 12)
    if t and 2 * t >= 3 * n:
        for i in range(q):
            for x in range(t):
                terms = [(i * m + x, 12)]
                for idx, pos in [((1 - i) % q, t - x - 1), ((1 + i) % q, t + x), ((2 - i) % q, 2 * t - x - 1)]:
                    if 0 <= pos < m: terms.append((idx * m + pos, 12))
                add(terms, 12)
    lo = t if t else 3 * n // 2
    for i in (1, 5):
        for x in range(lo, 2 * n): add([(i * m + x, 12)], 12)
    for i in range(q):
        for j in range(q):
            if gcd(i, j, q) > 1: continue
            for u in range(n, 3 * n // 2):
                terms = [(j * m + u, 12), (((j + i) % q) * m + u, 12)]
                for v in range(2 * u, min(m, 2 * u + 2)):
                    terms.append(((2 * j % q) * m + v, 6))
                    terms.append((((2 * j + 2 * i) % q) * m + v, 6))
                    terms.append((((2 * j + i) % q) * m + v, 6))
                add(terms, 12)
            for y in range((m + 1) // 2, 2 * n):
                add([(j * m + y, 12), (((j + i) % q) * m + y, 12), (((j - i) % q) * m + y, 12)], 12)
    for i, dl, dh in enl_list:
        for w_len in (1, 2, 3, 4):
            for j in range(q):
                if gcd(i, j, q) > 1: continue
                for y in range(max((m + dh + 1) // 2, n + dh), 2 * n - w_len + 1):
                    check(y >= 13 and 2 * y - dh > m and y - dh >= 0, "enlarged d domain")
                    terms = [(j * m + y + k, 12) for k in range(w_len)]
                    for u in range(y - dh, y + w_len - dl):
                        if 0 <= u < m: terms.append((((j - i) % q) * m + u, 12))
                    for u in range(y + dl, y + w_len + dh):
                        if 0 <= u < m: terms.append((((j + i) % q) * m + u, 12))
                    add(terms, 12 * w_len)
    for i, l, h in full_list:
        for x in range(l, h): add([(i * m + x, 12)], 12)
    return nx, A, b

def verify_macro_dual(nx, A, b, w, n):
    wt = dict(w)
    check(len(wt) == len(w) and all(type(i) is int and type(v) is int and i >= 0 and v > 0 for i, v in w), "macro weights")
    loads = [0] * nx; rhs = 0
    for i, v in wt.items():
        check(i < len(A), "macro row idx")
        rhs += v * b[i]
        for c, u in A[i].items():
            loads[c] += v * u
    return F(rhs + sum(min(0, 12 * SCALE - ld) for ld in loads), 12 * SCALE * 6 * n)

# 5. Replay compressed Wave 25B exact integer dual payload (parse_float rejected!)
payload = """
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
l2ZNMuSzGubT07//+3+UhQ4r
"""
def nofloat(x): raise ValueError(x)
data = json.loads(zlib.decompress(base64.b64decode(payload)), parse_float=nofloat, parse_constant=nofloat)

lb_s0 = verify_local_oracle(*build_q6_local(2, (0,) * 6), data["s0"])
check(lb_s0 == F(6074073, 2000000) > 3, "Q6 local s=0")
lb_k24 = verify_local_oracle(*build_q6_local(2, (0,) * 6, keep_s=(2, 4), keep_a=(2, 4)), data["k24"])
check(lb_k24 == F(1211111, 400000) > 3, "Q6 local keep=(2,4)")
check(len(data["all64"]) == 64 and len({tuple(sv) for sv, _ in data["all64"]}) == 64, "all64 cover")
vals64 = [verify_local_fast(*build_q6_local(2, sv), w) for sv, w in data["all64"]]
check(min(vals64) == F(36111107, 12000000) > 3, "Q6 local all64")
worst_idx = vals64.index(min(vals64))
check(verify_local_oracle(*build_q6_local(2, data["all64"][worst_idx][0]), data["all64"][worst_idx][1]) == min(vals64), "worst64 oracle")
print("THM_W25B_Q6_EXTENDED_LOCAL_KILL OK: s=0", lb_s0, "keep(2,4)", lb_k24, "min64", min(vals64))

expected_macro = [
    F(144424361, 144000000), F(146355301, 144000000), F(194396317, 192000000),
    F(293437319, 288000000), F(290727617, 288000000), F(292744567, 288000000), F(32483629, 32000000),
]
check(len(data["macro"]) == len(expected_macro), "macro count")
mvals = [verify_macro_dual(*build_q6_macro(n, e, el, fl), w, n) for (n, e, el, fl, w) in data["macro"]]
for got, exp in zip(mvals, expected_macro):
    check(got == exp and got > 1, ("macro mismatch", got, exp))
print("THM_W25B_Q6_E14_MACRO_KILL OK: e=1/4 min4", min(mvals[:4]), "e=3/8,1/2,>=1/2", mvals[4:])

# 6. Verify exact primal witnesses: EX_W25B_Q6_NONUNIT_OMISSION and EX_W25B_Q6_HALF_E14
prims = [
    (dict(keep_s=(1, 5), keep_a=(1, 5)), 6, F(53, 18),
     [4,0,6,6,0,0,0,0,6,6,6,6,4,0,0,0,0,0,0,0,6,6,0,0,0,0,0,0,0,0,6,6,0,0,6,6,0,0,0,0,0,0,6,6,6,6,6,6,0,0,0,0,0,0,0,0,0,0,0,0,6,6,6,6,6,6,6,6,6,6,0,0,6,6,0,0,6,0,6,6,0,0,6,0]),
    (dict(keep_s=(0, 1, 3, 5), keep_a=(0, 1, 2, 3, 4, 5)), 12, F(215, 72),
     [7,4,8,8,8,8,4,4,4,4,4,4,7,4,0,4,8,8,8,8,4,4,4,4,0,0,4,4,0,0,0,0,0,0,12,12,4,4,4,4,8,8,12,12,8,8,8,8,0,0,0,0,0,0,0,0,4,8,8,8,4,4,4,4,4,4,12,12,8,8,8,8,8,12,0,4,4,8,8,12,0,4,4,8]),
    (dict(keep_s=(0, 1, 2, 3, 4, 5), keep_a=()), 6, F(17, 6),
     [4,0,6,6,4,0,6,6,4,0,6,6,4,0,6,6,4,0,6,6,4,0,6,6,0,0,6,6,0,0,0,0,0,0,6,6,0,0,0,0,0,0,6,6,0,0,0,0,0,0,6,6,0,0,0,0,0,0,6,6,0,0,0,0,0,0,6,6,0,0,0,0,0,6,0,6,0,6,0,6,0,6,0,6]),
]
for kw, den, exp, vec in prims:
    nx, A, b = build_q6_local(2, (0,) * 6, **kw)
    check(len(vec) == nx and all(0 <= v <= den for v in vec), "primal bounds")
    check(all(sum(vec[c] * u for c, u in row.items()) >= rhs * den for row, rhs in zip(A, b)), "primal feasibility")
    check(F(sum(vec), 12 * den) == exp < 3, "primal value")
print("BARRIER_W25B_Q6_NONUNIT_D_STAR OK: 53/18, 215/72, 17/6 < 3")

rows6 = [
    [3,3,3,3,3,3,3,3,3,3,3,3, 1,5, 0,6, 0,0],
    [3,3,3,3,3,3,3,3,3,3,3,3, 2,2, 6,6, 0,0],
    [3,3,3,3,3,3,4,3,3,3,3,3, 3,3, 4,2, 0,0],
    [3,3,3,3,3,3,3,3,3,3,3,3, 1,1, 0,0, 0,0],
    [3,3,3,3,3,3,3,3,3,3,3,3, 2,2, 2,4, 0,0],
    [3,3,3,3,3,3,4,3,3,3,3,3, 3,3, 6,6, 0,0],
]
vec6 = [F(v, 6) for r in rows6 for v in r]
nx6, A6, b6 = build_q6_macro(8, 2, [], [])
check(sum(vec6) == 48 and all(0 <= v <= 1 for v in vec6), "EX_W25B_Q6_HALF_E14 mass=1")
check(all(sum(vec6[c] * u for c, u in row.items()) >= rhs for row, rhs in zip(A6, b6)), "EX_W25B_Q6_HALF_E14 macro rows")
check(F(rows6[1][4], 6) == F(1, 2) < 1, "EX_W25B_Q6_HALF_E14 d nonsat")
check(F(rows6[5][7], 6) == F(1, 2) and F(rows6[5][8], 6) == F(1, 2) and rows6[1][16] == 0 and rows6[1][17] == 0, "open rect flat")
check(F(rows6[0][12], 6) + F(rows6[5][8], 6) + F(rows6[1][16], 6) == F(2, 3) < 1, "EX_W25B_Q6_HALF_E14 Band 1 kill")
check(2 * F(3, 2) - F(5, 8) == F(19, 8) > F(9, 4), "open rect 2y-d > C")
print("EX_W25B_Q6_HALF_E14 OK: M=1, killed 2/3<1 on (1/2,5/8)x(3/2,13/8)")

# 7. Replay Phase 2 exact verifier (0 floats, 40 oracle.verify_lp_dual_exact duals, Z_2 x Z_3 lift barrier)
subprocess.run([sys.executable, "-OB", "verify_phase2.py"], check=True)

# 8. Merge delta_claims.jsonl + delta_objects.yaml into base_native/ (25e8ee98) by ID and validate DAG
with tempfile.TemporaryDirectory(dir=Path.cwd()) as tmp:
    out = Path(tmp)
    shutil.copyfile(base / "query_graph.py", out / "query_graph.py")
    base_claims = {}
    for line in (base / "claims.jsonl").read_text().splitlines():
        if line.strip():
            c = json.loads(line)
            base_claims[c["id"]] = c
    expected_w21b_claims = {
        "THM_W21B_Q2_ALL_5_2", "THM_W21B_TOWER_FULL_LEFT_5_2", "BARRIER_W21B_TOWER_STRICT_DEFICIT",
        "BARRIER_W21B_PARITY_HALF_LOSS", "THM_W21B_Z2_ALL_9_4", "THM_W21B_Q3_ALL_7_3",
        "THM_W21B_Z3_LOCAL", "BARRIER_W21B_PRIME_UNIT_TRANSLATION", "THM_W21B_ALL_PRIME_POWERS_9_4",
        "THM_W21B_SPARSE_PRODUCTS_9_4", "BARRIER_W21B_SCALAR_UNIT_DENSITY", "BARRIER_W21B_SIX_WINDOW_319_108",
    }
    upgraded_c = set()
    for line in Path("delta_claims.jsonl").read_text().splitlines():
        if not line.strip():
            continue
        c = json.loads(line)
        cid = c["id"]
        if cid in base_claims:
            check(cid in expected_w21b_claims and base_claims[cid]["status"] == "PROVED_UNAUDITED" and c["status"] == "AUDITED", f"unexpected claim collision {cid}")
            upgraded_c.add(cid)
        base_claims[cid] = c
    check(upgraded_c == expected_w21b_claims, "expected all 12 W21B claim upgrades")
    (out / "claims.jsonl").write_text("\n".join(json.dumps(c, ensure_ascii=False) for c in base_claims.values()) + "\n")

    groups, extra = [yaml.load(p.read_text(), Loader=query_graph.CardLoader) for p in (base / "objects.yaml", Path("delta_objects.yaml"))]
    check(groups.keys() == extra.keys(), "delta sections")
    expected_w21b_objs = {
        "objects": {"OBJ_W21B_MOVING_INTERVAL_DUAL", "OBJ_W21B_TWO_SCALE_WINDOW", "OBJ_W21B_PHASE2_RESIDUE_ROWS", "OBJ_W21B_UNIT_CENTER_AVERAGE", "OBJ_W21B_SIX_WINDOW"},
        "counterexamples": {"EX_W21B_SIX_WINDOW", "EX_W21B_PARITY_HALF_LOSS"},
    }
    for key in groups:
        idx_map = {item["id"]: i for i, item in enumerate(groups[key])}
        upgraded_o = set()
        for item in extra[key]:
            oid = item["id"]
            if oid in idx_map:
                check(oid in expected_w21b_objs[key], f"unexpected {key} collision {oid}")
                groups[key][idx_map[oid]] = item
                upgraded_o.add(oid)
            else:
                groups[key].append(item)
        check(upgraded_o == expected_w21b_objs[key], f"expected W21B {key} upgrades")
    (out / "objects.yaml").write_text(yaml.safe_dump(groups, sort_keys=False, allow_unicode=True))
    subprocess.run([sys.executable, "-OB", str(out / "query_graph.py"), "--validate"], check=True)
    print(f"Merged DAG against 25e8ee98 OK: {len(base_claims)} claims, {len(groups['objects'])} objects, {len(groups['counterexamples'])} counterexamples")
PY

