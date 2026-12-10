#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-51-6-6-11865words.txt
SHA=f1496fa5622f2a66f155627ad0309ef795573dcec3de86e9dacc6d9c2d058389
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(51,6,6): lower bound in the table 11864 (see README, Compared to); upper bound 16660
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 51 6 6 --lo=11864 --hi=16660 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 51 6 6 || fail "a planted bug was not rejected"
echo PASS
