#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-25-6-11-8761words.txt
SHA=00948243a8eb93be79a56ae5cc6af8f705b898e3b3bc6670d21ff63c0e29c588
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(25,6,11): best value before this package 8734 (see README, Compared to); upper bound 24630
$PY -I verify-it-yourself/check_cw.py "$OBJ" 25 6 11 --lo=8734 --hi=24630 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 25 6 11 || fail "a planted bug was not rejected"
echo PASS
