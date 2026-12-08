#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-30-10-10-377words.txt 30 10 10 377 373 1569 657160c246348eb5b37b3c07fbac8636cfa5cd04c359dfdfbd5577233835a726 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-30-10-10-377words.txt 30 10 10 377 373 1569 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
