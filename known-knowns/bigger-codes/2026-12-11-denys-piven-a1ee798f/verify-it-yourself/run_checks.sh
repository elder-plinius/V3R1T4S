#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
# Python runs with -B, so no bytecode cache is written into the package.
OBJ=object/A-31-8-8-1374words.txt
SHA=a1ee798fd6a7f903b181234c2eec94b11ddca4ba785b6c4dea5fba5facdf8baf
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(31,8,8): lower bound in the table 1366 (see README, Compared to); Johnson bound 2638 (this list of the table gives lower bounds only; see the-record-we-beat/RECORD.md for the derivation)
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 31 8 8 --lo=1366 --hi=2638 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 31 8 8 || fail "a planted bug was not rejected"
echo PASS
