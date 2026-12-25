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

"$_PY" - <<'CERT_HEADERS' || { echo FAIL; exit 1; }
import json, pathlib, sys
expected = [
    ("object/cert_188_1_62_sh.json", (188, 1, 62)),
    ("object/cert_188_1_63_sh.json", (188, 1, 63)),
]
for rel, want in expected:
    data = json.loads(pathlib.Path(rel).read_text(encoding='utf-8'))
    got = (int(data.get('n', -1)), int(data.get('k', -1)), int(data.get('d', -1)))
    if got != want or data.get('shadow') is not True:
        print('FAIL: certificate header mismatch for', rel, got, 'expected', want, 'shadow', data.get('shadow'))
        sys.exit(1)
CERT_HEADERS
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (Python 3, standard library only)
ok=1
for f in object/cert_188_1_62_sh.json object/cert_188_1_63_sh.json; do
  python3 -I verify-it-yourself/check_cert.py "$f" || ok=0
  python3 -I verify-it-yourself/check2_recurrence.py "$f" || ok=0
done
if [ $ok = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
