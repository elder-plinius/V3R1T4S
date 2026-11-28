#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-29-12-13-154words.txt 29 12 13 154 153 441 ce5f62f7a33f74946bb4689a439347a565f83c6c1e3e8babace6e2fb8d775091 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-29-12-13-154words.txt 29 12 13 154 153 441 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
