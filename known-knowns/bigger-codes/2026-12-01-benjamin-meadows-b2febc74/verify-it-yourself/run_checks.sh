#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-31-14-14-75words.txt 31 14 14 75 66 167 b2febc74f97e8de2741e56c428e7cff314a6418e41c623fe9c9c0ef4d274d302 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-31-14-14-75words.txt 31 14 14 75 66 167 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
