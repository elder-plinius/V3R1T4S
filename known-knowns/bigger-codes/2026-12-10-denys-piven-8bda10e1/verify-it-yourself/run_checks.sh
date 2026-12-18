#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-52-6-6-12713words.txt
SHA=8bda10e1d8c3b9e757648fdab8ca7b945a16a5e0e1248fc8acd53074e5d08065
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(52,6,6): lower bound in the table 12712 (see README, Compared to); upper bound 17680
$PY -I verify-it-yourself/check_cw.py "$OBJ" 52 6 6 --lo=12712 --hi=17680 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 52 6 6 || fail "a planted bug was not rejected"
echo PASS
