#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Needs Python 3.9+ with python-flint, sympy, mpmath, scipy, numpy (see how-we-built-it/requirements.txt).
# Set PY or V3R1T4S_PYTHON to choose the interpreter. Set FULL=1 to also rerun the 160-bit precision check.
PY=${PY:-${V3R1T4S_PYTHON:-python3}}
$PY verify-it-yourself/bound.py object/chains.json 1 5 4 80 || { echo FAIL; exit 1; }
$PY verify-it-yourself/identities.py || { echo FAIL; exit 1; }
$PY verify-it-yourself/controls.py object/control_object_9_100.json object/chains.json 1 5 || { echo FAIL; exit 1; }
$PY verify-it-yourself/mutants.py || { echo FAIL; exit 1; }
if [ "$FULL" = "1" ]; then
  $PY verify-it-yourself/bound.py object/chains.json 1 5 4 160 || { echo FAIL; exit 1; }
fi
if $PY verify-it-yourself/bound.py object/chains.json 199 1000 4 80 >/dev/null 2>&1; then
  echo "negative control B'=199/1000 unexpectedly passed"
  echo FAIL
  exit 1
fi
echo PASS
