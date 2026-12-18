#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -eu
if [ ! -f object/maj13_size40.ckt ]; then echo "missing object" >&2; echo FAIL; exit 1; fi
if ! sha256sum -c verify-it-yourself/object.sha256; then echo FAIL; exit 1; fi
out=$(python3 verify-it-yourself/check_maj13.py object/maj13_size40.ckt 40) || true
echo "$out"
case "$out" in
  *"gates 40 mismatches 0 inputs_checked 8192"*) ;;
  *) echo FAIL; exit 1 ;;
esac
last=$(printf '%s\n' "$out" | awk 'NF{x=$0} END{print x}')
if [ "$last" != "PASS" ]; then echo FAIL; exit 1; fi
# calibration on the published 46-gate file, same convention
cal=$(python3 verify-it-yourself/check_maj13.py published/maj13_size46.ckt 46) || true
echo "calibration (published/maj13_size46.ckt): $cal" | tr '\n' ' '; echo
case "$cal" in
  *"gates 46 mismatches 0 inputs_checked 8192"*PASS*) ;;
  *) echo FAIL; exit 1 ;;
esac
# convention test: the only order-dependent gate is g39 (tt 0010); with every table read in the reverse order the object must FAIL on 3536 inputs
rev=$(python3 verify-it-yourself/check_maj13.py object/maj13_size40.ckt --reversed-table)
echo "$rev"
case "$rev" in
  *"mismatches 3536 inputs_checked 8192"*) ;;
  *) echo FAIL; exit 1 ;;
esac
echo PASS
