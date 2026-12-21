#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export TMPDIR="$PWD"
merged=$(mktemp -d "$PWD/.merge.XXXXXX")
trap 'rm -rf -- "$merged"' EXIT
cmp base_native/oracle.py native/oracle.py
cmp base_native/oracle.py w29b_audit/base_native/oracle.py
python3 -OB w27a_audit/verify.py
python3 -OB w27a_audit/verify_phase2.py
python3 -OB w29b_audit/verify.py
python3 -OB verify.py
cp base_native/query_graph.py "$merged/"
cat base_native/claims.jsonl delta_claims.jsonl > "$merged/claims.jsonl"
python3 -OB - "$merged" <<'PY'
import sys,yaml
from pathlib import Path
from base_native.query_graph import CardLoader
base,delta=[yaml.load(Path(p).read_text(),Loader=CardLoader) for p in ('base_native/objects.yaml','delta_objects.yaml')]
if set(base)!=set(delta):
    raise ValueError('object sections')
merged={k:base[k]+delta[k] for k in base}
(Path(sys.argv[1])/'objects.yaml').write_text(yaml.safe_dump(merged,sort_keys=False,allow_unicode=True))
PY
python3 -OB "$merged/query_graph.py" --validate
