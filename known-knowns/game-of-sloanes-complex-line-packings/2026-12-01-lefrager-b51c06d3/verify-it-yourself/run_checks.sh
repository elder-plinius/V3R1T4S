#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
python3 verify-it-yourself/check_submission.py --file object/7x31_lfrg.txt --d 7 --n 31 \
  --table 0.34941560 --lb 0.33806170 --best 0.3485093138521599 \
  --sha256 b51c06d3298108c944b05b6dde573fa1225d8b9ecac52e909647f3b6de9fac8f || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed by +0.05 must be rejected.
T=$(mktemp)
LC_ALL=C awk 'NR==1{printf "%.20f\n", $1+0.05; next}{print}' object/7x31_lfrg.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" --d 7 --n 31 --table 0.34941560 --lb 0.33806170 --best 0.3485093138521599 > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
