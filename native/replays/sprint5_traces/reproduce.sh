#!/bin/sh
set -eu
d=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
(cd "$d" && sha256sum --quiet -c manifest.sha256)
python3 -OB "$d/../../check_verifier_ast.py" --strict "$d"/*.py
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
python3 -OB "$d/verify.py" >"$tmp/results"
diff -u "$d/results.txt" "$tmp/results"
python3 -OB "$d/check_contact.py" >"$tmp/contact"
diff -u "$d/contact.txt" "$tmp/contact"
tail -n 1 "$d/contact.txt"
