#!/bin/sh
# Wave 31A replay (<= 15 s): exact int/Fraction checks only. Add --deep for the two exact k=6 lower bounds (~35 s more).
set -eu
cd "$(dirname "$0")"
python3 -OB verify.py "$@"
