#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-26-6-11-12723words.txt
SHA=ef919dfaa8d85c3fa0b22c2470f963f786440ceee53fb82f0d1d1b8e6131254e
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(26,6,11): best value before this package 12548 (see README, Compared to); upper bound 42017
$PY -I verify-it-yourself/check_cw.py "$OBJ" 26 6 11 --lo=12548 --hi=42017 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 26 6 11 || fail "a planted bug was not rejected"
echo PASS
