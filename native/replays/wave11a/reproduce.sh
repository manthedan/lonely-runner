#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
python3 -c 'import sys; assert __debug__ and sys.version_info >= (3,9)'
python3 query_graph.py --validate --open
python3 oracle.py
for script in phase2 testgate flat spectrum rational cert algebra topology nerve replay; do
  python3 "$script.py"
done
printf '%s\n' 'Wave 11A phases 1 and 2 replay passed'
