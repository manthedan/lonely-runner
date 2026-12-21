#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
python3 -OB - <<'PY'
from pathlib import Path
import ast
for path in list(Path('.').glob('*.py'))+list(Path('w28b_audit').glob('verify*.py')):
    if path.name in {'discover.py','inspect_rows.py'}:
        continue
    for n in ast.walk(ast.parse(path.read_text())):
        if isinstance(n,ast.Assert) or (isinstance(n,ast.Constant) and isinstance(n.value,float)) or (isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='float'):
            raise ValueError((path,n.lineno))
print('No asserts, float literals or float calls in proof scripts')
PY
python3 -OB crosscheck.py
python3 -OB verify_repair.py
cmp expected.json results.json
