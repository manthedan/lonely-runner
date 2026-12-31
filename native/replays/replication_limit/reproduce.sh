#!/bin/sh
set -eu
cd "$(dirname -- "$0")"
native=../..
if [ ! -f "$native/oracle.py" ]; then native=../native; fi
if [ ! -f "$native/oracle.py" ]; then native=../../../../base/native; fi
test -f "$native/oracle.py"
python3 -OB "$native/check_verifier_ast.py" --strict verify.py */verify.py audit_certificate/compare.py whole/*.py
out=$(python3 -OB -S verify.py)
printf '%s\n' "$out" | diff -u results.txt -
printf '%s\n' "$out"
