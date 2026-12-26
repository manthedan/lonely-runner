#!/bin/sh
set -eu
D=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
cd "$D/../../.."
(cd "$D" && sha256sum -c --quiet manifest.sha256)
python3 -OB native/check_verifier_ast.py --strict "$D"/*.py
exec python3 -OB "$D/verify.py" "$@"
