#!/bin/sh
set -eu
[ "$(sha256sum object/A-24-4-5-1932words.txt | cut -d " " -f 1)" = "83efec37b04324d4cf091f8a6732bbe139aef92a2bcd7ec929e92cde93f4aed2" ] || { echo FAIL; exit 1; }
python3 verify-it-yourself/check_code.py object/A-24-4-5-1932words.txt 24 4 5 1930 2011 || { echo FAIL; exit 1; }
echo PASS
