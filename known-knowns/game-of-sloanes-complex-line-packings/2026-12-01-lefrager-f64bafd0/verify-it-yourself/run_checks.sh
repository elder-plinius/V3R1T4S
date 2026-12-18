#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
python3 verify-it-yourself/check_submission.py --file object/5x38_lfrg.txt --d 5 --n 38 \
  --table 0.49998890 --lb 0.48199920 --best 0.4999808158274404 \
  --sha256 f64bafd03942c26eb8c685268c6bcc5150bd27bedc7d47301f88b0759040e27e || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed by +0.05 must be rejected.
T=$(mktemp)
LC_ALL=C awk 'NR==1{printf "%.20f\n", $1+0.05; next}{print}' object/5x38_lfrg.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" --d 5 --n 38 --table 0.49998890 --lb 0.48199920 --best 0.4999808158274404 > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
