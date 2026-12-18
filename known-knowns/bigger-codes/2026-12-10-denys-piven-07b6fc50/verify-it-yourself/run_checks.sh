#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-56-4-5-70248words.txt
SHA=07b6fc50f5b0c4ddcf57488b6fd09fb8787bac85874fbd0c9264500ead3a7e1f
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(56,4,5): lower bound in the table 70242 (see README, Compared to); Johnson bound 72072 (this list of the table gives lower bounds only; see the-record-we-beat/RECORD.md for the derivation)
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 56 4 5 --lo=70242 --hi=72072 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 56 4 5 || fail "a planted bug was not rejected"
echo PASS
