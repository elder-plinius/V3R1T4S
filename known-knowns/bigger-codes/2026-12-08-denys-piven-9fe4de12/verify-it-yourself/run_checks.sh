#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-22-4-8-16572words.txt
SHA=9fe4de126ae77e507a643ede45775001e12e3cb53c6747a9420549fe2c50ad39
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(22,4,8): best value before this package 16545 (see README, Compared to); Johnson bound 20674 (the d=4 part of the table lists lower bounds only; computed without table cells by A(n,4,w) <= floor(n/w A(n-1,4,w-1)) and <= floor(n/(n-w) A(n-1,4,w)), from A(m,4,2) = floor(m/2))
$PY -I verify-it-yourself/check_cw.py "$OBJ" 22 4 8 --lo=16545 --hi=20674 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 22 4 8 || fail "a planted bug was not rejected"
echo PASS
