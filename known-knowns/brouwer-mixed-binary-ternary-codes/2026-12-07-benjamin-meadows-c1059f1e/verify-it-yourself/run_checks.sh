#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_mixed.py object/N-4-10-7-89words.txt 4 10 7 89 86 224 c1059f1e64583aa60391bd93af0a339cb085d88ffce4c6f22dbdbb894508fac2 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs_mixed.py object/N-4-10-7-89words.txt 4 10 7 89 86 224 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
