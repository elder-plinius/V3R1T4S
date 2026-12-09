#!/bin/sh
set -eu
[ "$(sha256sum object/A-27-6-9-8326words.txt | cut -d ' ' -f 1)" = "8e827c7d9deafb0c9e90e5227ca654a0a2c5373c3d803a858a1d9a8a96631b5e" ] || { echo FAIL; exit 1; }
python3 verify-it-yourself/check_code.py object/A-27-6-9-8326words.txt 27 6 9 8325 23673 || { echo FAIL; exit 1; }
echo PASS
