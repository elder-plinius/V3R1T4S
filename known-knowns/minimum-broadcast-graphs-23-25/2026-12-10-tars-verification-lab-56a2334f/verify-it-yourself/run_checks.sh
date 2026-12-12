#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -eu
if [ ! -f object/bcast_n25_e39.json ]; then echo "missing object" >&2; echo FAIL; exit 1; fi
if ! sha256sum -c verify-it-yourself/object.sha256 >/dev/null 2>&1; then echo "object hash mismatch" >&2; echo FAIL; exit 1; fi
o1=$(python3 verify-it-yourself/check_bcast.py object/bcast_n25_e39.json 39) || { echo "$o1"; echo FAIL; exit 1; }
echo "$o1"; [ "$o1" = "PASS edges=39 n=25 rounds=5" ] || { echo FAIL; exit 1; }
o2=$(python3 verify-it-yourself/check2.py object/bcast_n25_e39.json) || { echo "$o2"; echo FAIL; exit 1; }
echo "$o2"; [ "$o2" = "PASS2 n=25 edges=39 rounds=5 sources=25" ] || { echo FAIL; exit 1; }
# checker sanity: the negative example must be rejected, the positive accepted
python3 verify-it-yourself/check_bcast.py verify-it-yourself/calibration/test_pos_Q4.json 32 >/dev/null || { echo FAIL; exit 1; }
if python3 verify-it-yourself/check_bcast.py verify-it-yourself/calibration/test_neg_C16.json >/dev/null 2>&1; then echo FAIL; exit 1; fi
echo PASS
