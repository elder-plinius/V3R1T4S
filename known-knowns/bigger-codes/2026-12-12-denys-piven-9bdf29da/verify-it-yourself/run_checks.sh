#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
# Python runs with -B, so no bytecode cache is written into the package.
OBJ=object/A-26-6-11-12727words.txt
SHA=9bdf29dacdd50392b4c7f478d9b40cc7aee9fe6508443c263dd153700584f5a1
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(26,6,11): lower bound in the table 12724 (see README, Compared to); upper bound 42017
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 26 6 11 --lo=12724 --hi=42017 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 26 6 11 || fail "a planted bug was not rejected"
echo PASS
