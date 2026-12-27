#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# The table shows no upper bound for A(19,4,7); 3876 is the recursive Johnson bound, used here as the upper limit.
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-19-4-7-3327words.txt 19 4 7 3327 3317 3876 85dfb651932b647b45e9a6155d8cee6536d33d7ab9d71e40b40ca88232d9e47d || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-19-4-7-3327words.txt 19 4 7 3327 3317 3876 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
