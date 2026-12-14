#!/bin/sh
# Test of the last stage alone: rr seed 4, 9751 rounds, from the original 12717-word run output.
# Run from the package folder: sh ../segB.sh ORIGINAL_12717_FILE
set -u
H=how-we-built-it
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
cp "$1" "$T/in-12717.txt"
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
c++ -O2 $ARCH -std=c++17 -o "$T/rr" $H/rr.cpp || { echo "compile failed"; echo FAIL; exit 1; }
( cd "$T" && ./rr 26 6 11 in-12717.txt rr2-out.txt --seed 4 --rounds 9751 --iters 20000 --no-fill )
times
if cmp -s object/A-26-6-11-12726words.txt "$T/rr2-out.txt"; then echo "equals the object, byte for byte"; echo PASS; else echo FAIL; cp "$T/rr2-out.txt" ../segB-out.txt; fi
