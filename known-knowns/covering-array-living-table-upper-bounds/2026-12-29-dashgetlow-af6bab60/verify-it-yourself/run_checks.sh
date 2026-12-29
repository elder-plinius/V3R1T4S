#!/bin/sh
if python3 -B verify-it-yourself/check.py
then
    echo PASS
else
    echo FAIL
    exit 1
fi
