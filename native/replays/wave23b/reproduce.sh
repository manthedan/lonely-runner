#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

# 1. Replay Wave 22B-P1 and Wave 20A-P2 scripts under python3 -OB with temporary native/ symlink
ln -sfn base_native native
trap 'rm -f "$ROOT/native"' EXIT
python3 -OB w22b/verify.py
python3 -OB w20a_p2/verify_phase2.py
rm -f "$ROOT/native"

# 2. Exact Wave 23B verification (zero binary floats, zero assert statements, imports oracle.py)
python3 -OB - "$ROOT" <<'PY'
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction as Fr
from math import gcd, isqrt

import yaml

ROOT = pathlib.Path(sys.argv[1])
sys.path.insert(0, str(ROOT / "base_native"))
import oracle  # noqa: E402


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def rat_sqrt_ceil(q, denom=10**12):
    """Exact rational r >= 0 with r^2 >= q (pure integer isqrt ceiling)."""
    need(isinstance(q, Fr) and q >= 0, "rat_sqrt_ceil expects nonnegative Fraction")
    rhs = q.numerator * denom * denom
    m = isqrt((rhs + q.denominator - 1) // q.denominator)
    while m * m * q.denominator < rhs:
        m += 1
    r = Fr(m, denom)
    need(r * r >= q, "sqrt ceiling check failed")
    return r


# (A) Audit check 1: Wave 22B-P1 overtaking corner V={1,5} at d=1/4
#     U_V(d) = 2/5 + 6d/5 on (1/6, 1/4), U_V(d) = 14d/5 on (1/4, 1/3), continuous at 1/4,
#     U_V' jumps UP 6/5 -> 14/5, S_V drops 2/5 -> 0, U_V(d)/d remains nonincreasing.
need(1 - oracle.exact_p_N([1, 5], Fr(5)) == Fr(2, 5) + Fr(6, 5) * Fr(1, 5), "V={1,5} d=1/5")
need(1 - oracle.exact_p_N([1, 5], Fr(4)) == Fr(7, 10), "V={1,5} d=1/4")
need(1 - oracle.exact_p_N([1, 5], Fr(10, 3)) == Fr(14, 5) * Fr(3, 10), "V={1,5} d=3/10")
need(Fr(2, 5) + Fr(6, 5) * Fr(1, 4) == Fr(7, 10) == Fr(14, 5) * Fr(1, 4), "continuity at d=1/4")
need(oracle.exact_L([1, 5])[0] == Fr(1, 2), "L({1,5})=1/2")
need(1 - oracle.exact_p_N([1, 5], Fr(5, 2)) == Fr(4, 5) + Fr(2, 5) * Fr(2, 5), "V={1,5} d=2/5")
for (d1, d2) in ((Fr(1, 5), Fr(1, 4)), (Fr(1, 4), Fr(3, 10))):
    u1, u2 = 1 - oracle.exact_p_N([1, 5], 1 / d1), 1 - oracle.exact_p_N([1, 5], 1 / d2)
    need(u2 * d1 <= u1 * d2, "star-profile monotonicity across corner")

# (B) Audit check 2: 2*(k+1)*L_bar([k]) < 1 for all 3 <= k <= 50 (exact Farey sum)
for k in range(3, 51):
    s = Fr(0)
    for q in range(1, k + 1):
        for p in range(max(1, k + 1 - q), k + 1):
            if gcd(p, q) == 1:
                s += Fr(1, p * q * (p + q))
    lb = s / 2
    need(2 * (k + 1) * lb < 1, f"2(k+1)L_bar([{k}]) >= 1")

# (C) Audit check 3: Wave 20A-P2 Step 05 arithmetic & Step 09-10 constants
for t in range(10):
    k = 73 + 210 * t
    n = k + 1
    need((k - 1) % 6 == 0 and (k - 3) % 70 == 0 and gcd(k - 1, k - 3) == 2, "family div")
    need((2 * (k - 1)) % n != 0 and (2 * (k - 3)) % n != 0, "family non-div by n")
for r in range(1, 10):
    T = 4 if r == 1 else (10 if r == 2 else 3 * (r + 1) * (r + 2) // 2 - 5)
    need(T >= 2 * r + 2, f"T({r}) < 2r+2")
    n0 = max(9, 4 * r)
    need(Fr(4 * r * n0 * (n0 - 1), 2 * T - 1) + (n0 - 1) < n0 * n0, f"stage 1 r={r}")
fact = 1
for r in range(1, 7):
    if r > 1:
        fact *= r - 1
    n0 = max(9, 4 * r, (4 ** (r - 1)) * fact)
    T = 4 if r == 1 else (10 if r == 2 else 3 * (r + 1) * (r + 2) // 2 - 5)
    b_bound = Fr(4 * r * n0 * (n0 - 1), 2 * T - 1)
    need(b_bound + (n0 - 1) < n0 * n0, f"b1 r={r}")
    for i in range(2, r + 1):
        b_bound = b_bound * 4 * (r - i + 1) * n0
        need(b_bound + (n0 - 1) < n0 ** (i + 2), f"b_{i} r={r}")

# (D) Audit check 4: Phase 1 Step 03 measure lemma min(theta, 2d) - 2d*theta <= 2d(1-2d)
for d in (Fr(1, 10), Fr(1, 5), Fr(1, 3)):
    for th_num in range(0, 21):
        th = Fr(th_num, 20)
        need(min(th, 2 * d) - 2 * d * th <= 2 * d * (1 - 2 * d), "P1 Step 03 lemma")

# (E) THM_W23B_MU_STAR_GT_3Q: exact Fraction certificate mu_* >= 3/2 + 10^-8
#     Using t = 3*pi, pi < 22/7 => int_{-1/2}^{1/2} cos(3*pi*u) du = -2/(3*pi) < -7/33, K = 21.
eps = Fr(1, 10**8)
K = 21
v1_ub = rat_sqrt_ceil(eps + eps * eps / 2, 10**12)
a1_ub = rat_sqrt_ceil(2 * eps + eps * eps, 10**12)
L1_ub = eps + eps * eps / 2
need(v1_ub * v1_ub >= eps + eps * eps / 2, "v1_ub")
need(a1_ub * a1_ub >= 2 * eps + eps * eps, "a1_ub")

A_ub = [Fr(0)] * (K + 1)
A_ub[1] = a1_ub
for k in range(2, K + 1):
    Bk_ub = v1_ub + L1_ub * sum(Fr(2 * j * j, j - 1) for j in range(2, k + 1))
    Lk_ub = L1_ub + L1_ub * sum(Fr(j * j, j - 1) for j in range(2, k + 1))
    A_ub[k] = rat_sqrt_ceil(2 * (k * Bk_ub + Lk_ub), 10**12)
    need(A_ub[k] * A_ub[k] >= 2 * (k * Bk_ub + Lk_ub), f"A_ub[{k}]")

sinc_ub = Fr(-7, 33)
S_ub = Fr(1)
for k in range(1, K + 1):
    w = Fr(K + 1 - k, K + 1)
    err = 2 * A_ub[1] if k == 1 else 2 * (A_ub[k] + A_ub[k - 1])
    S_ub += 2 * w * (sinc_ub + err)
need(S_ub < 0 and S_ub < Fr(-3, 5), f"MU_STAR_GT_3Q failed: S_ub={S_ub}")

# Verify eps = 0 case at K = 5: 1 + 2*sum_{k=1}^5 ((6-k)/6)*(-7/33) = -2/33 < 0
S0 = Fr(1) + 2 * sum(Fr(6 - k, 6) * Fr(-7, 33) for k in range(1, 6))
need(S0 == Fr(-2, 33) < 0, "eps=0 contradiction at K=5")

# (F) BARRIER_W23B_G2_AMPLIFY: exact Fraction identities
for L in (Fr(1, 2), Fr(3, 4), Fr(1), Fr(5, 4), Fr(3, 2)):
    p = (Fr(3, 2) - L) ** 2 / 2
    lhs = Fr(3, 4) - L / (2 * (1 - p))
    rhs = (Fr(3, 2) - L) * (3 * L - Fr(1, 2)) / (8 * (1 - p))
    need(lhs == rhs and lhs >= 0, "1-gap barrier identity")
    need((lhs == 0) == (L == Fr(3, 2)), "1-gap equality iff L=3/2")

for mu in (Fr(1), Fr(5, 4), Fr(7, 5), Fr(3, 2)):
    p = (Fr(3, 2) - mu) / (1 + mu)
    lhs = Fr(3, 4) - mu / (2 * (1 - p))
    rhs = (3 - 2 * mu) * (2 * mu - 1) / (4 * (4 * mu - 1))
    need(lhs == rhs and lhs >= 0, "owner barrier identity")
    need((lhs == 0) == (mu == Fr(3, 2)), "owner equality iff mu=3/2")

for mu in (Fr(1, 4), Fr(1, 2), Fr(3, 4), Fr(1)):
    p = (1 - mu * mu / 2) / (1 + mu)
    need(mu / (2 * (1 - p)) == (1 + mu) / (2 + mu) <= Fr(2, 3), "owner mu<=1 identity")

# (G) BARRIER_W23B_ALLV_AMPLIFY: exact 2-moment witnesses + coprime overlap + gain thresholds
for mu in (Fr(1, 2), Fr(4, 5), Fr(1)):
    k = 10
    p0, p1, pk = 1 - mu + mu * mu / k, mu - mu * mu / (k - 1), mu * mu / (k * (k - 1))
    need(p0 >= 0 and p1 >= 0 and pk >= 0 and p0 + p1 + pk == 1, "2-mom mu<=1 probs")
    need(p1 + k * pk == mu and k * (k - 1) * pk == mu * mu, "2-mom mu<=1 moments")
for mu in (Fr(11, 10), Fr(5, 4), Fr(3, 2), Fr(2)):
    k = 50
    pk = (mu * mu - 2 * mu + 2) / ((k - 1) * (k - 2))
    p2 = mu - 1 - (k - 1) * pk
    p1 = 2 - mu + (k - 2) * pk
    need(p1 >= 0 and p2 >= 0 and pk >= 0 and p1 + p2 + pk == 1, "2-mom mu>1 probs")
    need(p1 + 2 * p2 + k * pk == mu and 2 * p2 + k * (k - 1) * pk == mu * mu, "2-mom mu>1 moments")

for u, v, d in (
    (101, 103, Fr(1, 20)),
    (101, 103, Fr(1, 200)),
    (101, 103, Fr(1, 500)),
    (101, 199, Fr(1, 200)),
    (1009, 1013, Fr(1, 2000)),
):
    ov = 4 * d - (1 - oracle.exact_p_N([u, v], 1 / d))
    need(ov <= 4 * d * d + 2 * d / v, f"coprime overlap bound ({u},{v},{d})")

need(1 - Fr(53565, 100000) / Fr(58, 100) == Fr(887, 11600), "0.58 req measure")
need(1 - Fr(53565, 100000) / Fr(60, 100) == Fr(429, 4000), "0.60 req measure")

# (H) Validate merged DAG (base_native @ 46bff82e + delta_claims.jsonl + delta_objects.yaml)
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    shutil.copy(ROOT / "base_native" / "query_graph.py", td / "query_graph.py")

    base_claims = []
    idx = {}
    with open(ROOT / "base_native" / "claims.jsonl", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                c = json.loads(line)
                idx[c["id"]] = len(base_claims)
                base_claims.append(c)
    added_c = updated_c = 0
    with open(ROOT / "delta_claims.jsonl", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                c = json.loads(line)
                if c["id"] in idx:
                    base_claims[idx[c["id"]]] = c
                    updated_c += 1
                else:
                    idx[c["id"]] = len(base_claims)
                    base_claims.append(c)
                    added_c += 1
    with open(td / "claims.jsonl", "w", encoding="utf-8") as f:
        for c in base_claims:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    with open(ROOT / "base_native" / "objects.yaml", encoding="utf-8") as f:
        base_obj = yaml.safe_load(f)
    with open(ROOT / "delta_objects.yaml", encoding="utf-8") as f:
        delta_obj = yaml.safe_load(f)
    need(set(delta_obj.keys()) == {"objects", "counterexamples"}, "delta_objects keys")
    added_o = updated_o = 0
    for sec in ("objects", "counterexamples"):
        omap = {item["id"]: i for i, item in enumerate(base_obj[sec])}
        for item in delta_obj[sec]:
            if item["id"] in omap:
                base_obj[sec][omap[item["id"]]] = item
                updated_o += 1
            else:
                omap[item["id"]] = len(base_obj[sec])
                base_obj[sec].append(item)
                added_o += 1
    with open(td / "objects.yaml", "w", encoding="utf-8") as f:
        yaml.safe_dump(base_obj, f, sort_keys=False, allow_unicode=True)

    res = subprocess.run(
        [sys.executable, "-OB", str(td / "query_graph.py"), "--validate"],
        capture_output=True,
        text=True,
        check=True,
    )
    print(f"MERGED_DAG: +{added_c} claims ({updated_c} upd), +{added_o} objects ({updated_o} upd)")
    print(res.stdout.strip())

# (I) Line-cap check on blueprint.md
bp_lines = len((ROOT / "blueprint.md").read_text(encoding="utf-8").splitlines())
need(bp_lines <= 150, f"blueprint.md exceeds 150 lines: {bp_lines}")

print(f"THM_W23B_MU_STAR_GT_3Q_OK: eps=1/10^8, K=21, S_ub={S_ub.numerator}/{S_ub.denominator} < -3/5")
print(f"WAVE23B_OK: blueprint={bp_lines} lines; 0 floats; 0 asserts; oracle & DAG checks PASSED")
PY
