#!/usr/bin/env bash
# Recompute the two certificates, keeping the build outside the source.
set -euo pipefail
cd -- "$(dirname -- "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
"${CXX:-g++}" -std=c++17 -O3 -ftrapv -D_GLIBCXX_ASSERTIONS check_profiles.cpp -o "$work/profiles"
echo check_bounds.py
python3 -IB check_bounds.py "$@"
echo check_profiles.cpp
"$work/profiles" < fixed.txt
