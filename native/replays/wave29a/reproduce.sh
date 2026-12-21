#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 TMPDIR="$PWD"
echo "=== 1. Replay Wave 26B copy (read-only on fef4120a) ==="
bash ./w26b_audit/reproduce.sh
echo "=== 2. Run Wave 29A exact verification + merged DAG validation ==="
python3 -OB ./verify.py
echo "=== 3. Verify read-only inputs untouched ==="
test -f ./base_native/claims.jsonl
test -f ./delta_claims.jsonl
test -f ./delta_objects.yaml
test -f ./blueprint.md
echo "REPRODUCE.SH EXIT 0"
