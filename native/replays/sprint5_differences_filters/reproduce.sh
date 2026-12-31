#!/bin/sh
set -eu
p=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$p" && sha256sum -c --quiet manifest.sha256)
sh "$p/../sprint5_differences/reproduce.sh" >/dev/null
python3 -OB "$p/../../check_verifier_ast.py" --strict "$p/verify.py"
out=$(python3 -OB "$p/verify.py")
printf '%s\n' "$out" | diff -u "$p/results.txt" -
printf '%s\n' "$out"
