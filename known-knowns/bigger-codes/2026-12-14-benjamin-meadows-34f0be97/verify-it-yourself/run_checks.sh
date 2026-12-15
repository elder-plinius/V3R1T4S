#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-27-8-12-3425words.txt 27 8 12 3425 3399 10460 34f0be972e731d5a86b4d0f3a13e1961b3854b558fe5f50ce61d8405aac81422 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-27-8-12-3425words.txt 27 8 12 3425 3399 10460 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
