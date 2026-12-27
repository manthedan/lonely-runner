#!/bin/sh
set -eu
d=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
(cd "$d" && sha256sum --quiet -c manifest.sha256)
python3 -OB "$(dirname "$0")/../../check_verifier_ast.py" --strict "$d"/*.py
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
python3 -OB "$d/verify.py" >"$tmp/results"
diff -u "$d/results.txt" "$tmp/results"
tail -n 1 "$d/results.txt"
