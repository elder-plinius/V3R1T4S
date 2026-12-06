#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-24-4-5-1928words.txt 24 4 5 1928 1926 2011 16fb39ef26b09b6d40c243dfbc0db9cfdad4089a5a9cbff8c755b284b4cbc88a || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-24-4-5-1928words.txt 24 4 5 1928 1926 2011 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
