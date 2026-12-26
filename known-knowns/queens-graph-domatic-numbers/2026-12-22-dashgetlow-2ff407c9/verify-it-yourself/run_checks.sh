#!/bin/sh
set -eu
tmp=$(mktemp -d)
trap 'rm -f "$tmp/check" && rmdir "$tmp"' EXIT
if "${CXX:-c++}" -std=c++17 -O3 verify-it-yourself/check_marks.cpp -o "$tmp/check" && "$tmp/check" < object/marks.txt; then
    echo PASS
else
    echo FAIL
    exit 1
fi
