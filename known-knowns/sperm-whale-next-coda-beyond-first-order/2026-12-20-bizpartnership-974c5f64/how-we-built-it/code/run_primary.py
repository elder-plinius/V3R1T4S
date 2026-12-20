"""Primary pre-registered test: does A's adjacent coda add information about B's coda at a change of speaker?"""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import whalelib as wl

data, outdir = sys.argv[1], sys.argv[2]
streams, fold = wl.load(data)
pos = wl.test_positions(streams)
real = [p["adj"] for p in pos]
probs, weights = wl.run_models(streams, fold, pos, real, models=("rep", "self", "other", "full"))
ce = {m: wl.ce_bits(probs[m]) for m in probs}
print("test positions", len(pos), "RECs", len(set(p["rec"] for p in pos)),
      "per fold", [sum(1 for p in pos if fold[p["rec"]] == f) for f in range(5)])
for m in ("rep", "self", "other", "full"):
    print("CE %-5s %.6f bits/coda" % (m, ce[m]))
pairs = [("G = self - full (A's adjacent coda beyond repertoire + B's own last)", "self", "full"),
         ("rep - other (A's adjacent coda beyond repertoire)", "rep", "other"),
         ("rep - self (B's own last coda beyond repertoire)", "rep", "self"),
         ("other - full (B's own last coda beyond repertoire + A's coda)", "other", "full")]
res = {"ce": ce, "n": len(pos)}
for label, a, b in pairs:
    lo, hi = wl.paired_bootstrap(pos, probs[a], probs[b])
    d = ce[a] - ce[b]
    print("%s: %.6f  95%% CI [%.6f, %.6f]" % (label, d, lo, hi))
    res[a + "-" + b] = [d, lo, hi]
for (m, f), w in sorted(weights.items()):
    print("weights %-5s fold %d %s" % (m, f, ["%.4f" % x for x in w]))
os.makedirs(outdir, exist_ok=True)
with open(os.path.join(outdir, "per_position_probs.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["rec", "t", "fold", "overlap", "p_rep", "p_self", "p_other", "p_full"])
    for i, p in enumerate(pos):
        w.writerow([p["rec"], p["t"], fold[p["rec"]], int(p["overlap"])] +
                   ["%.12g" % probs[m][i] for m in ("rep", "self", "other", "full")])
json.dump(res, open(os.path.join(outdir, "primary_result.json"), "w"), indent=1)
