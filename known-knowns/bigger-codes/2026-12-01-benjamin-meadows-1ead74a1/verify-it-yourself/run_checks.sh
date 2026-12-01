#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-22-10-9-36words.txt 22 10 9 36 35 51 1ead74a1c88317056bc9753e71dd47c57b2c61f5ddb74beb8fbe490b86db54bc || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-22-10-9-36words.txt 22 10 9 36 35 51 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
