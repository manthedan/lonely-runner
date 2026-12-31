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
