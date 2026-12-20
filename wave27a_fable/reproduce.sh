#!/bin/sh
# Wave 27A replay (<= 15 s): exact int/Fraction checks only.
set -eu
cd "$(dirname "$0")"
python3 -OB verify.py
