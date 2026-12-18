#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-26-8-12-3140words.txt 26 8 12 3140 3108 6741 ead77b301474eb032d0e3c60c9dfa96150ac5804eac87427e3acaf517264d8e3 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-26-8-12-3140words.txt 26 8 12 3140 3108 6741 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
