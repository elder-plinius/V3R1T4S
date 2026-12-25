#!/bin/sh
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
if command -v python3 >/dev/null 2>&1; then _PY=python3; else _PY=python; fi
"$_PY" - <<'MANIFEST_CHECK' || { echo FAIL; exit 1; }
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
MANIFEST_CHECK
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
A="--d 7 --n 16 --table 0.29278206 --lb 0.29277002 --best 0.2927726127172"
python3 verify-it-yourself/check_submission.py --file object/7x16_zthr.txt $A --sha256 18159966b742d9983b755987a1853996817fc01e75a77238b86fe7cb094887fc || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed must be rejected.
T=tampered_copy.tmp
awk 'NR==1{printf "%.17e\n", $1+0.05; next}{print}' object/7x16_zthr.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" $A > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
