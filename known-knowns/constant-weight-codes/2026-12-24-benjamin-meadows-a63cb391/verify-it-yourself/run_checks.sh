#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-25-6-11-8867words.txt 25 6 11 8867 8817 24630 a63cb391d77a928f7c4f16acac1d08cb2a540c4bb80319ce649b5c1aa5ff4c79 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-25-6-11-8867words.txt 25 6 11 8867 8817 24630 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
