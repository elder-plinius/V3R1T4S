#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-25-6-11-8847words.txt 25 6 11 8847 8817 24630 d30b572451758c05d994f3fe980ba3b53961fc22e23f0a85c7e82020defa77f0 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-25-6-11-8847words.txt 25 6 11 8847 8817 24630 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
