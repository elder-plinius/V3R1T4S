#!/bin/sh
set -eu
root=$PWD
tmp=$(mktemp -d)
trap 'rm -f "$tmp/check" "$tmp/scan" "$tmp/rebuilt.txt" "$tmp/claim/words.txt" "$tmp/claim/array.txt"; rmdir "$tmp/claim" "$tmp"' EXIT
mkdir "$tmp/claim"
if cc -std=c11 -O3 verify-it-yourself/independent.c -o "$tmp/check" &&
   "$tmp/check" object/array.txt > "$tmp/scan" &&
   tail -1 "$tmp/scan" &&
   python3 -B how-we-built-it/design.py rebuild "$tmp/rebuilt.txt" how-we-built-it/words.txt >/dev/null &&
   cmp "$tmp/rebuilt.txt" object/array.txt &&
   cp object/array.txt how-we-built-it/words.txt "$tmp/claim/" &&
   (cd "$tmp" && python3 -B "$root/verify-it-yourself/derive.py") &&
   python3 -B -c 'import sys,hashlib;sys.exit(hashlib.sha256(open("object/array.txt","rb").read()).hexdigest()!="a3ebaf7073c4adf36a8a4bc18b2c4f24fda1a4590edb403d1bca0fc589ffe7f7")'
then
    echo PASS
else
    echo FAIL
    exit 1
fi
