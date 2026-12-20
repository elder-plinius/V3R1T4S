"""Write every per-position probability the report uses into one CSV (the package object)."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import whalelib as wl

data, out_csv, folds_csv, edges_csv = sys.argv[1:5]
streams, fold = wl.load(data)
pos = wl.test_positions(streams)
real = [p["adj"] for p in pos]
pr, _ = wl.run_models(streams, fold, pos, real, models=("rep", "self", "other", "full", "lagfull"))
pc, _ = wl.run_models(streams, fold, pos, real, models=("self", "full"), clicks_only=True)
with open(out_csv, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["rec", "t", "fold", "overlap", "lag_missing", "p_rep", "p_self", "p_other", "p_full", "p_lagfull",
                "p_self_clicks", "p_full_clicks"])
    for i, p in enumerate(pos):
        w.writerow([p["rec"], p["t"], fold[p["rec"]], int(p["overlap"]), int(p["lag"] is None)] +
                   ["%.12g" % x for x in (pr["rep"][i], pr["self"][i], pr["other"][i], pr["full"][i],
                                          pr["lagfull"][i], pc["self"][i], pc["full"][i])])
with open(folds_csv, "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["rec", "fold"])
    for rec in sorted(fold): w.writerow([rec, fold[rec]])
with open(edges_csv, "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["held_out_fold", "edge1", "edge2", "edge3", "edge4"])
    for f in range(5):
        w.writerow([f] + ["%.10g" % e for e in wl.edges_for(streams, fold, set(g for g in range(5) if g != f))])
print("positions", len(pos))
for m in ("rep", "self", "other", "full", "lagfull"):
    print("CE %s %.6f" % (m, wl.ce_bits(pr[m])))
print("CE self_clicks %.6f full_clicks %.6f" % (wl.ce_bits(pc["self"]), wl.ce_bits(pc["full"])))
