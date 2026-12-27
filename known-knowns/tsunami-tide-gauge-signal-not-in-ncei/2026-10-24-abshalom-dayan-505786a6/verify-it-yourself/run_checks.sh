#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (needs python3 only; no network)
# With the NCEI events pages you downloaded yourself (RUN_IT_YOURSELF.md): sh verify-it-yourself/run_checks.sh /absolute/path/to/pages
cd "$(dirname "$0")/.." || exit 1
python3 verify-it-yourself/check_p3.py "$@"
