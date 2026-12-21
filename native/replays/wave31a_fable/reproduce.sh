#!/bin/sh
# Wave 31A replay (<= 15 s): exact int/Fraction checks only. Phase 1 then Phase 2. Add --deep for the wider exact checks.
set -eu
cd "$(dirname "$0")"
python3 -OB verify.py "$@"
python3 -OB verify_phase2.py "$@"
