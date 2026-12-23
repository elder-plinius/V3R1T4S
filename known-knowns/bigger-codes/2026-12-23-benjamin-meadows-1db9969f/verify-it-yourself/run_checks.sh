#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-26-6-11-13920words.txt 26 6 11 13920 13887 42017 1db9969fb4941d37c42cc150c824f3dfbff1830a79cd88ec5b6f7b3ebf12d4ee || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-26-6-11-13920words.txt 26 6 11 13920 13887 42017 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
