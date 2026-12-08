#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-25-6-12-9915words.txt
SHA=9dd33b28f1346c7eb8b625f3600f63cb004fc43f0e4e8cfe1a52f7a223aeb033
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(25,6,12): best value before this package 9910 (see README, Compared to); upper bound 30587
$PY -I verify-it-yourself/check_cw.py "$OBJ" 25 6 12 --lo=9910 --hi=30587 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 25 6 12 || fail "a planted bug was not rejected"
echo PASS
