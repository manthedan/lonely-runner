#!/usr/bin/env bash
# Reproduce the finite checks in a temporary directory.
set -euo pipefail
usage() { echo "Usage: $0 [--check] [--jobs N] [--gpu | --gpu-audit]" >&2; exit 2; }
compare=no
mode=cpu
jobs=
while (( $# )); do
  case "$1" in
    --check) [[ $compare == no ]] || usage; compare=yes ;;
    --jobs) [[ -z $jobs && ${2-} =~ ^[1-9][0-9]*$ ]] || usage; jobs=$2; shift ;;
    --gpu|--gpu-audit) [[ $mode == cpu ]] || usage; mode=${1#--} ;;
    *) usage ;;
  esac
  shift
done
unset PYTHONOPTIMIZE
cd -- "$(dirname -- "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-4}"
if [[ $mode != cpu && -z $jobs ]]; then
  jobs=$OMP_NUM_THREADS
  [[ $jobs =~ ^[1-9][0-9]*$ ]] || usage
fi
flags=(-std=c++17 -O3 -ftrapv -I "$work")
# On GCC this can replace library calls with inline signed overflow traps.
if [[ -n $jobs ]]; then
  traps=(-fsanitize=signed-integer-overflow -fsanitize-undefined-trap-on-error)
  if "${CXX:-g++}" "${traps[@]}" -x c++ -c /dev/null -o /dev/null 2>/dev/null; then
    flags+=("${traps[@]}")
  fi
fi
if [[ "${OPENMP:-1}" == "1" ]]; then flags+=(-fopenmp); fi
python3 data.py > "$work/lattice_profiles.hpp"
programs=(profiles grids low)
if [[ $mode != cpu ]]; then
  # nvcc locates its toolkit relative to the real executable on some systems.
  nvcc=$(command -v "${NVCC:-nvcc}") || { echo "CUDA requires nvcc." >&2; exit 2; }
  nvcc=$(python3 -c 'import os, sys; print(os.path.realpath(sys.argv[1]))' "$nvcc")
  programs+=(lattice)
fi
build() {
  if [[ $1 == lattice ]]; then
    "$nvcc" -std=c++17 -O3 -arch=native -Xcompiler=-ftrapv -I "$work" lattice.cu -o "$work/lattice"
  else
    "${CXX:-g++}" "${flags[@]}" "$1.cpp" -o "$work/$1"
  fi
}
if [[ -n $jobs ]] && (( jobs >= ${#programs[@]} )); then
  pids=()
  for program in "${programs[@]}"; do
    build "$program" &
    pids+=("$!")
  done
  status=0
  for pid in "${pids[@]}"; do wait "$pid" || status=$?; done
  if (( status )); then exit "$status"; fi
else
  for program in "${programs[@]}"; do build "$program"; done
fi
run_checks() {
  if [[ -n $jobs ]]; then
    OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1 python3 parallel.py "$work" "$jobs" "$mode" "$compare"
    return
  fi
  python3 profiles.py "$work/profiles"
  "$work/grids"
  "$work/low"
  python3 scalar.py "$OMP_NUM_THREADS"
}
if [[ "$compare" == yes ]]; then
  run_checks > "$work/results.txt"
  diff -u results.txt "$work/results.txt"
  echo "All finite checks passed and reproduced results.txt."
  if [[ $mode == gpu-audit ]]; then
    echo "CPU and GPU agree on all 13,242 unrounded integer totals."
  fi
  tail -n 4 "$work/results.txt"
else
  run_checks
fi
