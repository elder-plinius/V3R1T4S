#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_mixed.py object/N-2-12-8-76words.txt 2 12 8 76 75 134 df2bd543fa1baf68bda84a2b558c02260a4e0e082ab9219bb2122c55b95892f8 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs_mixed.py object/N-2-12-8-76words.txt 2 12 8 76 75 134 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
