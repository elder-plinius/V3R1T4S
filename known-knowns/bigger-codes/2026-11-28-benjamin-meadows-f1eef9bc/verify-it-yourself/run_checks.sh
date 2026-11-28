#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-28-4-6-15985words.txt 28 4 6 15985 15288 16380 f1eef9bc0ac1fbd84cbe49a5821fb9091430be5dcddd0a7deb8ca56991a83fd9 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-28-4-6-15985words.txt 28 4 6 15985 15288 16380 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
