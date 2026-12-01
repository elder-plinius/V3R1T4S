#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-22-10-11-48words.txt 22 10 11 48 46 79 e1b8f26d923bae44c0bf9bc01e32358d08549185a8928520fa950a0fd732cad4 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-22-10-11-48words.txt 22 10 11 48 46 79 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
