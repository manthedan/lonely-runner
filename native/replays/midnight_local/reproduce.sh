#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ -f ../../oracle.py ]; then
    native=../..
else
    native=../native
fi
unset PYTHONPATH
python3 -OB -S "$native/check_verifier_ast.py" --strict ./*.py
work=$(mktemp -d)
trap 'rm -f "$work/a" "$work/b"; rmdir "$work"' EXIT
check_program() {
    python3 -OB -S "$1" > "$work/a"
    python3 -OB -S "$1" > "$work/b"
    cmp "$work/a" "$work/b"
    cmp "$work/a" "$2"
    printf '%s matches both runs\n' "$2"
}
check_program verify.py results.txt
check_program trial.py trial.txt
check_program profile_rows.py profile_results.txt
