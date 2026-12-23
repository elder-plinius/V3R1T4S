#!/bin/sh
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
if python verify-it-yourself/verify_qubit_ea.py self-test && python verify-it-yourself/verify_qubit_ea.py check object/object.json; then
  echo PASS
else
  echo FAIL
  exit 1
fi
