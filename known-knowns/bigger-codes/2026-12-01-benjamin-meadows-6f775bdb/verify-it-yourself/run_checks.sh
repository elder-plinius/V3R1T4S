#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-31-10-9-234words.txt 31 10 9 234 232 822 6f775bdb817db7f45517cab36885fc91ef1a57e21349daf23793a90975fc64ca || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-31-10-9-234words.txt 31 10 9 234 232 822 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
