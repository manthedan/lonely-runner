#!/bin/sh
set -eu
d=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
(cd "$d" && sha256sum --quiet -c manifest.sha256)
python3 -OB "$d/../../check_verifier_ast.py" --strict "$d"/*.py
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
python3 -OB "$d/verify.py" >"$tmp/results"
diff -u "$d/results.txt" "$tmp/results"
test "$(python3 -OB "$d/sweep.py" 8 5 6 7)" = 1/3
if python3 -OB "$d/sweep.py" 8 7 7 >"$tmp/bad" 2>&1; then exit 1; fi
tail -1 "$tmp/results"
