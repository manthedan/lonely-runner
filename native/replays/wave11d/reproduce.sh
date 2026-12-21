#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 query_graph.py --validate
python3 oracle.py
python3 verify_wave11d.py
