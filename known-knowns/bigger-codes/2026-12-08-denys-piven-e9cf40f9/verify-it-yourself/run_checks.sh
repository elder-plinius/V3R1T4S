#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-26-6-9-5998words.txt
SHA=e9cf40f929ca68bd9e8bfce9e7c7c09c0eb6c1de2881221ca9f813c208193df7
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(26,6,9): best value before this package 5997 (see README, Compared to); upper bound 16122
$PY -I verify-it-yourself/check_cw.py "$OBJ" 26 6 9 --lo=5997 --hi=16122 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 26 6 9 || fail "a planted bug was not rejected"
echo PASS
