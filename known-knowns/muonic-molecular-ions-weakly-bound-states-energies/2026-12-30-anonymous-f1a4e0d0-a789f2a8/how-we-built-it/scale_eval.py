#!/usr/bin/env python3
"""Scale spec by factor, generate basis, and compute v_second + v_first with engine2.
Usage: scale_eval.py spec.json factor prec nt out_prefix
"""
import copy, json, os, subprocess, sys
from decimal import Decimal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mkbasis

BAR = Decimal("-0.4819915265298649455")
spec = json.load(open(sys.argv[1]))
fac = float(sys.argv[2])
prec = int(sys.argv[3])
nt = int(sys.argv[4])
prefix = sys.argv[5]

s = copy.deepcopy(spec)
s["prec"] = prec
for b in s["boxes"]:
    b["n"] = int(round(b["n"] * fac))
rows = mkbasis.gen(s)
bpath = prefix + ".txt"
with open(bpath, "w") as f:
    f.write("L %d\nprec %d\nmasses %s\ncharges %s\nsym %d\nN %d\n" % (
        s["L"], prec, " ".join(s["masses"]),
        " ".join(map(str, s.get("charges", [1, 1, -1]))),
        s.get("sym", 0), len(rows)))
    for t, vals in rows:
        f.write("%d %s\n" % (t, " ".join("%.30f" % v for v in vals)))

here = os.path.dirname(os.path.abspath(__file__))
eng = os.path.join(here, "engine2")
env = dict(os.environ, NT=str(nt), PREC=str(prec))

print(f"Generated {bpath} N={len(rows)} prec={prec}", flush=True)
r2 = subprocess.run(["/usr/bin/time", "-l", eng, bpath, "eig", "-0.4820", "8", prefix + "_second.vec"],
                    capture_output=True, text=True, env=env)
with open(prefix + "_second.out", "w") as f:
    f.write(r2.stdout + "\n--- STDERR ---\n" + r2.stderr)
print("=== SECOND ROOT ===", flush=True)
for line in r2.stdout.splitlines():
    if "roots_below_sigma" in line or line.startswith("iter 7"):
        print(line, flush=True)
        if line.startswith("iter 7"):
            E = Decimal(line.split()[-1])
            print(f"E - BAR = {float(E - BAR):+.6e}", flush=True)
for line in r2.stderr.splitlines():
    if "real" in line or "maximum resident" in line:
        print(line, flush=True)

r1 = subprocess.run(["/usr/bin/time", "-l", eng, bpath, "eig", "-0.5232", "8", prefix + "_first.vec"],
                    capture_output=True, text=True, env=env)
with open(prefix + "_first.out", "w") as f:
    f.write(r1.stdout + "\n--- STDERR ---\n" + r1.stderr)
print("=== FIRST ROOT ===", flush=True)
for line in r1.stdout.splitlines():
    if "roots_below_sigma" in line or line.startswith("iter 7"):
        print(line, flush=True)
for line in r1.stderr.splitlines():
    if "real" in line or "maximum resident" in line:
        print(line, flush=True)
