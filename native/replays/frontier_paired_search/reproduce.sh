#!/bin/sh
set -eu
cd "$(dirname -- "$0")"
native=../..
if [ ! -f "$native/oracle.py" ]; then native=../native; fi
test -f "$native/oracle.py"
python3 -OB "$native/check_verifier_ast.py" --strict verify.py paired_flow.py search.py digit_io.py cli.py audit/verify.py isolated/verify.py
export PYTHONPATH="$native"
out=$(mktemp)
trap 'rm -f -- "$out"' EXIT
for group in audit isolated; do
    python3 -OB -S "$group/verify.py" >"$out"
    diff -u "$group/results.txt" "$out"
done
python3 -OB -S cli.py
for mode in order original; do
    python3 -OB -S search.py 13 2 --mode "$mode" >"$out"
    printf '%s\n' "Depths in entry order [1, 2]" | diff -u - "$out"
done
python3 -OB -S search.py 13 2 --mode exact >"$out"
grep -Fx 'Paired minimum in N^2 units 13/9' "$out"
python3 -OB -S verify.py >"$out"
diff -u results.txt "$out"
cat "$out"
