#!/bin/sh
set -eu
d=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$d" && sha256sum --quiet -c manifest.sha256 && sha256sum --quiet -c inputs.txt)
python3 -OB "$(dirname "$0")/../../check_verifier_ast.py" --strict "$d/verify.py" "$d"/*/*.py
t=$(mktemp)
trap 'rm -f "$t"' EXIT
python3 -OB "$d/verify.py" > "$t"
diff -u "$d/results.txt" "$t"
python3 -OB "$d/astra-ordinarythree-review/verify_review.py" --standalone > "$t"
diff -u "$d/astra-ordinarythree-review/results.txt" "$t"
python3 -OB "$d/astra-third-review/verify.py" > "$t"
diff -u "$d/astra-third-review/results.txt" "$t"
echo 'Support implications passed'
