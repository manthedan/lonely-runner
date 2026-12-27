#!/bin/sh
set -eu
d=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
test -f "$(dirname "$0")/../../oracle.py" || { echo 'Missing native oracle.' >&2; exit 1; }
(cd "$d" && sha256sum --quiet -c manifest.sha256)
python3 -OB "$(dirname "$0")/../../check_verifier_ast.py" --strict "$d/verify.py"
out=$(python3 -OB "$d/verify.py")
printf '%s\n' "$out" | diff -u "$d/results.txt" -
printf '%s\n' "$out"
