#!/bin/sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if python3 verify-it-yourself/compact.py decode object/blocks.txt 7a9f300d9e033e630221b825e696b509a2d408c74e0c56e8c6142f841420e7d3 > "$tmp/rows.txt" &&
   g++ -O3 -std=c++17 -UNDEBUG verify-it-yourself/verify.cpp -o "$tmp/check" &&
   "$tmp/check" 79 35570 37577 "$tmp/rows.txt"
then
    echo PASS
else
    echo FAIL
    exit 1
fi
