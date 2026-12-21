#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export TMPDIR="$PWD"
merged=$(mktemp -d "$PWD/.merge.XXXXXX")
trap 'rm -rf -- "$merged"' EXIT

echo "=== 1. Wave 31A replay (default, python3 -OB) ==="
ln -sfn "$PWD/base_native/native" "$PWD/w31a_audit/native"
python3 -OB w31a_audit/wave31a_fable/verify.py
python3 -OB w31a_audit/wave31a_fable/verify_phase2.py

echo "=== 2. Wave 31B replay (python3 -OB) ==="
(cd w31b_audit && python3 -OB verify.py)

echo "=== 3. Wave 33B Phase 1 exact math checks (verify.py untouched, python3 -OB) ==="
python3 -OB - <<'PY'
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, ".")
import verify
from fractions import Fraction as F
lines = verify.verify_ast_and_protocol()
verify.verify_outward_shift_margins()
c_quad, v1, v2 = verify.verify_quadratic_theta_floor()
verify.verify_exact_algebra_and_lp_duals()
g3511, g357, r12, r13 = verify.verify_prime_sets()
g_lr_3511 = verify.exact_binary_LR_survivor([3, 5, 11], 2, 164)
g_lr_357 = verify.exact_binary_LR_survivor([3, 5, 7], 1, 59)
verify.check(g_lr_3511 < F(-1, 20) and g_lr_357 < F(-1, 20), "LR survivors")
print(f"P1 S1-S5b OK: blueprint {lines} lines, theta>={c_quad}r^2, v1={v1}, v2={v2}, R*={g3511},{g357}, LR<={g_lr_3511},{g_lr_357}")
PY

echo "=== 4. Wave 33B Phase 2 exact verifier (python3 -OB) ==="
python3 -OB verify_phase2.py

echo "=== 5. Merged DAG validation (649 base + Wave 33B P1+P2 delta) ==="
cp base_native/native/query_graph.py "$merged/"
cat base_native/native/claims.jsonl delta_claims.jsonl > "$merged/claims.jsonl"
python3 -OB - "$merged" <<'PY'
import sys, yaml
from pathlib import Path
sys.path.insert(0, str(Path("base_native/native").resolve()))
from query_graph import CardLoader
base = yaml.load(Path("base_native/native/objects.yaml").read_text(encoding="utf-8"), Loader=CardLoader)
delta = yaml.load(Path("delta_objects.yaml").read_text(encoding="utf-8"), Loader=CardLoader)
if set(base) != set(delta):
    raise ValueError("object section mismatch")
merged = {k: base[k] + delta[k] for k in base}
(Path(sys.argv[1]) / "objects.yaml").write_text(yaml.safe_dump(merged, sort_keys=False, allow_unicode=True), encoding="utf-8")
PY
python3 -OB "$merged/query_graph.py" --validate
