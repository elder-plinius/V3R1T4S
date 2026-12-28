#!/bin/sh
set -eu
HERE="$(cd "$(dirname "$0")" && pwd)"
PKG="$(cd "$HERE/.." && pwd)"
python3 "$HERE/verify.py" "$PKG/object/union_free_n10_284.txt" || { echo "FAIL"; exit 1; }
