#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
python3 verify-it-yourself/check_submission.py --file object/4x42_lfrg.txt --d 4 --n 42 \
  --table 0.62416041 --lb 0.58038100 --best 0.6241372717195669 \
  --sha256 127c638a752916abbbaa102bd1ade3ae4875d72afc7e407d4421c43f45020f1d || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed by +0.05 must be rejected.
T=$(mktemp)
LC_ALL=C awk 'NR==1{printf "%.20f\n", $1+0.05; next}{print}' object/4x42_lfrg.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" --d 4 --n 42 --table 0.62416041 --lb 0.58038100 --best 0.6241372717195669 > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
