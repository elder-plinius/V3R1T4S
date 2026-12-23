#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-26-6-13-16378words.txt
SHA=ec82f3c26c0d975b3d74bd3691f2923ce672f22be224a5ea7f5f895509088191
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(26,6,13): best value before this package 16254 (see README, Compared to); upper bound 61174
$PY -I verify-it-yourself/check_cw.py "$OBJ" 26 6 13 --lo=16254 --hi=61174 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 26 6 13 || fail "a planted bug was not rejected"
echo PASS
