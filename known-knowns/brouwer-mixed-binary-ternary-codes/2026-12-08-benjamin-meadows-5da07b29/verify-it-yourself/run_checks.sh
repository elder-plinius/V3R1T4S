#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_mixed.py object/N-9-4-4-576words.txt 9 4 4 576 573 768 5da07b29bb7ef9a34999c9d3b635f0a03474332c4636cf2602b39bb348e9a752 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs_mixed.py object/N-9-4-4-576words.txt 9 4 4 576 573 768 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
