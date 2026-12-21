#!/bin/sh
# Wave 26A replay (<= 15 s): exact int/Fraction checks only.
set -eu
cd "$(dirname "$0")"
python3 -OB ../native/oracle.py >/dev/null
python3 -OB verify.py
