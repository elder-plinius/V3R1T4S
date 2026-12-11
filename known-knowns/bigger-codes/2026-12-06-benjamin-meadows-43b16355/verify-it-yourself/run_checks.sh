#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-22-4-7-8356words.txt 22 4 7 8356 8338 10032 43b16355438e74b63a1de5327498da7ab7be6bcce55e3ff0933288cf9da55cd3 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-22-4-7-8356words.txt 22 4 7 8356 8338 10032 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
