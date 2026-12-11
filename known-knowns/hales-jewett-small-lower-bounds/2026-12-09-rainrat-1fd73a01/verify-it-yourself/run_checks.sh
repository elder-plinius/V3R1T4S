#!/bin/sh
# Exhaustive check: 100-point 3-colouring in object/, no monochromatic {0,2,7}-homothet.
set -e
cd "$(dirname "$0")"
trap 'rm -f check_1d_c' EXIT
python3 check_1d.py ../object/colouring_100.txt 100 0,2,7
cc -O2 -o check_1d_c check_1d.c
./check_1d_c 100 ../object/colouring_100.txt 0,2,7
