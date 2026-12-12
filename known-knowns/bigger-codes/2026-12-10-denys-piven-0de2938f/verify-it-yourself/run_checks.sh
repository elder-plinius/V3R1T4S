#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
# Python runs with -B, so no bytecode cache is written into the package.
OBJ=object/A-31-8-6-165words.txt
SHA=0de2938f95fc4099f83c771b7ef78963af5df1f7877f27cb01fd68264ae5d9af
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(31,8,6): lower bound in the table 161 (see README, Compared to); upper bound 217
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 31 8 6 --lo=161 --hi=217 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 31 8 6 || fail "a planted bug was not rejected"
echo PASS
