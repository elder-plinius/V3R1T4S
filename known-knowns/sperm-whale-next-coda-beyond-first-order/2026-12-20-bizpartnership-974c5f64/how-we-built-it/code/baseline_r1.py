"""Rebuild the bank's R1 (smoothed token bigram) as a check of streams, folds, bins and tokens."""
import math, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
import whalelib as wl

GRID = [0.01, 0.03, 0.1, 0.3, 1.0]

def bigram_counts(streams, fold, folds, tok):
    c = {}
    for rec, st in streams.items():
        if fold[rec] in folds:
            for t in range(1, len(st)):
                a, b = tok[st[t - 1]["idx"]], tok[st[t]["idx"]]
                c.setdefault(a, [0] * wl.NTOK)[b] += 1
    return c

def loss(streams, fold, folds, tok, c, a):
    s, n = 0.0, 0
    for rec, st in streams.items():
        if fold[rec] in folds:
            for t in range(2, len(st)):
                p, x = tok[st[t - 1]["idx"]], tok[st[t]["idx"]]
                row = c.get(p)
                cp = (row[x] if row else 0) + a
                tot = (sum(row) if row else 0) + a * wl.NTOK
                s -= math.log(cp / tot) / wl.LOG2
                n += 1
    return s, n

streams, fold = wl.load(sys.argv[1])
total, count, picks = 0.0, 0, []
for f in range(5):
    train = [g for g in range(5) if g != f]
    edges = wl.edges_for(streams, fold, set(train))
    tok = {c["idx"]: wl.token(c, edges) for st in streams.values() for c in st}
    best = None
    for a in GRID:
        s = 0.0
        for g in train:
            c = bigram_counts(streams, fold, set(h for h in train if h != g), tok)
            s += loss(streams, fold, {g}, tok, c, a)[0]
        if best is None or s < best[0]:
            best = (s, a)
    c = bigram_counts(streams, fold, set(train), tok)
    s, n = loss(streams, fold, {f}, tok, c, best[1])
    total += s; count += n; picks.append(best[1])
    print("fold %d edges %s alpha %s positions %d bits/coda %.6f" % (f, ["%.6f" % e for e in edges], best[1], n, s / n))
print("scored positions", count)
print("R1 pooled bits/coda %.6f" % (total / count))
