#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-28-8-11-3838words.txt 28 8 11 3838 3832 11896 f3528973d2e49c282f46d156845a0e1b320606410b26b8652f20790e8afe49a7 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-28-8-11-3838words.txt 28 8 11 3838 3832 11896 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
