#!/bin/sh
set -u
fail() { echo FAIL; exit 1; }
python3 -B verify-it-yourself/literal.py 12 19 object/board.txt || fail
echo PASS
