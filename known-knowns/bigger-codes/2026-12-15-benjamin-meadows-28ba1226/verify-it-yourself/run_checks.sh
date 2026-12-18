#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL. The d = 4 section of the table prints no upper bound for this cell; the upper bound passed
# to the checker is the Johnson bound 8379 = floor(25/6 floor(24/5 floor(23/4 floor(22/3 floor(21/2))))).
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-25-4-6-7956words.txt 25 4 6 7956 7954 8379 28ba1226dbeabe688aef7e60aa2afb060c4fb9d2c7effb0d18c7052f059f2b2b || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-25-4-6-7956words.txt 25 4 6 7956 7954 8379 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
