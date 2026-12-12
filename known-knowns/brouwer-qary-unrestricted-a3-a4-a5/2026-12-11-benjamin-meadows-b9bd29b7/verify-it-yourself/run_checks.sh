#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_qary.py object/A3-12-5-756words.txt 3 12 5 756 729 1557 b9bd29b7f6c2f020ff80a8071da74089fe1011661b381b706bae14dd2d73204c || ok=0
echo "== planted bugs (each must be rejected) and a known code (must pass)"
python3 verify-it-yourself/planted_bugs.py object/A3-12-5-756words.txt 3 12 5 756 729 1557 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
