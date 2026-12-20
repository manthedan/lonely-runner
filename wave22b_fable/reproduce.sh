#!/bin/sh
# Wave 22B replay (<= 15 s): exact int/Fraction checks of the concave-cell profile results.
set -eu
cd "$(dirname "$0")"
python3 -OB ../native/oracle.py >/dev/null
python3 -OB verify.py
