#!/bin/sh
set -eu
tmp=$(mktemp -d)
trap 'rm -f "$tmp/verify" "$tmp/rebuilt.txt"; rmdir "$tmp"' EXIT
if cc -std=c11 -O2 verify-it-yourself/coverage.c -o "$tmp/verify" &&
   "$tmp/verify" < object/array.txt &&
   (cd how-we-built-it && python3 -B rebuild.py) > "$tmp/rebuilt.txt" &&
   cmp object/array.txt "$tmp/rebuilt.txt" &&
   python3 -B -c 'import hashlib,sys;sys.exit(hashlib.sha256(open("object/array.txt","rb").read()).hexdigest() != "16ce24ff880ee9fa22608a144b45fc0ed4f4325b95602a65e6df5ae130cb9f52")'
then
    echo PASS
else
    echo FAIL
    exit 1
fi
