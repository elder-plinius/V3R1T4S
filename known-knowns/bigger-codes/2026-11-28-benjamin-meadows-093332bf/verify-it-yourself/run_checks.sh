#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-30-10-13-945words.txt 30 10 13 945 941 6724 093332bf18f6eb3d97457c760c85ba7f7c1da1ac08696d4c3b82dc3e764a0a4f || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-30-10-13-945words.txt 30 10 13 945 941 6724 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
