#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line is PASS or FAIL; exit status 0 only on PASS.
set -u
PY=python
command -v python3 >/dev/null 2>&1 && PY=python3
$PY verify-it-yourself/check.py object/object_n17_rt99.json
rc=$?
if [ $rc -ne 0 ]; then
  echo FAIL
  exit 1
fi
exit 0
