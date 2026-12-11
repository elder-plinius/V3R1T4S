#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
# Python runs with -B, so no bytecode cache is written into the package.
OBJ=object/A-30-6-6-1321words.txt
SHA=a0c5fa6db1b9e16876fec3dc03b7ecbf6a532c93f38daaa7b0a14f4cbf615e05
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(30,6,6): lower bound in the table 1319 (see README, Compared to); upper bound 1820
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 30 6 6 --lo=1319 --hi=1820 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 30 6 6 || fail "a planted bug was not rejected"
echo PASS
