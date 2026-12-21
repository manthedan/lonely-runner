#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"

python3 -OB verify.py
