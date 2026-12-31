#!/bin/sh
set -eu
D=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$D" && sha256sum -c manifest.sha256)
python3 -OB "$D/../../check_verifier_ast.py" --strict "$D/verify.py" "$D/witness.py"
dest=$(mktemp)
trap 'rm -f "$dest"' EXIT
python3 -OB "$D/verify.py" > "$dest"
diff -u "$D/results.txt" "$dest"
cat "$dest"
