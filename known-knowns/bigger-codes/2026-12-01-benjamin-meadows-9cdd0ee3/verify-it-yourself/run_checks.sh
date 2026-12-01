#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-24-10-10-76words.txt 24 10 10 76 72 170 9cdd0ee33957f43a3a0de83a0ba7dfc12f80900e283d3154575e4a9caa0c2be9 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-24-10-10-76words.txt 24 10 10 76 72 170 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
