#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-25-6-9-4308words.txt 25 6 9 4308 4260 12620 67b2c365a12237149222db148a062b2cd5fc8b32f6f16569ba61279fd8bcd32f || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-25-6-9-4308words.txt 25 6 9 4308 4260 12620 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
