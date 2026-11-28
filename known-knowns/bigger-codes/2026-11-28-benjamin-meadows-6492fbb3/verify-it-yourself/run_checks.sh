#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-27-10-13-427words.txt 27 10 13 427 425 1406 6492fbb3242dbde3cb745c160115fda73ba015e0e75a01500e44fa68838f27f0 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-27-10-13-427words.txt 27 10 13 427 425 1406 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
