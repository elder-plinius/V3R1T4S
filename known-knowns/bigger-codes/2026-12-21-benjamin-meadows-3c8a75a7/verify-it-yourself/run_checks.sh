#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-28-8-12-4968words.txt 28 8 12 4968 4962 17008 3c8a75a7bc5d8bd74b0a405b781f985df1452a22fbe01f6275a8df51a22e8448 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-28-8-12-4968words.txt 28 8 12 4968 4962 17008 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
