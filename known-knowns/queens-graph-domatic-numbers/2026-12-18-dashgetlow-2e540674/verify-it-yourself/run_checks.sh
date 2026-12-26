#!/bin/sh
set -eu
trap 'echo FAIL' 0
cmp object/board.txt claim/board.txt
python3 -B verify-it-yourself/literal.py 19 object/board.txt
python3 -B verify-it-yourself/rebuild.py object/board.txt
trap - 0
echo PASS
