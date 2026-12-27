#!/bin/sh
# Execute from the pinned repository root. No repository files are modified.
set -eu
pkg=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$pkg" && sha256sum --quiet -c manifest.sha256)
python3 -OB "$(dirname "$0")/../../check_verifier_ast.py" --strict "$pkg/verify.py"
out=$(python3 -OB "$pkg/verify.py")
printf '%s\n' "$out" | diff -u "$pkg/results.txt" -
tail -n 1 "$pkg/results.txt"
