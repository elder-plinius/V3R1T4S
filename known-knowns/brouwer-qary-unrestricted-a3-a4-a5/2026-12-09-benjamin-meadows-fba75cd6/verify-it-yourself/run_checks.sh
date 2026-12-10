#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_qary.py object/A3-15-5-10206words.txt 3 15 5 10206 7929 29213 fba75cd633a669357a90af0aefb487e0f02ea6b8ea701aa00511037fea265c8d || ok=0
echo "== planted bugs (each must be rejected) and a known code (must pass)"
python3 verify-it-yourself/planted_bugs.py object/A3-15-5-10206words.txt 3 15 5 10206 7929 29213 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
