#!/bin/sh
set -eu
cd "$(dirname "$0")"
exec python3 -OB verify_paper.py
