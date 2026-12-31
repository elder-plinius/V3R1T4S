#!/bin/sh
set -eu
DIR="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
PY="${PYTHON:-python3}"
"$PY" -B "$DIR/verify-it-yourself/check_precovery_claim.py" --run-null-test
