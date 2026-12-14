#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-28-6-8-6360words.txt
SHA=e05977513ebac010b667d7ff7efb9639c74a1cc69df1c648123edd0c13183a1e
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(28,6,8): best value before this package 6359 (see README, Compared to); upper bound 12285
$PY -I verify-it-yourself/check_cw.py "$OBJ" 28 6 8 --lo=6359 --hi=12285 || fail "object rejected"
$PY -I verify-it-yourself/planted_bugs.py "$OBJ" 28 6 8 || fail "a planted bug was not rejected"
echo PASS
