#!/bin/sh
# Run from the package folder:  sh verify-it-yourself/run_checks.sh
# The last output line is PASS or FAIL (exit status 0 or 1).  Python 3 standard library only
# (set PYTHON=python where the interpreter has that name).  Nothing is written to disk.
#   1. object/object.prefs has the sha256 recorded in INDEX.csv
# Counters written in the session that found the object:
#   2. count_by_enumeration.py : backtracking over all perfect matchings, every completed
#      matching re-checked against the definition
#   3. count_by_rotations.py   : Gale-Shapley, rotations, rotation poset, number of down-sets
#      (shares no code with 2)
#   4. check_list.py           : the 1008 matchings listed in matchings.txt are perfect
#      matchings without blocking pair and pairwise different (no search at all)
# Counters written independently in the kit run (they share no code with 2 to 4 or with each other):
#   5. enum_count.py           : enumeration from the definition, full re-check of every matching
#   6. rotation_count.py       : rotation poset, number of down-sets
#   7. naive_all_perms.py      : a pass over all 10! perfect matchings (the extra recount)
#   8. blocks_and_lists.py     : the list of 1008 matchings checked again, and the stable pairs
#      tested for the patterns of a direct sum (B1) and of a product with the order-2 instance
#      (B2a, B2b); all three must be ruled out
# All counts must equal 1008.
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
PY=${PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
WANT=$(sed -n 2p INDEX.csv | awk -F, '{print $NF}' | tr -d '\r\n ')
GOT=$($PY -I -c "import hashlib,sys; print(hashlib.sha256(open('object/object.prefs','rb').read()).hexdigest())" 2>&1) || fail "cannot hash the object: $GOT"
GOT=$(printf '%s' "$GOT" | tr -d '\r\n ')
[ "$GOT" = "$WANT" ] || fail "object/object.prefs has sha256 $GOT, INDEX.csv says $WANT"
echo "sha256 of object/object.prefs: $GOT (as in INDEX.csv)"
OUT=$($PY -I verify-it-yourself/count_by_enumeration.py object/object.prefs 1008 2>&1) || fail "$OUT"
echo "$OUT"
echo "$OUT" | grep -q "stable matchings = 1008 " || fail "enumeration did not report 1008"
OUT=$($PY -I verify-it-yourself/count_by_rotations.py object/object.prefs 1008 2>&1) || fail "$OUT"
echo "$OUT"
echo "$OUT" | grep -q "stable matchings = 1008 " || fail "rotation counter did not report 1008"
OUT=$($PY -I verify-it-yourself/check_list.py object/object.prefs verify-it-yourself/matchings.txt 2>&1) || fail "$OUT"
echo "$OUT"
echo "$OUT" | grep -q ": 1008 distinct stable matchings verified" || fail "list check did not confirm 1008"
OUT=$($PY -I verify-it-yourself/enum_count.py object/object.prefs 1008 2>&1) || fail "$OUT"
echo "$OUT"
echo "$OUT" | grep -q "n=10 stable_matchings=1008" || fail "enum_count did not report 1008"
OUT=$($PY -I verify-it-yourself/rotation_count.py object/object.prefs 1008 2>&1) || fail "$OUT"
echo "$OUT"
echo "$OUT" | grep -q "order 10: 43 rotations, 1008 down-sets" || fail "rotation_count did not report 1008"
OUT=$($PY -I verify-it-yourself/naive_all_perms.py object/object.prefs 2>&1) || fail "$OUT"
echo "$OUT"
echo "$OUT" | grep -q "3628800 perfect matchings visited, 1008 of them stable" || fail "the pass over all 10! matchings did not report 1008"
OUT=$($PY -I verify-it-yourself/blocks_and_lists.py object/object.prefs verify-it-yourself/matchings.txt 1008 2>&1) || fail "$OUT"
echo "$OUT"
echo "$OUT" | grep -q "list check: 1008 lines, 0 rejected, 1008 distinct stable matchings" || fail "second list check did not confirm 1008"
echo "$OUT" | grep -q "^B1  direct sum: stable-pair graph is connected -> ruled out" || fail "direct-sum pattern not ruled out"
echo "$OUT" | grep -q "^B2a .*: ruled out" || fail "doubling pattern not ruled out"
echo "$OUT" | grep -q "^B2b .*: ruled out" || fail "product pattern not ruled out"
echo PASS
