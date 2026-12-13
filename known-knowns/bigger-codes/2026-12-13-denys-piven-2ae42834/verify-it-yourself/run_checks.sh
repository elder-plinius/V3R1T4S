#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
# Python runs with -B, so no bytecode cache is written into the package.
OBJ=object/A-31-6-5-377words.txt
SHA=2ae428343067e2a9802f963a32bf14de30167998b6bcaa4fc48a43d41508b262
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(31,6,5): lower bound in the table 372 (see README, Compared to); upper bound 415
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 31 6 5 --lo=372 --hi=415 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 31 6 5 || fail "a planted bug was not rejected"
echo PASS
