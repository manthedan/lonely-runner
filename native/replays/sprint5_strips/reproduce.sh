#!/bin/sh
set -eu
p=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$p" && sha256sum -c --quiet manifest.sha256)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
python3 -OB "$p/../../check_verifier_ast.py" --strict "$p"/*.py
python3 -OB "$p/verify.py" > "$tmp/one"
diff -u "$p/results.txt" "$tmp/one"
cat "$tmp/one"
python3 -OB "$p/extra.py" > "$tmp/two"
diff -u "$p/extra.txt" "$tmp/two"
cat "$tmp/two"
test "$(python3 -OB "$p/measure.py" 8 5 6 7 --dilation 10000000000000000000)" = '1/3'
if python3 -OB "$p/measure.py" 8 5 6 --insert 2 >"$tmp/error" 2>&1; then exit 1; fi
grep -q 'outside the original grid' "$tmp/error"
