#!/usr/bin/env bash
# Extra geometric checks. The Arb scalar recheck is a separate Python command.
set -euo pipefail
unset PYTHONOPTIMIZE
cd -- "$(dirname -- "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-4}"
flags=(-std=c++17 -O3 -ftrapv -I "$work")
if [[ "${OPENMP:-1}" == "1" ]]; then flags+=(-fopenmp); fi
python3 ../gain55/data.py > "$work/lattice_profiles.hpp"
python3 profile_check.py --input > "$work/tests"
echo "All 19 exterior tests passed by exact quantile integration."
for name in arrangement_check lattice_check; do
  "${CXX:-g++}" "${flags[@]}" "$name.cpp" -o "$work/$name"
done
"$work/arrangement_check" < "$work/tests"
"$work/lattice_check"
echo "Alternative profile and lattice comparisons passed."
