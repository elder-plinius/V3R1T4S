#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_mixed.py object/N-10-4-5-244words.txt 10 4 5 244 235 390 26101e5b061edde27dd0c54797b233f71381010f1ffc0714b58d81840184fcc6 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs_mixed.py object/N-10-4-5-244words.txt 10 4 5 244 235 390 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
