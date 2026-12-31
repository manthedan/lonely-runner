#!/bin/sh
set -eu
D=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$D" && sha256sum -c --quiet manifest.sha256)
python3 -OB "$D/../../check_verifier_ast.py" --strict "$D/verify.py"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -OB "$D/verify.py" > "$tmp"
diff -u "$D/results.txt" "$tmp"
cat "$tmp"
