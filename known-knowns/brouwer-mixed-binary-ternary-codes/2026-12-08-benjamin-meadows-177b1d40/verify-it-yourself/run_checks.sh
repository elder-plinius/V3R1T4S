#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_mixed.py object/N-3-11-7-109words.txt 3 11 7 109 108 288 177b1d40d6a0ab8eaa854c014ed592e3e0e10608dcc00029102a750c9f9bc3b6 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs_mixed.py object/N-3-11-7-109words.txt 3 11 7 109 108 288 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
