#!/bin/sh
set -e
DIR="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
cd "$DIR"
PY="${PYTHON:-python3}"
"$PY" -B verify-it-yourself/check_jarvis_clss_package.py
