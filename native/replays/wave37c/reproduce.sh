#!/bin/sh
set -eu
cd -- "$(dirname -- "$0")"
python3 -OB verify.py "$@"
