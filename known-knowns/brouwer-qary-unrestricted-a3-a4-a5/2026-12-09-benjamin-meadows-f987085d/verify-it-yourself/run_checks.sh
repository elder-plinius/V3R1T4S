#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_qary.py object/A3-16-5-23328words.txt 3 16 5 23328 19683 77217 f987085d9204033c72c32ebc557d735cc4ef5d045365525bc2ac4ae2583e1c0f || ok=0
echo "== planted bugs (each must be rejected) and a known code (must pass)"
python3 verify-it-yourself/planted_bugs.py object/A3-16-5-23328words.txt 3 16 5 23328 19683 77217 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
