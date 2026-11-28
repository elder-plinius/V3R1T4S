#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-26-6-11-12335words.txt 26 6 11 12335 12225 42017 c6d7e53c2bff689bc6ff644557b786d1c0d059da0c19cd435924f3a71e5457cf || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-26-6-11-12335words.txt 26 6 11 12335 12225 42017 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
