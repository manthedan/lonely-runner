#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$here" && sha256sum -c --quiet manifest.sha256)
python3 -OB "$here/../../check_verifier_ast.py" --strict "$here/verify.py" "$here/model.py"
out=$(python3 -OB "$here/verify.py")
printf '%s\n' "$out" | diff -u "$here/results.txt" -
printf '%s\n' "$out"
