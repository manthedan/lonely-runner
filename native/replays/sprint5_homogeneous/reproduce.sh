#!/usr/bin/env bash
if [ -z "${BASH_VERSION:-}" ]; then exec bash "$0" "$@"; fi
set -euo pipefail
p=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$p" && sha256sum --quiet -c manifest.sha256)
python3 -OB "$p/../../check_verifier_ast.py" --strict "$p"/*.py >&2
python3 -OB "$p/verify.py" | cmp "$p/results.txt" -
cat "$p/results.txt"
