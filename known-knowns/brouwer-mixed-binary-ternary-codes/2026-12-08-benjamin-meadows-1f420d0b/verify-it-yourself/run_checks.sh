#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_mixed.py object/N-3-10-5-767words.txt 3 10 5 767 736 1519 1f420d0bde06f16f6d5838cf90d1c11b84e8aee82bb080a9cbc832241ab42d78 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs_mixed.py object/N-3-10-5-767words.txt 3 10 5 767 736 1519 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
