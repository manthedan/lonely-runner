#!/bin/sh
set -eu
p=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
test -f "$(dirname "$0")/../../oracle.py" || { echo "Missing native oracle." >&2; exit 1; }
(cd "$p" && sha256sum --quiet -c manifest.sha256)
python3 -OB "$(dirname "$0")/../../check_verifier_ast.py" --strict "$p/verify.py"
out=$(python3 -OB "$p/verify.py")
printf '%s\n' "$out" | diff -u "$p/results.txt" -
printf '%s\n' "$out"
