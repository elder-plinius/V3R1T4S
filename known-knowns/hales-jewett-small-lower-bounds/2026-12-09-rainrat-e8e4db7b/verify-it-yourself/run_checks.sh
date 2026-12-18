#!/bin/sh
# Exhaustive check: 97-point 3-colouring in object/, no monochromatic {0,1,7}-homothet.
set -e
cd "$(dirname "$0")"
trap 'rm -f check_1d_c' EXIT
python3 check_1d.py ../object/colouring_97.txt 97 0,1,7
cc -O2 -o check_1d_c check_1d.c
./check_1d_c 97 ../object/colouring_97.txt 0,1,7
