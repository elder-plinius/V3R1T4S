#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-23-6-11-3647words.txt 23 6 11 3647 3646 7953 f003e26b49fb63c67eb305b0d47c996b5a8ef5a8271455160232e60b51de89aa || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-23-6-11-3647words.txt 23 6 11 3647 3646 7953 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
