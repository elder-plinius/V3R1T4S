#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_mixed.py object/N-5-8-7-40words.txt 5 8 7 40 39 72 9682bd8342ad1bd6cd15700e3263e9c380f9f8a5785715fd25935b003a701863 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs_mixed.py object/N-5-8-7-40words.txt 5 8 7 40 39 72 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
