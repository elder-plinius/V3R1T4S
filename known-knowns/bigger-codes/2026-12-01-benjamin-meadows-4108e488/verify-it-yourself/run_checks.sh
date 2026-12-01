#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-31-10-14-1777words.txt 31 10 14 1777 1771 13519 4108e488a7b16012d5428241a709b78d01fd0a5ee5e3506ebdff875b0c68cdef || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-31-10-14-1777words.txt 31 10 14 1777 1771 13519 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
