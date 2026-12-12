#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
# Python runs with -B, so no bytecode cache is written into the package.
OBJ=object/A-38-6-5-736words.txt
SHA=75687cbe0742ca9504dfee174f12466d989526239f9fcde829d5c6536ae2f3fd
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(38,6,5): lower bound in the table 714 (see README, Compared to); upper bound 842
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 38 6 5 --lo=714 --hi=842 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 38 6 5 || fail "a planted bug was not rejected"
echo PASS
