#!/bin/sh
python3 -B verify-it-yourself/verify_certificate.py
if [ $? -eq 0 ]; then
    echo "PASS"
    exit 0
else
    echo "FAIL"
    exit 1
fi
