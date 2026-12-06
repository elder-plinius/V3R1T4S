#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-27-8-12-3400words.txt 27 8 12 3400 3393 10460 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-27-8-12-3400words.txt 27 8 12 3400 3393 10460 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
