#!/bin/sh
set -eu
[ "$(sha256sum object/A-25-4-6-7954words.txt | cut -d " " -f 1)" = "14236bae699d4ee3dc860f9a96cdfe54b3e439aad054360d849486e91efb32ef" ] || { echo FAIL; exit 1; }
python3 verify-it-yourself/check_code.py object/A-25-4-6-7954words.txt 25 4 6 7951 8379 || { echo FAIL; exit 1; }
echo PASS
