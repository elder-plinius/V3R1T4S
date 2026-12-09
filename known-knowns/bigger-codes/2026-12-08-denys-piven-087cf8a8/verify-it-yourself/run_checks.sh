#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-23-6-11-3650words.txt
SHA=087cf8a86d1206e9c08255a00f630bf8b04d80b32b38c683b31036517d2f0471
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(23,6,11): best value before this package 3649 (see README, Compared to); upper bound 7953
$PY -I verify-it-yourself/check_cw.py "$OBJ" 23 6 11 --lo=3649 --hi=7953 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 23 6 11 || fail "a planted bug was not rejected"
echo PASS
