#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-55-4-5-66598words.txt
SHA=32d12f7d3eee7b0aa3aeb4082ae2ac7e6f1e654527897ddb7cc183b82dd26be0
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(55,4,5): lower bound in the table 66596 (see README, Compared to); Johnson bound 68013 (this list of the table gives lower bounds only; see the-record-we-beat/RECORD.md for the derivation)
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 55 4 5 --lo=66596 --hi=68013 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 55 4 5 || fail "a planted bug was not rejected"
echo PASS
