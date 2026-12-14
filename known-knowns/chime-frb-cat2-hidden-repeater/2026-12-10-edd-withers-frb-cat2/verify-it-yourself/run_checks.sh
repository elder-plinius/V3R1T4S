#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if ! python3 verify-it-yourself/verify_frb_pair.py; then
  echo "FAIL"
  exit 1
fi
if [ -f SHA256SUMS ]; then
  if ! shasum -a 256 -c SHA256SUMS >/dev/null 2>&1; then
    echo "FAIL"
    exit 1
  fi
fi
echo "PASS"
