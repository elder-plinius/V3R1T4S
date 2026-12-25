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
A="--d 16 --n 80 --table 0.23462896 --lb 0.22501758 --best 0.2346256774859"
python3 verify-it-yourself/check_submission.py --file object/16x80_zsix.txt $A --sha256 bbe8ccd326630329866c67dec739bbaebb0db37f32541df8b4049844c2a81dbf || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed must be rejected.
T=tampered_copy.tmp
awk 'NR==1{printf "%.17e\n", $1+0.05; next}{print}' object/16x80_zsix.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" $A > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
