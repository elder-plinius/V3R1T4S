#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
# Python runs with -B, so no bytecode cache is written into the package.
OBJ=object/A-41-4-5-19568words.txt
SHA=9931d773d29ddd9cbf0e22f741c663c49f31572f5948cc0ecc136e0c31879f7e
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(41,4,5): lower bound in the table 19258 (see README, Compared to); Johnson bound 20254 (this list of the table gives lower bounds only; see the-record-we-beat/RECORD.md for the derivation)
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 41 4 5 --lo=19258 --hi=20254 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 41 4 5 || fail "a planted bug was not rejected"
echo PASS
