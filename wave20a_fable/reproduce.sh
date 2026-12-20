#!/bin/sh
# Wave 20A replay (<= 15 s). Pass --full for the r=2 table through k=62 (about 4 min).
set -eu
cd "$(dirname "$0")"
python3 -OB ../native/oracle.py >/dev/null
python3 -OB verify.py "$@"
