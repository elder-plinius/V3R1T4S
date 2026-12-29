#!/bin/sh
# Package self-check. Read-only: never writes to the package.
# 1) every file matches SHA256SUMS; 2) the from-definition checker passes.
set -u
cd "$(dirname "$0")/.."

if ! sha256sum --quiet -c SHA256SUMS; then
    echo "FAIL"
    exit 1
fi

PY=$(command -v python3 || command -v python)
if [ -z "$PY" ]; then
    echo "FAIL"
    exit 1
fi

if ! "$PY" verify-it-yourself/check_from_definition.py; then
    echo "FAIL"
    exit 1
fi

echo "ALL CHECKS PASS"
