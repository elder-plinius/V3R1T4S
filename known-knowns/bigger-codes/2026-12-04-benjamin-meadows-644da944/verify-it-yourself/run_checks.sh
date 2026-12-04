#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-25-4-6-7891words.txt 25 4 6 7891 7800 8379 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-25-4-6-7891words.txt 25 4 6 7891 7800 8379 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
