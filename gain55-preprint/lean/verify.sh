#!/usr/bin/env bash
# Build the exact Lean statements. Optional checks replay the proofs.
set -euo pipefail
cd "$(dirname "$0")"

usage() {
  echo "Usage: $0 [--skip-cache] [--replay | --fresh]"
}
cache=yes
replay=none
for option in "$@"; do
  case "$option" in
    --skip-cache) cache=no ;;
    --replay|--fresh)
      if [[ "$replay" != none ]]; then usage >&2; exit 2; fi
      replay="$option" ;;
    -h|--help) usage; exit 0 ;;
    *) usage >&2; exit 2 ;;
  esac
done

# Importing Mathlib for concurrent Lean processes can consume substantial memory.
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-2}"
lean --version
if [[ "$cache" == yes ]]; then
  # Fetch just the transitive dependencies used by the partial proof.
  modules=()
  while IFS= read -r module; do
    modules+=("$module")
  done < <(awk '$1 == "import" && $2 ~ /^Mathlib\./ {print $2}' \
    ./*.lean Gain55/*.lean DoubleGap/*.lean LonelyRunner/*.lean | LC_ALL=C sort -u)
  if (( ${#modules[@]} == 0 )); then
    echo "No Mathlib imports found." >&2
    exit 1
  fi
  lake exe cache get "${modules[@]}"
fi

lake build
lake env lean Verify.lean
echo "Small cases, conditional estimates and finite selection and cost lemmas passed the axiom checks."
case "$replay" in
  --replay) lake env leanchecker -v LonelyRunner DoubleGap Gain55 ;;
  --fresh) lake env leanchecker -v --fresh Gain55 ;;
esac
