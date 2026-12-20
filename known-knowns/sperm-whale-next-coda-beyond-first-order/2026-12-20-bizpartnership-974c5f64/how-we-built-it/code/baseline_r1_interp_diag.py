"""Diagnostic only (not the pre-registered recipe): R1 with numpy-default linear-interpolation quantile edges."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import whalelib as wl

def edges_interp(streams, fold, train_folds):
    d = sorted(c["dur"] for rec, st in streams.items() if fold[rec] in train_folds for c in st)
    out = []
    for q in (0.2, 0.4, 0.6, 0.8):
        h = (len(d) - 1) * q
        lo = int(h)
        out.append(d[lo] + (h - lo) * (d[min(lo + 1, len(d) - 1)] - d[lo]))
    return out

wl.edges_for = edges_interp
sys.argv = [sys.argv[0], sys.argv[1]]
exec(open(os.path.join(os.path.dirname(__file__), "baseline_r1.py")).read().split("streams, fold = wl.load")[0])
streams, fold = wl.load(sys.argv[1])
total = count = 0
for f in range(5):
    train = [g for g in range(5) if g != f]
    edges = wl.edges_for(streams, fold, set(train))
    tok = {c["idx"]: wl.token(c, edges) for st in streams.values() for c in st}
    best = None
    for a in GRID:
        s = sum(loss(streams, fold, {g}, tok, bigram_counts(streams, fold, set(h for h in train if h != g), tok), a)[0] for g in train)
        if best is None or s < best[0]:
            best = (s, a)
    s, n = loss(streams, fold, {f}, tok, bigram_counts(streams, fold, set(train), tok), best[1])
    total += s; count += n
    print("fold %d edges %s alpha %s" % (f, ["%.6f" % e for e in edges], best[1]))
print("R1 (interpolated edges, diagnostic) pooled bits/coda %.6f over %d" % (total / count, count))
