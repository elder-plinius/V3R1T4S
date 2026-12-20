#!/bin/sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if python3 verify-it-yourself/compact.py decode object/blocks.txt 1abd99bdfc3c65986366b839e2564b7af8bfddb130aac1efd3a8eba1c36ad045 > "$tmp/rows.txt" &&
   g++ -O3 -std=c++17 -UNDEBUG verify-it-yourself/verify.cpp -o "$tmp/check" &&
   "$tmp/check" 80 36690 41691 "$tmp/rows.txt"
then
    echo PASS
else
    echo FAIL
    exit 1
fi
