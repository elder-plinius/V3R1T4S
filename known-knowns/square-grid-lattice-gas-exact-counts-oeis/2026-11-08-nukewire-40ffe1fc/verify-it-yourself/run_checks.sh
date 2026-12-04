#!/bin/sh
# Standalone verification for the A210662 row-29 package, invoked as
# `sh verify-it-yourself/run_checks.sh` in the package folder with any
# Python 3.8+ (standard library only); the run takes roughly 15-30 minutes
# and its final output line is PASS or FAIL.
cd "$(dirname "$0")/.." || exit 1
PY=""
for c in python3 python py; do
  if command -v "$c" >/dev/null 2>&1; then PY="$c"; break; fi
done
if [ -z "$PY" ]; then
  echo "FAIL: no python interpreter found (tried python3, python, py)"
  exit 1
fi
"$PY" verify-it-yourself/verify_row29.py 2>&1
rc=$?
if [ $rc -ne 0 ]; then
  exit 1
fi
