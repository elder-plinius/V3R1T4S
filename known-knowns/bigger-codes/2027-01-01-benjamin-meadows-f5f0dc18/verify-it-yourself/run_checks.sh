#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-25-6-11-8905words.txt 25 6 11 8905 8867 24630 f5f0dc18d4403cd36770d6e7ca41b495edb0fb9dda6dd04636020aa39284d747 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-25-6-11-8905words.txt 25 6 11 8905 8867 24630 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
