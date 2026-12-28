#!/bin/sh
# Run from the root of a writable copy. The two checks do not use the construction.
set -u
fail() { printf '%s\n' FAIL; exit 1; }
obj=object/lines.txt
v=verify-it-yourself
python3 -B "$v/check.py" 4 12 "$obj" || fail
build=$(mktemp -d ./pent-check.XXXXXXXX) || fail
trap 'rm -f "$build/incidence"; rmdir "$build"' EXIT
trap 'exit 1' HUP INT TERM
g++ -std=c++17 -O2 "$v/incidence.cpp" -o "$build/incidence" || fail
"$build/incidence" 4 12 "$obj" || fail
printf '%s\n' PASS
