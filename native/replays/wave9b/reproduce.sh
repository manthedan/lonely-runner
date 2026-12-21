#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
unset PYTHONOPTIMIZE
python3 -I -B geometry.py
python3 -I -B pairwise.py
printf '%s\n' 'All finite exact checks passed.'
