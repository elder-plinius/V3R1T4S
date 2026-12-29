#!/bin/sh
set -eu
python3 -B verify-it-yourself/check.py object/square-hit.json
python3 -B verify-it-yourself/edges.py object/square-hit.json
