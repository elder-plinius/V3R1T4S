#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_mixed.py object/N-2-12-7-171words.txt 2 12 7 171 162 432 001d1b50dafb9733d7a34e4ce1bea2a7c2d4019b0a20b0908171b947fff9c249 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs_mixed.py object/N-2-12-7-171words.txt 2 12 7 171 162 432 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
