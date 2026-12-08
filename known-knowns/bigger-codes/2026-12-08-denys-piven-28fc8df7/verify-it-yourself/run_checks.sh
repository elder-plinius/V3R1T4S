#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-25-4-6-7951words.txt
SHA=28fc8df7b8964d083b1c20d5daf4905e709c38999d1e66059ab5ed192f528880
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(25,4,6): best value before this package 7891 (see README, Compared to); Johnson bound 8379 (the d=4 part of the table lists lower bounds only; computed without table cells by A(n,4,w) <= floor(n/w A(n-1,4,w-1)) and <= floor(n/(n-w) A(n-1,4,w)), from A(m,4,2) = floor(m/2))
$PY -I verify-it-yourself/check_cw.py "$OBJ" 25 4 6 --lo=7891 --hi=8379 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 25 4 6 || fail "a planted bug was not rejected"
echo PASS
