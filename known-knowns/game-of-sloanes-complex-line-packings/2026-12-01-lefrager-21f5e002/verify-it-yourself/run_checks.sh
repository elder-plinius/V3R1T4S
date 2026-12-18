#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
python3 verify-it-yourself/check_submission.py --file object/4x25_lfrg.txt --d 4 --n 25 \
  --table 0.56649311 --lb 0.53452248 --best 0.5664651690935697 \
  --sha256 21f5e002da2286aedfa3e9c0afe23730e13d58b19800069732da6777aec39026 || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed by +0.05 must be rejected.
T=$(mktemp)
LC_ALL=C awk 'NR==1{printf "%.20f\n", $1+0.05; next}{print}' object/4x25_lfrg.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" --d 4 --n 25 --table 0.56649311 --lb 0.53452248 --best 0.5664651690935697 > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
