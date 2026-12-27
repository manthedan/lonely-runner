#!/bin/sh
set -eu
p=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$p" && sha256sum -c --quiet manifest.sha256)
python3 -OB "$(dirname "$0")/../../check_verifier_ast.py" --strict "$p/packing.py" "$p/system.py" "$p/verify.py"
out=$(python3 -OB "$p/verify.py")
printf '%s\n' "$out" | diff -u "$p/results.txt" -
printf '%s\n' "$out"
