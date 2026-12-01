#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
python3 verify-it-yourself/check_submission.py --file object/4x45_lfrg.txt --d 4 --n 45 \
  --table 0.63206547 --lb 0.58434871 --best 0.6320647294098053 \
  --sha256 fe54f32bb63254691c4f53266e923d3b88607cdddba38d8aff45ac9b1268535a || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed by +0.05 must be rejected.
T=$(mktemp)
LC_ALL=C awk 'NR==1{printf "%.20f\n", $1+0.05; next}{print}' object/4x45_lfrg.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" --d 4 --n 45 --table 0.63206547 --lb 0.58434871 --best 0.6320647294098053 > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
