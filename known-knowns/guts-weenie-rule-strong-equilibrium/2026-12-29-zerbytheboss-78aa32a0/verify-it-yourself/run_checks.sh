#!/bin/sh
PYTHONDONTWRITEBYTECODE=1 python3 verify-it-yourself/verify_certificate.py
if [ $? -eq 0 ]; then
    echo "PASS"
    exit 0
else
    echo "FAIL"
    exit 1
fi
