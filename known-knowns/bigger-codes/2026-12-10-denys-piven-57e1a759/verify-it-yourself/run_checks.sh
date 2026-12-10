#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line: PASS or FAIL)
OBJ=object/A-36-8-7-775words.txt
SHA=57e1a759a242f5c53d9ec050dcbd0def4bd78ed043ddc0883dc58756d67dc3ea
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
got=$($PY -I -B -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$OBJ") || fail "cannot read $OBJ"
echo "sha256 $got"
[ "$got" = "$SHA" ] || fail "sha256 differs from $SHA"
# cell A(36,8,7): lower bound in the table 768 (see README, Compared to); upper bound 1620
$PY -I -B verify-it-yourself/check_cw.py "$OBJ" 36 8 7 --lo=768 --hi=1620 || fail "object rejected"
$PY -I -B verify-it-yourself/planted_bugs.py "$OBJ" 36 8 7 || fail "a planted bug was not rejected"
echo PASS
