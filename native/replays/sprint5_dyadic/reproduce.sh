#!/bin/sh
set -eu
d=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$d" && sha256sum -c --quiet manifest.sha256)
python3 -OB "$d/../../check_verifier_ast.py" --strict "$d/ledger.py" "$d/verify.py"
out=$(python3 -OB "$d/verify.py")
printf '%s\n' "$out" | diff -u "$d/results.txt" -
printf '%s\n' "$out"
