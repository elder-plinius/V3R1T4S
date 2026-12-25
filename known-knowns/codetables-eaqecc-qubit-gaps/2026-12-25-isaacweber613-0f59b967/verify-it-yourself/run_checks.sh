#!/bin/sh
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
if command -v python3 >/dev/null 2>&1; then PY=python3; else PY=python; fi
"$PY" - <<'PY' || { echo FAIL; exit 1; }
import hashlib, pathlib, sys
for line in pathlib.Path("SHA256SUMS").read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    h, rel = line.split(None, 1)
    rel = rel.strip().lstrip("*")
    p = pathlib.Path(rel)
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != h:
        print("FAIL: SHA256 mismatch for", rel)
        sys.exit(1)
PY
if "$PY" verify-it-yourself/verify_qubit_ea.py self-test && "$PY" verify-it-yourself/verify_qubit_ea.py check object/object.json; then
  echo PASS
else
  echo FAIL
  exit 1
fi
