#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-25-6-9-4303words.txt 25 6 9 4303 4260 12620 45a040e18a067e4754b1f03aa3b617bd509ad47db673697936cb23898ac68c5d || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-25-6-9-4303words.txt 25 6 9 4303 4260 12620 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
