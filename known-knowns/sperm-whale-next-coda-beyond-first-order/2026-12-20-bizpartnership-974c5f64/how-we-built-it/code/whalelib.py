"""Shared, standard-library-only code for the cross-speaker coda test.

Streams, folds, bins and tokens follow the bank entry sperm-whale-next-coda-beyond-first-order.
Nothing here reads a field of the coda being predicted except to define the test set and the target token.
"""
import bisect
import collections
import csv
import math
import random

NTOK = 50          # min(nClicks,10) in 1..10 times 5 duration bins
LOG2 = math.log(2.0)


def load(path):
    with open(path, newline="") as fh:
        rows = list(csv.DictReader(fh))
    codas = []
    for i, r in enumerate(rows):
        codas.append({"idx": i, "rec": r["REC"], "n": int(r["nClicks"]), "dur": float(r["Duration"]),
                      "whale": r["Whale"].strip(), "ts": float(r["TsTo"])})
    streams = collections.OrderedDict()
    for c in codas:
        streams.setdefault(c["rec"], []).append(c)
    for rec in streams:
        streams[rec].sort(key=lambda c: (c["ts"], c["idx"]))   # ties stay in file order
    recs = sorted(streams)
    fold = {rec: i % 5 for i, rec in enumerate(recs)}
    return streams, fold


def edges_for(streams, fold, train_folds):
    d = sorted(c["dur"] for rec, st in streams.items() if fold[rec] in train_folds for c in st)
    n = len(d)
    return [d[(k * n) // 5] for k in (1, 2, 3, 4)]


def token(c, edges, clicks_only=False):
    k = min(c["n"], 10)
    if clicks_only:
        return (k - 1) * 5
    return (k - 1) * 5 + bisect.bisect_right(edges, c["dur"])


def test_positions(streams):
    """Scored codas (>= 2 earlier codas) that follow a different whale and whose whale called earlier."""
    out = []
    for rec in sorted(streams):
        st = streams[rec]
        for t in range(2, len(st)):
            b = st[t]["whale"]
            if b == st[t - 1]["whale"]:
                continue
            own = [j for j in range(t) if st[j]["whale"] == b]
            if not own:
                continue
            lag = [j for j in range(t - 1) if st[j]["whale"] != b]
            out.append({"rec": rec, "t": t, "self": own[-1], "adj": t - 1,
                        "lag": lag[-1] if lag else None,
                        "overlap": (st[t]["ts"] - st[t - 1]["ts"]) < st[t - 1]["dur"]})
    return out


def control_other(streams, positions, seed):
    """D1: replace the adjacent coda by a random coda of the same stream from a whale other than B."""
    rng = random.Random(seed)
    out, kept = [], 0
    for p in positions:
        st = streams[p["rec"]]
        t = p["t"]
        b = st[t]["whale"]
        pool = [j for j in range(len(st)) if st[j]["whale"] != b and j != t - 1]
        if not pool:
            pool = [j for j in range(len(st)) if j not in (t - 1, t)]
        if not pool:
            out.append(t - 1)
            kept += 1
        else:
            out.append(rng.choice(pool))
    return out, kept


def unigram(streams, fold, folds, tok):
    cnt = [0] * NTOK
    n = 0
    for rec, st in streams.items():
        if fold[rec] in folds:
            for c in st:
                cnt[tok[c["idx"]]] += 1
                n += 1
    return [(x + 0.5) / (n + 0.5 * NTOK) for x in cnt]


def table(rows, U):
    """rows: list of (context_token or None, target_token). Returns function ctx -> distribution."""
    cnt = collections.defaultdict(lambda: [0] * NTOK)
    tot = collections.Counter()
    for ctx, x in rows:
        if ctx is None:
            continue
        cnt[ctx][x] += 1
        tot[ctx] += 1

    def dist_p(ctx, x):
        if ctx is None or tot[ctx] == 0:
            return U[x]
        return (cnt[ctx][x] + U[x]) / (tot[ctx] + 1.0)
    return dist_p


def cache_p(st, t, tok, U, x):
    n = 0
    k = 0
    for j in range(t):
        n += 1
        if tok[st[j]["idx"]] == x:
            k += 1
    return (k + U[x]) / (n + 1.0)


def em(rows, iters=200, tol=1e-10):
    """rows: list of component-probability lists for the observed token. Returns mixture weights."""
    m = len(rows[0])
    w = [1.0 / m] * m
    for _ in range(iters):
        acc = [0.0] * m
        for r in rows:
            z = 0.0
            for k in range(m):
                z += w[k] * r[k]
            for k in range(m):
                acc[k] += w[k] * r[k] / z
        nw = [a / len(rows) for a in acc]
        if max(abs(a - b) for a, b in zip(nw, w)) < tol:
            w = nw
            break
        w = nw
    return w


COMPONENTS = {"rep": ("U", "C"), "self": ("U", "C", "S"), "other": ("U", "C", "O"),
              "full": ("U", "C", "S", "O"), "lagfull": ("U", "C", "S", "L")}


def component_rows(streams, positions, sel, tok, U, S, O, L, ochoice, comps):
    rows = []
    for i in sel:
        p = positions[i]
        st = streams[p["rec"]]
        x = tok[st[p["t"]]["idx"]]
        r = []
        for c in comps:
            if c == "U":
                r.append(U[x])
            elif c == "C":
                r.append(cache_p(st, p["t"], tok, U, x))
            elif c == "S":
                r.append(S(tok[st[p["self"]]["idx"]], x))
            elif c == "O":
                r.append(O(tok[st[ochoice[i]]["idx"]], x))
            elif c == "L":
                r.append(L(None if p["lag"] is None else tok[st[p["lag"]]["idx"]], x))
        rows.append(r)
    return rows


def fit_tables(streams, positions, fold, folds, tok, ochoice):
    U = unigram(streams, fold, folds, tok)
    sel = [i for i, p in enumerate(positions) if fold[p["rec"]] in folds]
    srows, orows, lrows = [], [], []
    for i in sel:
        p = positions[i]
        st = streams[p["rec"]]
        x = tok[st[p["t"]]["idx"]]
        srows.append((tok[st[p["self"]]["idx"]], x))
        orows.append((tok[st[ochoice[i]]["idx"]], x))
        lrows.append((None if p["lag"] is None else tok[st[p["lag"]]["idx"]], x))
    return U, table(srows, U), table(orows, U), table(lrows, U)


def run_models(streams, fold, positions, ochoice, models=("rep", "self", "other", "full", "lagfull"),
               clicks_only=False):
    """Returns {model: list of p(observed token)} aligned with positions, plus weights per outer fold."""
    probs = {m: [None] * len(positions) for m in models}
    weights = {}
    for f in range(5):
        train = [g for g in range(5) if g != f]
        edges = edges_for(streams, fold, set(train))
        tok = {c["idx"]: token(c, edges, clicks_only) for st in streams.values() for c in st}
        inner = {m: [] for m in models}
        for g in train:
            fit = set(h for h in train if h != g)
            U, S, O, L = fit_tables(streams, positions, fold, fit, tok, ochoice)
            sel = [i for i, p in enumerate(positions) if fold[p["rec"]] == g]
            for m in models:
                inner[m] += component_rows(streams, positions, sel, tok, U, S, O, L, ochoice, COMPONENTS[m])
        U, S, O, L = fit_tables(streams, positions, fold, set(train), tok, ochoice)
        sel = [i for i, p in enumerate(positions) if fold[p["rec"]] == f]
        for m in models:
            w = em(inner[m])
            weights[(m, f)] = w
            rows = component_rows(streams, positions, sel, tok, U, S, O, L, ochoice, COMPONENTS[m])
            for i, r in zip(sel, rows):
                probs[m][i] = sum(a * b for a, b in zip(w, r))
    return probs, weights


def ce_bits(ps, idx=None):
    idx = range(len(ps)) if idx is None else idx
    idx = list(idx)
    return -sum(math.log(ps[i]) for i in idx) / LOG2 / len(idx)


def paired_bootstrap(positions, pa, pb, n=10000, seed=20261220, idx=None):
    """CI for CE(a) - CE(b) in bits, resampling REC groups with replacement."""
    idx = range(len(positions)) if idx is None else idx
    groups = collections.defaultdict(lambda: [0.0, 0])
    for i in idx:
        d = (-math.log(pa[i]) + math.log(pb[i])) / LOG2
        g = groups[positions[i]["rec"]]
        g[0] += d
        g[1] += 1
    keys = sorted(groups)
    rng = random.Random(seed)
    stats = []
    for _ in range(n):
        s = 0.0
        c = 0
        for _k in range(len(keys)):
            g = groups[keys[rng.randrange(len(keys))]]
            s += g[0]
            c += g[1]
        stats.append(s / c)
    stats.sort()
    return stats[int(0.025 * n)], stats[int(0.975 * n) - 1]
