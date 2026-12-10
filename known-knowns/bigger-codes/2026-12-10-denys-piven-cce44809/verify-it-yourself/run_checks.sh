#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-58-4-5-80981words.txt
SHA=cce44809b53495b6da652ac085d0c452db724e6533662a164abd615a80ea682f
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(58,4,5): lower bound in the table 80980 (see README, Compared to); Johnson bound 83311 (this list of the table gives lower bounds only; see the-record-we-beat/RECORD.md for the derivation)
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 58 4 5 --lo=80980 --hi=83311 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 58 4 5 || fail "a planted bug was not rejected"
echo PASS
