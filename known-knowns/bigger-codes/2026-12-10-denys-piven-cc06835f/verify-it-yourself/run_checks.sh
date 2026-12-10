#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
# Python runs with -B, so no bytecode cache is written into the package.
OBJ=object/A-45-8-8-8271words.txt
SHA=cc06835f24bcaa77dcf1ae0f404550f7287cb1a6eae31e76d8fb5ffcd2bf7396
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(45,8,8): lower bound in the table 8258 (see README, Compared to); Johnson bound 21285 (this list of the table gives lower bounds only; see the-record-we-beat/RECORD.md for the derivation)
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 45 8 8 --lo=8258 --hi=21285 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 45 8 8 || fail "a planted bug was not rejected"
echo PASS
