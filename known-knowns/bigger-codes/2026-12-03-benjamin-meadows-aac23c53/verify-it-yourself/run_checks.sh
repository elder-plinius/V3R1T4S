#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-29-10-10-272words.txt 29 10 10 272 266 1090 aac23c53181aafce4fb14915f2fa47988cc16dd82f598d8f40c00c7d40b5919d || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-29-10-10-272words.txt 29 10 10 272 266 1090 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
