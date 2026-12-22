#!/bin/sh
# Reproduce every exact computation quoted in the paper (checks C01 to C28).
# The only option is the ASCII flag --full; any other argument is rejected by verify_paper.py.
#   ./reproduce.sh          default run (about 30 seconds)
#   ./reproduce.sh --full   adds the larger exhaustions (about 70 seconds)
set -eu
cd "$(dirname "$0")"
exec python3 -OB verify_paper.py "$@"
