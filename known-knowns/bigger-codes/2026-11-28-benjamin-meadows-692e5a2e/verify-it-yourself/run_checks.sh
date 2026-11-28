#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-31-10-14-1771words.txt 31 10 14 1771 1539 13519 692e5a2e405f25ebafdc6df0f360e4febff9d0228a7fa5639694f87f49252003 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-31-10-14-1771words.txt 31 10 14 1771 1539 13519 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
