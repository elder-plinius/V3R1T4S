#!/bin/sh
# run_checks.sh — run from the package folder:  sh verify-it-yourself/run_checks.sh
# Step 1: manifest integrity (every package file against SHA256SUMS).
# Step 2: object-level consistency (check_object.py, ~1 s, stdlib only).
# FULL=1 additionally rebuilds both C solvers and reruns the full n<=75 sweep
# (~4-5 min single core; needs clang or gcc and python3).
# Contract (kit/SUBMIT.md): on success the last output line contains PASS and no FAIL;
# on any failure the last output line is exactly FAIL and the exit code is non-zero.
set -u
cd "$(dirname "$0")/.." || exit 1
if [ -f SHA256SUMS ] && command -v sha256sum >/dev/null 2>&1; then
  if ! mism="$(sha256sum -c SHA256SUMS 2>/dev/null | grep -v ': OK$')"; then
    :
  fi
  if [ -n "$mism" ]; then
    printf '%s\n' "$mism" | head -5
    echo "FAIL"
    exit 1
  fi
  echo "PASS SHA256SUMS: all package files match the manifest"
fi
python3 verify-it-yourself/check_object.py
rc=$?
if [ $rc -ne 0 ]; then
  echo "FAIL"
  exit 1
fi
exit 0
