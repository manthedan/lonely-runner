#!/bin/sh
# Wave 22B replay, Phase 1 + Phase 2 (<= 15 s): exact int/Fraction checks only.
set -eu
cd "$(dirname "$0")"
python3 -OB ../native/oracle.py >/dev/null
python3 -OB verify.py
python3 -OB verify_phase2.py
