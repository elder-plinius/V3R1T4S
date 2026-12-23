#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
ok=1
for f in object/cert_206_1_68_sh.json object/cert_206_1_69_sh.json; do
  python3 -I verify-it-yourself/check_cert.py "$f" || ok=0
  python3 -I verify-it-yourself/check2_recurrence.py "$f" || ok=0
done
if [ $ok = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
