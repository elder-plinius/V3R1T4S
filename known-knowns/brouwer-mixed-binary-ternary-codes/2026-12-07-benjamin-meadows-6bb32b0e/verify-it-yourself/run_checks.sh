#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_mixed.py object/N-5-9-7-78words.txt 5 9 7 78 73 174 6bb32b0eb3d0abcf60985fb02e1703eb860b6143345baf6aeb20da6d8bee506b || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs_mixed.py object/N-5-9-7-78words.txt 5 9 7 78 73 174 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
