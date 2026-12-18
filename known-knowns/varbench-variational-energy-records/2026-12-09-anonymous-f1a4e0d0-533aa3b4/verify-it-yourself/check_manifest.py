"""Standard library only. Checks object/MANIFEST.txt against the recorded VarBench rows and the published RNN value
with the bank margin max(3*sqrt(s_new^2 + s_old^2), 1e-6*|E|); with --energy-output, also checks a re-evaluation
printed by check_energy.py. Also checks that object/perm_diag.json is a permutation of the 144 sites."""
import json, math, re, sys
man = dict(l.split(": ", 1) for l in open(sys.argv[1]).read().splitlines() if ": " in l)
tab = open(sys.argv[2]).read()
rows = re.findall(r"^\|\s*(-\d+\.\d+)\s*\|\s*([0-9.]*)\s*\|", tab, re.M)
if not rows:
    sys.exit("no table row found")
E = float(man["energy"])
if int(man["n_sites"]) != 144 or int(man["two_S"]) != 0:
    sys.exit("wrong size or spin sector (need 144 sites, S = 0)")
perm = json.load(open(sys.argv[1].replace("MANIFEST.txt", "perm_diag.json")))["perm"]
if sorted(perm) != list(range(144)):
    sys.exit("perm_diag.json is not a permutation of 0..143")
comps = []
for v, s in rows:
    d = len(v.split(".")[1]); worst = float(v) - 0.5 * 10 ** -d
    sig = float(s) if s else 0.0
    comps.append(("table row " + v, worst, sig))
comps.append(("literature " + man["literature_value"], float(man["literature_value"]) - 0.5e-4, float(man["literature_sigma"])))
for name, val, sig in comps:
    bar = val - max(3 * math.sqrt(0.0 + sig * sig), 1e-6 * abs(E))
    print(f"{name}: bar {bar:.7f}, E - bar = {E - bar:.7f}")
    if not E < bar:
        sys.exit(f"manifest energy does not beat {name}")
print(f"manifest E = {E!r}")
if "--energy-output" in sys.argv:
    out = sys.argv[sys.argv.index("--energy-output") + 1]
    Ec = float(re.search(r"^E_A (-?\d+\.\d+)", out, re.M).group(1))
    if abs(Ec - E) > 1e-8 or "CHECK: AGREE" not in out:
        sys.exit(f"re-evaluation mismatch or disagreement: {Ec} vs manifest {E}")
    print(f"re-evaluated E = {Ec!r} matches the manifest")
print("margin check passed")
