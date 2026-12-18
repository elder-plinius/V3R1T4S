#!/bin/sh
set -eu
if python3 -I verify-it-yourself/check_covering.py object/knights_35x35_181.txt && awk -f verify-it-yourself/check_covering.awk object/knights_35x35_181.txt; then
  echo PASS
else
  echo FAIL
  exit 1
fi
