#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
# Python runs with -B, so no bytecode cache is written into the package.
OBJ=object/A-63-4-5-115339words.txt
SHA=6621af24065c148922f710159e26a1feae2591fb1d3290fd732c98b564913979
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(63,4,5): lower bound in the table 115337 (see README, Compared to); Johnson bound 119133 (this list of the table gives lower bounds only; see the-record-we-beat/RECORD.md for the derivation)
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 63 4 5 --lo=115337 --hi=119133 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 63 4 5 || fail "a planted bug was not rejected"
echo PASS
