#!/bin/sh
# Run from criterion-files with the staged tools on their native platform.
set -eu
clang++ -std=c++17 -O3 -fmodules-cache-path=.modules census.cpp -o census
./census > teams.txt 2> census.log
python3 -B check.py > check.log
for pair in A/shade B/holes; do
  side=${pair%/*}
  form=${pair#*/}
  root=../../claim/proof/$side
  cnf=$root/${form}22.cnf
  ../../claim/tools/drat-trim "$cnf" "$root/$side-${form}22-cert.drat" > "$side.log"
  code=0
  ../../claim/tools/cadical -q "$cnf" "$side.drat" > "$side.out" || code=$?
  test "$code" -eq 20
  ../../claim/tools/drat-trim "$cnf" "$side.drat" > "$side-fresh.log"
  grep -q 's VERIFIED' "$side.log"
  grep -q 's VERIFIED' "$side-fresh.log"
done
cat census.log check.log A.out B.out
