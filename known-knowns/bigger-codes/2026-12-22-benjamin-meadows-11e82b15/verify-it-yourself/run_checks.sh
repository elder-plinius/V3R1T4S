#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-27-8-13-4128words.txt 27 8 13 4128 4094 11897 11e82b15214b7f87c88e19f0cca50c69d7c527e2dbde656c3bdb747530f42352 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-27-8-13-4128words.txt 27 8 13 4128 4094 11897 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
