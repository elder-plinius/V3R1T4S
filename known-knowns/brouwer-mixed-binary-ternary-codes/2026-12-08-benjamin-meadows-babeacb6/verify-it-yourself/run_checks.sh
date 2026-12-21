#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_mixed.py object/N-2-10-7-38words.txt 2 10 7 38 36 56 babeacb6397fae4c581dccc1d1f5efeb897b63aa30ad5a4cb64ac2407dccc160 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs_mixed.py object/N-2-10-7-38words.txt 2 10 7 38 36 56 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
