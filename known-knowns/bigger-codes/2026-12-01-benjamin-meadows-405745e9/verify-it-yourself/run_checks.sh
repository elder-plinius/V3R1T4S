#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-21-6-7-571words.txt 21 6 7 571 570 828 405745e9256ffb24d9660c3a50529c1b4775f96b671c349d13a27e42aa66d43c || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-21-6-7-571words.txt 21 6 7 571 570 828 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
