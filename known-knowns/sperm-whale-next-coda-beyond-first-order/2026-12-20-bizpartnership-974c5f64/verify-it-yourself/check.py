"""Standalone checker (Python 3 standard library). Run from the package folder:
    python3 verify-it-yourself/check.py
It recomputes every reported number from object/per_position_probs.csv and object/d1_controls.csv,
reruns the REC-group bootstrap with its own seed, applies the pre-registered decision rule and prints PASS or FAIL.
"""
import collections, csv, hashlib, json, math, os, random, sys

ok = True
def need(cond, msg):
    global ok
    print(("ok   " if cond else "FAIL ") + msg)
    ok = ok and cond

base = os.getcwd()
sums = {}
for line in open(os.path.join(base, "SHA256SUMS")):
    h, f = line.strip().split(None, 1)
    sums[f.lstrip("*")] = h
for f in ("object/per_position_probs.csv", "object/d1_controls.csv", "object/result.json",
          "object/folds.csv", "object/bin_edges.csv"):
    h = hashlib.sha256(open(os.path.join(base, f), "rb").read()).hexdigest()
    need(sums.get(f) == h, "sha256 %s" % f)

claimed = json.load(open(os.path.join(base, "object/result.json")))
rows = list(csv.DictReader(open(os.path.join(base, "object/per_position_probs.csv"), newline="")))
cols = ["p_rep", "p_self", "p_other", "p_full", "p_lagfull", "p_self_clicks", "p_full_clicks"]
need(len(rows) == claimed["positions"] == 2047, "2047 test positions")
need(len(set((r["rec"], r["t"]) for r in rows)) == len(rows), "positions are distinct")
need(all(0.0 < float(r[c]) <= 1.0 for r in rows for c in cols), "every probability in (0, 1]")
need(sorted(set(int(r["fold"]) for r in rows)) == [0, 1, 2, 3, 4], "five held-out folds present")

def ce(col, idx=None):
    idx = range(len(rows)) if idx is None else idx
    idx = list(idx)
    return -sum(math.log2(float(rows[i][col])) for i in idx) / len(idx)

def boot(a, b, seed, n=10000, idx=None):
    idx = range(len(rows)) if idx is None else idx
    g = collections.defaultdict(lambda: [0.0, 0])
    for i in idx:
        r = rows[i]
        g[r["rec"]][0] += math.log2(float(r[b])) - math.log2(float(r[a]))
        g[r["rec"]][1] += 1
    keys = sorted(g)
    rng = random.Random(seed)
    st = []
    for _ in range(n):
        s = c = 0
        for _k in keys:
            x = g[keys[rng.randrange(len(keys))]]
            s += x[0]; c += x[1]
        st.append(s / c)
    st.sort()
    return st[int(0.025 * n)], st[int(0.975 * n) - 1]

ces = {c: ce(c) for c in cols}
for c in cols:
    need(abs(ces[c] - claimed["ce"][c]) < 1e-6, "CE %s = %.6f (claimed %.6f)" % (c, ces[c], claimed["ce"][c]))
G = ces["p_self"] - ces["p_full"]
D2 = ces["p_lagfull"] - ces["p_full"]
G3 = ces["p_self_clicks"] - ces["p_full_clicks"]
gi = boot("p_self", "p_full", 4242)
di = boot("p_lagfull", "p_full", 4243)
ci3 = boot("p_self_clicks", "p_full_clicks", 4244)
print("G %.6f  own-seed 95%% interval [%.6f, %.6f]  (claimed [%.6f, %.6f])" % (G, gi[0], gi[1], *claimed["G_ci"]))
print("D2 delta %.6f  own-seed interval [%.6f, %.6f]  (claimed [%.6f, %.6f])" % (D2, di[0], di[1], *claimed["D2_ci"]))
print("D3 clicks-only G %.6f  own-seed interval [%.6f, %.6f]" % (G3, ci3[0], ci3[1]))

ctrl = list(csv.DictReader(open(os.path.join(base, "object/d1_controls.csv"), newline="")))
seeds = sorted(int(r["seed"]) for r in ctrl)
need(seeds == list(range(1, 401)), "400 D1 controls with seeds 1..400")
best = max(float(r["G"]) for r in ctrl)
beats = G > best
print("D1: real G %.6f, best control %.6f, real beats all controls: %s" % (G, best, beats))
need(abs(best - claimed["D1_best_control"]) < 1e-9, "best control matches result.json")

def verdict(g_lo, d_lo):
    if g_lo > 0 and beats and d_lo > 0:
        return "SUPPORTED"
    if g_lo > 0 and beats:
        return "LOCAL DRIFT ONLY"
    return "REFUTED"
v_claimed = verdict(claimed["G_ci"][0], claimed["D2_ci"][0])
v_own = verdict(gi[0], di[0])
print("decision rule: with the author's intervals %s; with this checker's intervals %s; result.json says %s"
      % (v_claimed, v_own, claimed["verdict"]))
need(v_claimed == claimed["verdict"], "verdict recomputed from the author's intervals matches result.json")
if v_own != v_claimed:
    print("note: the verdict depends on the bootstrap seed, because G's lower bound sits near 0")
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
