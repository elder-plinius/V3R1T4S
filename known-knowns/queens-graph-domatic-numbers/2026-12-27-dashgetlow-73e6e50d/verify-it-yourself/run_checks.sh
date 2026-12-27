#!/bin/sh
set -u
fail() { echo FAIL; exit 1; }
python3 -B -c 'import hashlib,sys; sys.exit(hashlib.sha256(open("object/remainders.txt","rb").read()).hexdigest() != "73e6e50d00a6d8a39aa8607cc651b3edeb405136002f02e5c35995ea8ba639d5")' || fail
tmp=$(mktemp -d) || fail
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 verify-it-yourself/geometry.cpp -o "$tmp/geometry" || fail
"$tmp/geometry" > "$tmp/output" || fail
grep -Fx 'PASS no 20-team completion' "$tmp/output" >/dev/null || fail
grep -Fx 'Labelled packings 226734 distinct (prefix,forced remainder) 8' "$tmp/output" || fail
grep '^tail ' "$tmp/output" > "$tmp/tails" || fail
LC_ALL=C sort "$tmp/tails" > "$tmp/sorted" || fail
cmp "$tmp/sorted" object/remainders.txt || fail
echo PASS
