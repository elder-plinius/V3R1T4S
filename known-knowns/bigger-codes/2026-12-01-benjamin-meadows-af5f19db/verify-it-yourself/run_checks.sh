#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-26-12-11-42words.txt 26 12 11 42 41 66 af5f19dbddadfe6d030a47e7d43f4f9a1551e58a3233c44f7d54b60dfea3ce6e || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-26-12-11-42words.txt 26 12 11 42 41 66 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
