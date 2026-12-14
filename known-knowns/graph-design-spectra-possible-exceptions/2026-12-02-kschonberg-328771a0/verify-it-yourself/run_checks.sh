#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
exec python3 verify-it-yourself/check_n6.py
