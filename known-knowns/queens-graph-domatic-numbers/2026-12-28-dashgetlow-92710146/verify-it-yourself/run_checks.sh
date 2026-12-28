#!/bin/sh
set -u
if python3 -B verify-it-yourself/check.py object/board.txt; then
 echo PASS
else
 echo FAIL
 exit 1
fi
