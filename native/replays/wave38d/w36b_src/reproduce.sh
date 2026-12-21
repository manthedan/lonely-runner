#!/bin/bash
set -eu
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp reproduce.sh manifest.json verify.py blueprint.md delta_* "$d/"
native=${NATIVE:-$(realpath ../../repo_ref/native)}
ln -s "$native" "$d/base_native"
python3 -OB "$d/verify.py"
