#!/usr/bin/env bash
# Reproduce the checks without writing into the source tree.
set -euo pipefail
cd -- "$(dirname -- "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-2}"
flags=(-std=c++17 -O3 -ftrapv)
if [[ "${OPENMP:-1}" == "1" ]]; then flags+=(-fopenmp); fi
"${CXX:-g++}" "${flags[@]}" profiles.cpp -o "$work/profiles"
"${CXX:-g++}" "${flags[@]}" hybrid/profiles.cpp -o "$work/hybrid"
"${CXX:-g++}" "${flags[@]}" triple/profiles.cpp -o "$work/triple"
"${CXX:-g++}" "${flags[@]}" check_even.cpp -o "$work/even"
"${CXX:-g++}" "${flags[@]}" check_hh.cpp -o "$work/hh"
"${CXX:-g++}" "${flags[@]}" check_mixed.cpp -o "$work/mixed"
"${CXX:-g++}" "${flags[@]}" mixed_low.cpp -o "$work/mixed_low"
python3 profiles.py "$work/profiles"
python3 hybrid/profiles.py "$work/hybrid"
python3 triple/profiles.py "$work/triple"
python3 triple/lifts.py
"$work/mixed"
"$work/mixed_low"
"$work/hh" >"$work/table"
cmp "$work/table" hh_table.txt
echo 'All mixed and 352 high row bounds reproduced.'
python3 check_low.py
"$work/even"
python3 check_even.py
python3 check_tail.py
python3 verify.py "$OMP_NUM_THREADS"
