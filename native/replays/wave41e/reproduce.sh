#!/usr/bin/env bash
# Wave 41E independent cross-audit replay of Wave 39B (exact int/Fraction, -OB safe).
set -euo pipefail
cd "$(dirname "$0")"
python3 -OB verify.py "$@"
