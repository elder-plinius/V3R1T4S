#!/bin/sh
set -eu

# Run the standalone Bellman certificate and exact DP verification suite (n = 2..16)
PYTHONDONTWRITEBYTECODE=1 python3 verify-it-yourself/check_values.py
