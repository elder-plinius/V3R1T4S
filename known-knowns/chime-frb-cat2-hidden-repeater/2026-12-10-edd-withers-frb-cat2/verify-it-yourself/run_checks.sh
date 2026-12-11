#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 verify-it-yourself/verify_frb_pair.py
if [ -f SHA256SUMS ]; then
  shasum -a 256 -c SHA256SUMS >/dev/null
fi
echo "PASS"
