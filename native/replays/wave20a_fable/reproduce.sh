#!/bin/sh
# Wave 20A replay, Phase 1 + Phase 2 (<= 15 s). Pass --full for the exhaustive r=2 tables
# (Phase 1 through k=62, Phase 2 for 63<=k<=74, about 8 min in total).
set -eu
cd "$(dirname "$0")"
python3 -OB ../native/oracle.py >/dev/null
python3 -OB verify.py "$@"
python3 -OB verify_phase2.py "$@"
