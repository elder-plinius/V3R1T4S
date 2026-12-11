#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
# Python runs with -B, so no bytecode cache is written into the package.
OBJ=object/A-49-6-6-10137words.txt
SHA=9316ad6329cbfc9877ebec6a8a89d8326574d82730dca5d146d052da691b655f
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(49,6,6): lower bound in the table 10135 (see README, Compared to); upper bound 13793
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 49 6 6 --lo=10135 --hi=13793 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 49 6 6 || fail "a planted bug was not rejected"
echo PASS
