#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-26-6-11-12750words.txt 26 6 11 12750 12724 42017 1c261257b10c18104e7aa3b1d2f1bf5f83d5b68b0ac7b59ad938b4fb89dc6ab6 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-26-6-11-12750words.txt 26 6 11 12750 12724 42017 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
