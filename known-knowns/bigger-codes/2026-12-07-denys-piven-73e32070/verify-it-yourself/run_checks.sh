#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-26-6-11-12544words.txt
SHA=73e320703328c24c5874fcf83349fc2b36fd7dad8ac17f5c64dafbf2f9315cb7
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# table cell A(26,6,11) at the fetch in the-record-we-beat/RECORD.md: lower bound 12504, upper bound 42017
$PY -I verify-it-yourself/check_cw.py "$OBJ" 26 6 11 --lo=12504 --hi=42017 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 26 6 11 || fail "a planted bug was not rejected"
echo PASS
