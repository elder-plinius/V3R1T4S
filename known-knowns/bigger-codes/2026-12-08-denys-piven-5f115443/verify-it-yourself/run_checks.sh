#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-28-8-10-2177words.txt
SHA=5f115443435946756e5d1df040537dd5e9234dea790d45537d93e58e642b628a
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(28,8,10): best value before this package 2175 (see README, Compared to); upper bound 7016
$PY -I verify-it-yourself/check_cw.py "$OBJ" 28 8 10 --lo=2175 --hi=7016 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 28 8 10 || fail "a planted bug was not rejected"
echo PASS
