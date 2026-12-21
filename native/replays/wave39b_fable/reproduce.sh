#!/bin/sh
# Wave 39B replay (a few seconds): exact int/Fraction checks, then the merged-graph validation.
set -eu
cd "$(dirname "$0")"
python3 -OB verify.py "$@"
