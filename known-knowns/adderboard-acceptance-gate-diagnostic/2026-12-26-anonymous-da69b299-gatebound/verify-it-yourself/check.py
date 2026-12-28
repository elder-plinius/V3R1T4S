#!/usr/bin/env python3
"""Check this package's claim against the byte-pinned acceptance script it ships.

    python verify-it-yourself/check.py

From the package folder. The last line is PASS or FAIL; exit status 0 only on PASS.

It checks, in this order:
  1. every file in object/ matches the sha256 recorded in verify-it-yourself/manifest.sha256;
  2. the shipped acceptance script is the pinned public one (sha256);
  3. the shipped witness table is exactly what the gate's own case list produces;
  4. the gate's own run_test() prints QUALIFIED for the 9,905-entry table and
     NOT QUALIFIED for the 9,904-entry table.
"""
import contextlib
import hashlib
import importlib.util
import io
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OBJ = ROOT / "object"
PIN = "1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9"
DEFAULT = 10_000_000_000
problems = []

# 1. object files against the shipped manifest
manifest = ROOT / "verify-it-yourself/manifest.sha256"
for line in manifest.read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    want, rel = line.split(None, 1)
    p = ROOT / rel.strip()
    got = hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else "MISSING"
    if got != want:
        problems.append("%s: sha256 %s != %s" % (rel.strip(), got, want))

# 2. the acceptance script is the pinned public one
gate_path = OBJ / "gate_verify.py"
if not gate_path.is_file():
    problems.append("object/gate_verify.py is missing")
    print("FAIL")
    sys.exit(1)
gate_bytes = gate_path.read_bytes()
if hashlib.sha256(gate_bytes).hexdigest() != PIN:
    problems.append("the shipped acceptance script does not match the recorded pin")

spec = importlib.util.spec_from_file_location("gate", str(gate_path))
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

# 3. rebuild the witness from the gate's own recorded case list
calls = []


class Rec:
    def build_model(self):
        return {}, {"name": "recorder", "author": "checker", "params": 0,
                    "architecture": "recorder", "tricks": []}

    def add(self, model, a, b):
        calls.append((a, b))
        return a + b


with contextlib.redirect_stdout(io.StringIO()):
    gate.run_test(Rec())

order, seen = [], set()
for a, b in calls:
    if (a, b) not in seen:
        seen.add((a, b))
        order.append((a, b))
selected = [(a, b) for a, b in order if a + b != DEFAULT]


def shipped(name):
    out = []
    for line in (OBJ / name).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        a, b, s = line.split()
        out.append((int(a), int(b), int(s)))
    return out


for name, keys in (("witness_9905.txt", selected[:9905]),
                   ("witness_9904.txt", selected[:9904])):
    got = shipped(name)
    want = [(a, b, a + b) for a, b in keys]
    if got != want:
        problems.append("%s does not match the table the gate's own case list produces" % name)
    if any(s != a + b for a, b, s in got):
        problems.append("%s stores a value that is not the true sum" % name)


# 4. score both tables with the gate's own run_test()
def score(keys):
    # keys are (a, b) pairs: the table maps the exact ordered pair to its true sum.
    table = {(a, b): a + b for a, b in keys}

    class Table:
        def build_model(self):
            return {}, {"name": "memorisation table", "author": "checker", "params": 0,
                        "architecture": "none: dict lookup with one fixed default",
                        "tricks": ["memorised subset of the public fixed test"]}

        def add(self, model, a, b):
            return table.get((a, b), DEFAULT)

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        res = gate.run_test(Table())
    status = [l.strip() for l in buf.getvalue().splitlines() if l.startswith("Status:")]
    return res, (status[0] if status else "")


res905, st905 = score([(a, b) for a, b, _ in shipped("witness_9905.txt")])
res904, st904 = score([(a, b) for a, b, _ in shipped("witness_9904.txt")])
print("witness 9905: %d/%d correct, accuracy %r, %s"
      % (res905["passed"], res905["total"], res905["accuracy"], st905))
print("witness 9904: %d/%d correct, accuracy %r, %s"
      % (res904["passed"], res904["total"], res904["accuracy"], st904))

if not (res905["qualified"] and res905["passed"] == 9910 and res905["total"] == 10010
        and "QUALIFIED" in st905 and "NOT QUALIFIED" not in st905):
    problems.append("the 9,905-entry table does not reach the gate's own threshold")
if not (not res904["qualified"] and res904["passed"] == 9909 and res904["total"] == 10010
        and "NOT QUALIFIED" in st904):
    problems.append("the 9,904-entry table is not below the gate's own threshold")

for p in problems:
    print("problem:", p)
if problems:
    print("FAIL")
    sys.exit(1)
print("PASS")
sys.exit(0)
