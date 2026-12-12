#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
# Python runs with -B, so no bytecode cache is written into the package.
OBJ=object/A-40-4-5-17513words.txt
SHA=87ca17dd278f75b305d7715d17bd87c54c619fd768f7674119a09039265f4960
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(40,4,5): lower bound in the table 17504 (see README, Compared to); Johnson bound 17784 (this list of the table gives lower bounds only; see the-record-we-beat/RECORD.md for the derivation)
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 40 4 5 --lo=17504 --hi=17784 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 40 4 5 || fail "a planted bug was not rejected"
echo PASS
