#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
py=verify-it-yourself
if ! python3 "$py/check.py" object/board.txt; then echo FAIL; exit 1; fi
for f in square-swap-control.txt distinct-attacker-control.txt; do
  if python3 "$py/check.py" "$py/$f"; then echo FAIL; exit 1; fi
done
echo PASS
