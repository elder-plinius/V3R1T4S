#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-28-4-6-15995words.txt
SHA=179b02003738081c3d694f706ad3ca1ca7b34708e640bfd4cec2f98d46e1b34a
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(28,4,6): best value before this package 15985 (see README, Compared to); Johnson bound 16380 (the d=4 part of the table lists lower bounds only; computed without table cells by A(n,4,w) <= floor(n/w A(n-1,4,w-1)) and <= floor(n/(n-w) A(n-1,4,w)), from A(m,4,2) = floor(m/2))
$PY -I verify-it-yourself/check_cw.py "$OBJ" 28 4 6 --lo=15985 --hi=16380 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 28 4 6 || fail "a planted bug was not rejected"
echo PASS
