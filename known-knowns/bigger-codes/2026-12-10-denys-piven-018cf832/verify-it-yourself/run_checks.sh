#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-57-4-5-75726words.txt
SHA=018cf83217b6230fe357d1aa8f1b3f46afb7978dd9d8c781df4a680d3f71540f
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(57,4,5): lower bound in the table 75700 (see README, Compared to); Johnson bound 79002 (this list of the table gives lower bounds only; see the-record-we-beat/RECORD.md for the derivation)
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 57 4 5 --lo=75700 --hi=79002 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 57 4 5 || fail "a planted bug was not rejected"
echo PASS
