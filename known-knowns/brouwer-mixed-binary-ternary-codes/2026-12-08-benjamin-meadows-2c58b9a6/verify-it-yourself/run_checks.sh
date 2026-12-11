#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_mixed.py object/N-3-11-7-126words.txt 3 11 7 126 108 288 2c58b9a6ecf75c45ec21371ebc48b76e7620ee3c0ed45ffbc52bba0a3dc41d3b || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs_mixed.py object/N-3-11-7-126words.txt 3 11 7 126 108 288 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
