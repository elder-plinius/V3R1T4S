#!/bin/sh
set -eu
if ! python3 -B verify-it-yourself/mixed.py object/mixed8_6412.txt ae968cf7ab2a29c0fdccd438bb28553c331a801214b33ebe99d9a72c00871d35
then
    echo FAIL
    exit 1
fi
echo PASS
