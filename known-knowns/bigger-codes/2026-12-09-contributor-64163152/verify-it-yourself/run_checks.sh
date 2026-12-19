#!/bin/sh
set -eu
[ "$(sha256sum object/A-26-6-11-12724words.txt | cut -d " " -f 1)" = "641631525334a00fda7726254a1253bbf14630b6fd81e6c6b6585ee24edf18d7" ] || { echo FAIL; exit 1; }
python3 verify-it-yourself/check_code.py object/A-26-6-11-12724words.txt 26 6 11 12723 42017 || { echo FAIL; exit 1; }
echo PASS
