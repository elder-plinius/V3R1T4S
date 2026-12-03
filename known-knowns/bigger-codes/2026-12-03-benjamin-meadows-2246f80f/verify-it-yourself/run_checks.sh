#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-26-8-9-891words.txt 26 8 9 891 890 1901 2246f80fb08cdb2b33e157565fd96bc150d00ef088e66ac196fe1d5d20173120 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-26-8-9-891words.txt 26 8 9 891 890 1901 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
