#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 verify-it-yourself/fit_and_verify_etv.py
python3 verify-it-yourself/verify_etv.py
if [ -f SHA256SUMS ]; then
  shasum -a 256 -c SHA256SUMS >/dev/null
fi
echo "PASS"
