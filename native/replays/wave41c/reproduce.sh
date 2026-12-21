#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [ -f ../../oracle.py ]; then
  root=$(realpath ../../..)
else
  root=$(realpath ../repo_ref)
fi
python3 -OB "$root/native/check_verifier_ast.py" verify.py
python3 -OB "$root/scripts/lint_math.py" --check blueprint.md
python3 -OB verify.py
