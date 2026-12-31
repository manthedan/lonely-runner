#!/bin/sh
set -eu
dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
(cd "$dir" && sha256sum -c --quiet manifest.sha256)
export PYTHONUTF8=1
python3 -OB "$dir/../../check_verifier_ast.py" --strict "$dir"/*.py
out=$(mktemp "${TMPDIR:-/tmp}/sprint5-pivot.XXXXXXXX")
trap 'rm -f "$out"' EXIT
trap 'exit 1' HUP INT TERM
python3 -OB "$dir/verify.py" > "$out"
diff -u "$dir/results.txt" "$out"
test "$(python3 -OB "$dir/finder.py" 12582912 --holes 1 12582912 --outsiders 12582917)" = "6291461 12582921 1 4"
test "$(python3 -OB "$dir/finder.py" 4194304 --holes 4194304)" = "EXCEPTION"
if python3 -OB "$dir/finder.py" 4194304 --holes 1 2 >/dev/null 2>&1; then
    echo "CLI accepted excess holes" >&2
    exit 1
fi
test "$(python3 -OB "$dir/finder.py" 12582912 --holes 1 --holes 12582912 --outsiders 12582917)" = "6291461 12582921 1 4"
if python3 -OB "$dir/finder.py" 12582912 --holes 1 12582912 --outsiders 12582917 --outsiders 12582917 >/dev/null 2>&1; then
    echo "CLI discarded a repeated argument" >&2
    exit 1
fi
test "$(python3 -OB "$dir/finder.py" 12582912 --holes 1 2 12582912 --outsiders 12582917 --outsiders 12582923)" = "6291464 12582927 1 7"
test "$(python3 -OB "$dir/finder.py" 8388608 --holes 1 --holes 8388608)" = "4194306 8388611 1 1"
cat "$out"
echo "PASS exact replay and CLI"
