#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-26-8-11-2049words.txt 26 8 11 2049 2044 5208 2c8a4f9d6f470a2cffe3bf1f4aae7e8b5ea654997e2856141cab17672fd9b2d3 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-26-8-11-2049words.txt 26 8 11 2049 2044 5208 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
