#!/bin/sh
set -eu
D=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
sh "$D/../sprint3_centers_residues/reproduce.sh"
(cd "$D" && sha256sum -c manifest.sha256)
python3 -OB "$D/../../check_verifier_ast.py" --strict "$D/verify.py"
output=$(python3 -OB "$D/verify.py")
printf '%s\n' "$output" | diff -u "$D/results.txt" -
printf '%s\n' "$output"
