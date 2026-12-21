#!/bin/bash
set -eu
cd "$(dirname "$0")"
if [ -f ../../oracle.py ]; then root=$(realpath ../../..); else root=$(realpath ../repo_ref); fi
export NATIVE="$root/native"
bash w36b_src/reproduce.sh
python3 -OB verify.py
python3 -OB "$NATIVE/check_verifier_ast.py" verify.py w36b_src/verify.py
python3 -OB "$root/scripts/lint_math.py" --check blueprint.md
