#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-26-6-11-12728words.txt 26 6 11 12728 12724 42017 43f8fbcb16ec0c2b3706aeb964613bea10d3247a3c22075e5f6e58e74f519161 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-26-6-11-12728words.txt 26 6 11 12728 12724 42017 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
