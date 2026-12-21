#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_qary.py object/A3-16-5-24057words.txt 3 16 5 24057 19683 77217 ad02e3af44ab64bd12322309ecb52ce41b10475ac483b42f226973a2f5d6d3b8 || ok=0
echo "== planted bugs (each must be rejected) and a known code (must pass)"
python3 verify-it-yourself/planted_bugs.py object/A3-16-5-24057words.txt 3 16 5 24057 19683 77217 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
