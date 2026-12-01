#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
python3 verify-it-yourself/check_submission.py --file object/6x45_lfrg.txt --d 6 --n 45 \
  --table 0.45132430 --lb 0.41931393 --best 0.4503506341028972 \
  --sha256 95fb96caeb236dba5f8467615c4ffeea7653da36bbf26ecb945e5a34c7544eca || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed by +0.05 must be rejected.
T=$(mktemp)
LC_ALL=C awk 'NR==1{printf "%.20f\n", $1+0.05; next}{print}' object/6x45_lfrg.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" --d 6 --n 45 --table 0.45132430 --lb 0.41931393 --best 0.4503506341028972 > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
