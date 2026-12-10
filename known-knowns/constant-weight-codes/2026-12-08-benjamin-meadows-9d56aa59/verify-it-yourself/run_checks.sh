#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the cell (bar 89, see README.md; upper bound 93)"
python3 verify-it-yourself/check_cw.py object/A-75-14-8-90words.txt 75 14 8 90 89 93 9d56aa59979d93cae097e251afba0cebe318fb69c5db8c31bfda07ce25c522d1 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-75-14-8-90words.txt 75 14 8 90 89 93 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
