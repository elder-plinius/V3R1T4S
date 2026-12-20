"""Merge D1 controls, recompute pre-registered intervals from the object CSV, apply the decision rule."""
import csv, json, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import whalelib as wl

objdir, parts, run_dir = sys.argv[1], sys.argv[2:4], sys.argv[4]
rows = list(csv.DictReader(open(os.path.join(objdir, "per_position_probs.csv"), newline="")))
pos = [{"rec": r["rec"]} for r in rows]
col = lambda c: [float(r[c]) for r in rows]
cols = ["p_rep", "p_self", "p_other", "p_full", "p_lagfull", "p_self_clicks", "p_full_clicks"]
ce = {c: wl.ce_bits(col(c)) for c in cols}
G = ce["p_self"] - ce["p_full"]
gci = wl.paired_bootstrap(pos, col("p_self"), col("p_full"))
d2 = ce["p_lagfull"] - ce["p_full"]
dci = wl.paired_bootstrap(pos, col("p_lagfull"), col("p_full"))
g3 = ce["p_self_clicks"] - ce["p_full_clicks"]
g3ci = wl.paired_bootstrap(pos, col("p_self_clicks"), col("p_full_clicks"))
ctrl = {}
for p in parts:
    for l in open(p):
        if l.strip():
            d = json.loads(l)
            ctrl[d["seed"]] = d
assert sorted(ctrl) == list(range(1, 401)), "missing controls"
best = max(d["G"] for d in ctrl.values())
kept = max(d["kept"] for d in ctrl.values())
beats = G > best
if gci[0] > 0 and beats and dci[0] > 0:
    verdict = "SUPPORTED"
elif gci[0] > 0 and beats:
    verdict = "LOCAL DRIFT ONLY"
else:
    verdict = "REFUTED"
with open(os.path.join(objdir, "d1_controls.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["seed", "G", "kept_adjacent"])
    for s in range(1, 401):
        w.writerow([s, "%.12g" % ctrl[s]["G"], ctrl[s]["kept"]])
best = max(float("%.12g" % d["G"]) for d in ctrl.values())
res = {"positions": len(rows), "ce": {c: round(ce[c], 9) for c in cols}, "G": G, "G_ci": list(gci),
       "D2": d2, "D2_ci": list(dci), "G3": g3, "G3_ci": list(g3ci), "D1_controls": 400,
       "D1_best_control": best, "D1_real_beats_all": beats, "verdict": verdict}
json.dump(res, open(os.path.join(objdir, "result.json"), "w"), indent=1)
srt = sorted(d["G"] for d in ctrl.values())
with open(os.path.join(run_dir, "null_test.md"), "w") as fh:
    fh.write("# D1 within-recording null (pre-registered in PREREG.md)\n\n")
    fh.write("controls: 400\nbest_control: %.6f\nreal: %.6f\nreal_beats_all_controls: %s\n"
             % (best, G, "yes" if beats else "no"))
    fh.write("command: python3 attempts/statistician/code/null_d1.py data/sperm-whale-dialogues.csv 1 400 d1.jsonl\n\n")
    fh.write("Statistic per control: CE(M_self) - CE(M_full) with A's adjacent coda replaced (seed = control id).\n")
    fh.write("Control quantiles: median %.6f, 95th %.6f, 99th %.6f, max %.6f. Positions where no replacement "
             "existed and the adjacent coda was kept: at most %d per control.\n"
             % (srt[199], srt[379], srt[395], srt[-1], kept))
for k, v in res.items():
    print(k, v)
