#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
python3 verify-it-yourself/check_submission.py --file object/4x44_new.txt --d 4 --n 44 \
  --table 0.63028266 --lb 0.58309519 \
  --sha256 01ebde4c310c06e26e5eeeafb3e8f598e6c62c705b331facf6c6d71629ac268c || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed by +0.05 must be rejected.
T=$(mktemp)
LC_ALL=C awk 'NR==1{printf "%.20f\n", $1+0.05; next}{print}' object/4x44_new.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
