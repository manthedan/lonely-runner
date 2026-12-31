#!/bin/sh
set -eu
D=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
(cd "$D" && sha256sum -c --quiet manifest.sha256)
python3 -OB "$D/../../check_verifier_ast.py" --strict "$D/verify.py"
out=$(mktemp "$D/.results.XXXXXX")
trap 'rm -f "$out"' EXIT
python3 -OB "$D/verify.py" > "$out"
diff -u "$D/results.txt" "$out"
cat "$out"
