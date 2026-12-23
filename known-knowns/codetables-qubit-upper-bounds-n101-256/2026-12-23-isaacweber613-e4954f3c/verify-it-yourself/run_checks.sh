#!/bin/sh
# Run from the claim or package folder: sh verify-it-yourself/run_checks.sh
ok=1
for f in object/cert_102_4_34_sh.json object/cert_102_4_35_sh.json; do
  python3 -I verify-it-yourself/qubit_check.py "$f" || ok=0
  python3 -I verify-it-yourself/check_cert.py "$f" || ok=0
  python3 -I verify-it-yourself/check2_recurrence.py "$f" || ok=0
done
python3 -I verify-it-yourself/propagation_check.py || ok=0
if [ $ok = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
