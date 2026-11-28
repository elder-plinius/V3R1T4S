#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-28-10-14-828words.txt 28 10 14 828 817 2628 0ce43796a1f9b8f4d26fdbd9f9d5e59446efd4c958ee2de19a30030a59c69b46 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-28-10-14-828words.txt 28 10 14 828 817 2628 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
