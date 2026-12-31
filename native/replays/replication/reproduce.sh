#!/bin/sh
set -eu
cd "$(dirname -- "$0")"
native=../..
if [ ! -f "$native/oracle.py" ]; then
    native=../native
fi
test -f "$native/oracle.py"
sha256sum --quiet -c manifest.sha256
python3 -OB "$native/check_verifier_ast.py" --strict ./*.py */*.py */*/*.py
out=$(python3 -OB -S verify.py)
printf '%s\n' "$out" | diff -u results.txt -
printf '%s\n' "$out"
