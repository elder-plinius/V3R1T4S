#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -e
cd "$(dirname "$0")/.."

python3 verify-it-yourself/check.py

# Re-decide the ten cap hitters with exact cycle detection, independently of the checker above.
cc -O2 -o ./exact_t how-we-built-it/exact_t.c
./exact_t wrap 50000000 < how-we-built-it/cap_L10.txt > ./cap_out.txt
cat ./cap_out.txt
test "$(grep -c '^LOOP' ./cap_out.txt)" = "10"
test "$(grep -c '^HALT' ./cap_out.txt || true)" = "0"
test "$(grep -c '^UNRES' ./cap_out.txt || true)" = "0"
rm -f ./exact_t ./cap_out.txt

echo PASS
