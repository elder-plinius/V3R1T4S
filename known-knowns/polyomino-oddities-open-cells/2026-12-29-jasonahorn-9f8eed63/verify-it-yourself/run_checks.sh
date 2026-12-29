#!/bin/sh
set -eu
file=object/tiling.json
mask='#./##/#./##/.#'
if python3 -B verify-it-yourself/check.py "$mask" "$file" &&
   python3 -B verify-it-yourself/raster.py "$mask" "$file" &&
   python3 -B -c 'from hashlib import sha256; from pathlib import Path; import sys
h = sha256(Path(sys.argv[1]).read_bytes()).hexdigest()
print("object sha256:", h)
sys.exit(0 if h == "9f8eed63b112d64ce187244ce79ff159f0a8c1bf7fd0ccb1fa5e8d281793c01a" else 1)' "$file"
then
   printf '%s\n' PASS
else
   printf '%s\n' FAIL
   exit 1
fi
