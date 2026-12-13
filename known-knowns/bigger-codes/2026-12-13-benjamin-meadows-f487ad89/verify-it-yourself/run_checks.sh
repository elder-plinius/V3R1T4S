#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-27-8-12-3401words.txt 27 8 12 3401 3399 10460 f487ad89951c87bef7287d9dcfde51cda0505851d354fdba17158500cbd1db35 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-27-8-12-3401words.txt 27 8 12 3401 3399 10460 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
