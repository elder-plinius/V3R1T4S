#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-26-6-11-12729words.txt 26 6 11 12729 12724 42017 cd966cf3bcdf982fe6acb7aa6f4adedf4452e5e8a5c9568e6016fd5eec8017a0 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-26-6-11-12729words.txt 26 6 11 12729 12724 42017 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
