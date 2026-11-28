#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-24-4-5-1926words.txt 24 4 5 1926 1923 2011 21c82892ec44b16e2372cdd8536fd13247ca58b41b04dacc187b916747d91854 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-24-4-5-1926words.txt 24 4 5 1926 1923 2011 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
