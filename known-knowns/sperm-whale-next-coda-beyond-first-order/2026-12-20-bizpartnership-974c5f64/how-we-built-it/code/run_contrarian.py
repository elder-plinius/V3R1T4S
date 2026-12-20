"""Contrarian checks D2-D5 from PREREG.md, plus one labelled exploratory descriptive."""
import collections, math, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
import whalelib as wl

data = sys.argv[1]
streams, fold = wl.load(data)
pos = wl.test_positions(streams)
real = [p["adj"] for p in pos]
pr, _ = wl.run_models(streams, fold, pos, real, models=("self", "full", "lagfull"))
G = wl.ce_bits(pr["self"]) - wl.ce_bits(pr["full"])
print("positions", len(pos), "G(real) %.6f" % G)

# D2 lag control
d2 = wl.ce_bits(pr["lagfull"]) - wl.ce_bits(pr["full"])
lo, hi = wl.paired_bootstrap(pos, pr["lagfull"], pr["full"])
print("D2 Delta = CE(lagfull) - CE(full) = %.6f  95%% CI [%.6f, %.6f]  (lag missing at %d positions)"
      % (d2, lo, hi, sum(1 for p in pos if p["lag"] is None)))
g_lag = wl.ce_bits(pr["self"]) - wl.ce_bits(pr["lagfull"])
print("D2 info: CE(self) - CE(lagfull) = %.6f" % g_lag)

# D3 clicks-only tokens
pc, _ = wl.run_models(streams, fold, pos, real, models=("self", "full"), clicks_only=True)
g3 = wl.ce_bits(pc["self"]) - wl.ce_bits(pc["full"])
lo, hi = wl.paired_bootstrap(pos, pc["self"], pc["full"])
print("D3 clicks-only: CE self %.6f full %.6f  G %.6f  95%% CI [%.6f, %.6f]"
      % (wl.ce_bits(pc["self"]), wl.ce_bits(pc["full"]), g3, lo, hi))

# D4 influence
per = collections.defaultdict(float)
for i, p in enumerate(pos):
    per[p["rec"]] += (-math.log(pr["self"][i]) + math.log(pr["full"][i])) / wl.LOG2
tot = sum(per.values())
top = max(per, key=lambda r: per[r])
keep = [i for i, p in enumerate(pos) if p["rec"] != top]
g_wo = wl.ce_bits(pr["self"], keep) - wl.ce_bits(pr["full"], keep)
lo, hi = wl.paired_bootstrap(pos, pr["self"], pr["full"], idx=keep)
print("D4 most influential REC carries %.1f%% of the summed gain (%d positions); G without it %.6f  CI [%.6f, %.6f]"
      % (100 * per[top] / tot, sum(1 for p in pos if p["rec"] == top), g_wo, lo, hi))
pos_recs = sorted(per.values(), reverse=True)
print("D4 RECs with positive / negative summed gain: %d / %d" % (sum(1 for v in pos_recs if v > 0), sum(1 for v in pos_recs if v < 0)))

# D5 overlap split
for flag, name in ((True, "overlapping"), (False, "non-overlapping")):
    idx = [i for i, p in enumerate(pos) if p["overlap"] == flag]
    g5 = wl.ce_bits(pr["self"], idx) - wl.ce_bits(pr["full"], idx)
    lo, hi = wl.paired_bootstrap(pos, pr["self"], pr["full"], idx=idx)
    print("D5 %s responses: n %d  G %.6f  95%% CI [%.6f, %.6f]" % (name, len(idx), g5, lo, hi))

# Exploratory (not pre-registered): exact token echo rates with fold-0 style edges cut on all data
edges = wl.edges_for(streams, fold, set(range(5)))
tok = {c["idx"]: wl.token(c, edges) for st in streams.values() for c in st}
rng = random.Random(1)
e_adj = e_self = e_rand = 0
for p in pos:
    st = streams[p["rec"]]
    x = tok[st[p["t"]]["idx"]]
    e_adj += x == tok[st[p["adj"]]["idx"]]
    e_self += x == tok[st[p["self"]]["idx"]]
    b = st[p["t"]]["whale"]
    pool = [j for j in range(len(st)) if st[j]["whale"] != b and j != p["t"] - 1] or [p["adj"]]
    e_rand += x == tok[st[rng.choice(pool)]["idx"]]
n = len(pos)
print("EXPLORATORY echo rate: B repeats A's adjacent token %.3f, B repeats its own last token %.3f, "
      "B matches a random other-whale token of the same REC %.3f" % (e_adj / n, e_self / n, e_rand / n))
