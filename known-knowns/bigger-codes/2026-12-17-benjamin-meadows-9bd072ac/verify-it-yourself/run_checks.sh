#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-28-8-11-3888words.txt 28 8 11 3888 3842 11896 9bd072ac4a010d77f40c20f711b132f465bc325166d0ca70303c9c9cf743a0bb || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-28-8-11-3888words.txt 28 8 11 3888 3842 11896 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
