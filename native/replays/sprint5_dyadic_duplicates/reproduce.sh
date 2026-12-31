#!/bin/sh
set -eu
d=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$d" && sha256sum -c --quiet manifest.sha256)
sh "$d/../sprint5_dyadic_uniform/reproduce.sh" >/dev/null
python3 -OB "$d/../../check_verifier_ast.py" --strict "$d/verify.py"
out=$(python3 -OB "$d/verify.py")
printf '%s\n' "$out" | diff -u "$d/results.txt" -
printf '%s\n' "$out"
