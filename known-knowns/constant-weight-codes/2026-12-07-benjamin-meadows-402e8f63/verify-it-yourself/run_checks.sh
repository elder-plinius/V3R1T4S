#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the cell (bar 89, see README.md; upper bound 95)"
python3 verify-it-yourself/check_cw.py object/A-76-14-8-90words.txt 76 14 8 90 89 95 402e8f63009c9fca24981af86feb8a318a1971841f386035bf914fbd66f644f6 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-76-14-8-90words.txt 76 14 8 90 89 95 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
