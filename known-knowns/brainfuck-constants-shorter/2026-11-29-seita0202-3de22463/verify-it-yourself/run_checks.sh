#!/bin/sh
# Verification for: Brainfuck constant 90 in 18 instructions (strict 8-bit non-wrapping).
# Run from the package folder:  sh verify-it-yourself/run_checks.sh
# The last output line is exactly PASS on success (exit 0) and exactly FAIL on any failure (exit 1).
set -u
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
ok=1

echo "== 1. object byte-exactness and alphabet"
python3 - <<'PY' || ok=0
p = open("object/program.bf", "rb").read()
print("bytes:", len(p))
if len(p) != 18:
    print("FAIL: object is not 18 bytes")
    raise SystemExit(1)
if any(chr(c) not in "+-<>[]" for c in p):
    print("FAIL: object contains non-Brainfuck bytes")
    raise SystemExit(1)
print("alphabet: valid (+-<>[] only, 18 instructions)")
PY

echo "== 2. interpreter check + agreement with object/expected.txt and object/metadata.json"
python3 - <<'PY' || ok=0
import json, re, subprocess, sys

exp = open("object/expected.txt", encoding="utf-8").read()
m = re.search(r"^expected:\s*(.+)$", exp, re.M)
if not m:
    print("FAIL: expected.txt has no 'expected:' line")
    sys.exit(1)
fields = dict(kv.split("=", 1) for kv in m.group(1).split())

meta = json.load(open("object/metadata.json", encoding="utf-8"))
prog_text = open("object/program.bf", encoding="utf-8").read()
if meta.get("program") != prog_text:
    print("FAIL: metadata.json program does not match object/program.bf")
    sys.exit(1)

header_checks = [
    (r"^program:\s*(\S+)\s*$", prog_text, "program"),
    (r"^instruction count:\s*(\d+)\s*$", str(meta.get("length")), "instruction count"),
    (r"^target constant n:\s*(\d+)\s*$", str(meta.get("n")), "target constant n"),
    (r"^category:.*strict 8-bit:.*0\.\.255", None, "category 8-bit bounds"),
    (r"^final pointer cell must equal (\d+) exactly\s*$", str(meta.get("n")), "final pointer value"),
    (r"^pointer must never go below cell (\d+)\s*$", "0", "min pointer bound"),
]
for pat, want, desc in header_checks:
    hm = re.search(pat, exp, re.M)
    if not hm:
        print(f"FAIL: expected.txt {desc} line missing or altered")
        sys.exit(1)
    if want is not None and hm.group(1) != want:
        print(f"FAIL: expected.txt {desc} says {hm.group(1)}, expected {want}")
        sys.exit(1)

if fields.get("HALTED") != "1" or fields.get("OK") != "1":
    print("FAIL: expected.txt HALTED/OK flags not equal to 1")
    sys.exit(1)

target_n = fields.get("VALUE", "")
if not target_n.isdigit() or int(target_n) != meta.get("n"):
    print("FAIL: expected.txt VALUE disagrees with metadata.json n")
    sys.exit(1)

r = subprocess.run(
    [sys.executable, "verify-it-yourself/checker.py", "object/program.bf", target_n],
    capture_output=True, text=True,
)
print(r.stdout.strip())
if r.returncode != 0 or not r.stdout.startswith("PASS"):
    print("detail: checker rejected the object")
    sys.exit(1)

got = dict(re.findall(r"(\w+)=(\d+)", r.stdout))
checks = (
    ("LEN", "len", "length"),
    ("VALUE", "value", "n"),
    ("STEPS", "steps", "steps"),
    ("PTR", "ptr", "final_ptr"),
    ("MINCELL", "mincell", "min_cell_value"),
    ("MAXCELL", "maxcell", "max_cell_value"),
)
for ek, gk, mk in checks:
    if fields.get(ek) != got.get(gk):
        print(f"detail: expected.txt says {ek}={fields.get(ek)} but checker gave {got.get(gk)}")
        sys.exit(1)
    if str(meta.get(mk)) != got.get(gk):
        print(f"detail: metadata.json says {mk}={meta.get(mk)} but checker gave {got.get(gk)}")
        sys.exit(1)

for ek, gk in (("MINPTR", "minptr"), ("MAXPTR", "maxptr")):
    if fields.get(ek) != got.get(gk):
        print(f"detail: expected.txt says {ek}={fields.get(ek)} but checker gave {got.get(gk)}")
        sys.exit(1)

if int(got["maxptr"]) - int(got["minptr"]) + 1 != meta.get("cells_used"):
    print("detail: metadata.json cells_used disagrees with checker pointer span")
    sys.exit(1)

print("checker output matches expected.txt and metadata.json on all fields")
PY

echo "== 3. corruption self-test (the checker must reject a mutated object)"
python3 - <<'PY' || ok=0
import os, shutil, subprocess, sys, tempfile

prog = open(os.path.join("object", "program.bf"), "rb").read()
bad = bytearray(prog)
bad[0] = ord("<") if bad[0] != ord("<") else ord("-")
d = tempfile.mkdtemp()
try:
    p = os.path.join(d, "bad.bf")
    open(p, "wb").write(bytes(bad))
    r = subprocess.run(
        [sys.executable, os.path.join("verify-it-yourself", "checker.py"), p, "90"],
        capture_output=True, text=True,
    )
    out = (r.stdout + r.stderr).strip()
    print("corrupted object ->", out.splitlines()[0] if out else "(no output)")
    if r.returncode == 0:
        print("detail: checker accepted a corrupted object")
        sys.exit(1)
    print("corruption correctly rejected")
finally:
    shutil.rmtree(d, ignore_errors=True)
PY

if [ "$ok" = 1 ]; then
  echo "PASS"
  exit 0
else
  echo "FAIL"
  exit 1
fi
