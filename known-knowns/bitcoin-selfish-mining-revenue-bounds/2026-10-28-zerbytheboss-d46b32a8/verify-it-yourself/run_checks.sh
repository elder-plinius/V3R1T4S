#!/bin/sh
PY=python3
if ! "$PY" -c "import numpy" >/dev/null 2>&1 && [ -x /usr/bin/python3 ] && /usr/bin/python3 -c "import numpy" >/dev/null 2>&1; then
    PY=/usr/bin/python3
fi
"$PY" verify-it-yourself/verify_certificate.py
if [ $? -eq 0 ]; then
    echo "PASS"
    exit 0
else
    echo "FAIL"
    exit 1
fi
