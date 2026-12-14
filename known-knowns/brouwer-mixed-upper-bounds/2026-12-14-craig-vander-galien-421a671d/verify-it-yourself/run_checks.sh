#!/bin/sh
set -eu
trap 'echo FAIL' EXIT
python3 -B - <<'PYTHON'
from pathlib import Path
import hashlib,json
meta = json.loads(Path('object/identity.json').read_text())
if meta != dict(cell='N(8,5,3)',upper=3082,sha256=hashlib.sha256(Path('object/N-8-5-3.json').read_bytes()).hexdigest()):
    raise ValueError("Inconsistent object identity")
PYTHON
python3 -B verify-it-yourself/representation.py object/N-8-5-3.json
python3 -B verify-it-yourself/obstruction.py object/N-8-5-3.json
trap - EXIT
echo PASS
