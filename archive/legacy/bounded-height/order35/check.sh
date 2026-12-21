#!/bin/bash
set -eu
cd -- "$(dirname "$0")"
dir=$(mktemp -d)
trap 'rm -rf -- "$dir"' EXIT
cxx=${CXX:-g++}
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
python3 -IB audit.py
python3 -IB compile_inputs.py "$dir/lines" "$dir/dual"
"$cxx" -O3 -std=c++20 separate.cpp -o "$dir/separate"
"$dir/separate" < "$dir/dual"
"$cxx" -O3 -std=c++20 -march=native lines.cpp -o "$dir/fibers"
"$dir/fibers" < "$dir/lines"
"$cxx" -O3 -std=c++20 -march=native -fopenmp dense.cpp -o "$dir/dense"
"$dir/dense"
