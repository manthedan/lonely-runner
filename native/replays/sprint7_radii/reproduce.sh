#!/bin/sh
# Run in a clean checkout or tracked export of fd415a45.
set -eu
d=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$d" && sha256sum --quiet -c manifest.sha256)
python3 -OB "$(dirname "$0")/../../check_verifier_ast.py" --strict "$d/verify.py"
result=$(python3 -OB "$d/verify.py")
printf '%s\n' "$result" | diff -u "$d/results.txt" -
tail -n 1 "$d/results.txt"
