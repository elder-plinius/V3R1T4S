#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-29-12-12-129words.txt 29 12 12 129 124 298 adb95fad2437ee653c9543063d421589f9c63c6ae6cfd40dcccad688d7108183 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-29-12-12-129words.txt 29 12 12 129 124 298 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
