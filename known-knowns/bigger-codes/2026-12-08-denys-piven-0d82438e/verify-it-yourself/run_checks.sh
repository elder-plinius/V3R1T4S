#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-22-4-7-8389words.txt
SHA=0d82438e418ad204a206d29cf495f9e85e47d8aa924cbc9f055c694bf0f5794d
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(22,4,7): best value before this package 8356 (see README, Compared to); Johnson bound 10032 (the d=4 part of the table lists lower bounds only; computed without table cells by A(n,4,w) <= floor(n/w A(n-1,4,w-1)) and <= floor(n/(n-w) A(n-1,4,w)), from A(m,4,2) = floor(m/2))
$PY -I verify-it-yourself/check_cw.py "$OBJ" 22 4 7 --lo=8356 --hi=10032 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 22 4 7 || fail "a planted bug was not rejected"
echo PASS
