#!/bin/sh
# Run from the folder containing object/ and verify-it-yourself/.
# Arithmetic is checked before byte identity. No dependency or network access.
set -u
f=object/scheme.json
d=verify-it-yourself
if python3 -B -I "$d/unit_pairs.py" "$f" &&
   python3 -B -I "$d/exact.py" "$f" --expect 261 --below 262 &&
   python3 -B -I "$d/identity.py" "$f" &&
   python3 -B -E -s "$d/challenge.py" "$f"
then
    printf '%s\n' PASS
else
    printf '%s\n' FAIL
    exit 1
fi
