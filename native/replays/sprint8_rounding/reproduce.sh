#!/usr/bin/env bash
set -euo pipefail
d=$(cd "$(dirname "$0")" && pwd)
python3 -OB - "$d" <<'PY'
import hashlib
import json
import sys
from pathlib import Path
root = Path(sys.argv[1])
manifest = json.loads((root / 'manifest.json').read_text())
for name, digest in manifest['files'].items():
    if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
        raise ValueError(name)
PY
python3 -OB "$(dirname "$0")/../../check_verifier_ast.py" --strict "$d/verify.py"
python3 -OB "$d/verify.py" | diff -u "$d/results.txt" -
echo 'Rounding replay passed'
