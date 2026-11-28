#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-27-8-12-3393words.txt 27 8 12 3393 3387 10460 a2c0e7892bc8ecfc6339f531c63fd01bb753f4273849f62e3c409e76a7bb134d || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-27-8-12-3393words.txt 27 8 12 3393 3387 10460 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
