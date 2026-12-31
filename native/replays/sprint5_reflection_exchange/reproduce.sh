#!/bin/sh
set -eu
p=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$p/../sprint5_reflection" && sha256sum -c --quiet manifest.sha256)
(cd "$p/../sprint5_reflection_odd" && sha256sum -c --quiet manifest.sha256)
(cd "$p" && sha256sum -c --quiet manifest.sha256)
python3 -OB "$p/../../check_verifier_ast.py" --strict "$p/verify.py"
out=$(python3 -OB "$p/verify.py")
printf '%s\n' "$out" | diff -u "$p/results.txt" -
printf '%s\n' "$out"
