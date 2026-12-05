#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-28-8-10-2175words.txt 28 8 10 2175 2167 7016 3b617ec16b94f84e38dcde9cda6f25ced95fd47fda3e1db0f9736dd8534cc6e0 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-28-8-10-2175words.txt 28 8 10 2175 2167 7016 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
