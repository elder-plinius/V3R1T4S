#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_mixed.py object/N-3-11-3-40824words.txt 3 11 3 40824 40095 52488 83ff2137117ca24fb832065ffebfcd16fcdf08d70f861296e5bab2af18eb8f4e || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs_mixed.py object/N-3-11-3-40824words.txt 3 11 3 40824 40095 52488 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
