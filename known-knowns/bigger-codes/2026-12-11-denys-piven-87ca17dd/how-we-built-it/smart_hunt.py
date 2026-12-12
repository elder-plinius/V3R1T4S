"""Quiet search over every open cell of the table with hunt3: a bandit scheduler with derived start codes.

Differences from long_hunt.py:
  - time goes where it pays: a cell is drawn with weight prior * (1 + 4 * recent gains) / (1 + slices
    since the last gain); history from earlier logs is loaded, so known-dead cells start cold;
  - prior: fresh lower-bound labels (2026) and recently changed cells are more likely improvable;
  - start codes besides the best known one: codes derived from the four neighbouring cells
    (shorten A(n+1,d,w) and A(n+1,d,w+1), extend A(n-1,d,w) and A(n-1,d,w-1)); a derived code that is
    already larger than the best is a record at once (propagation), otherwise it is tried as a seed;
  - a gain in one cell refreshes the derived seeds of its neighbours;
  - a memory budget instead of a hard space limit per cell.
Results: smart/best/<n>.<d>.<w>.txt, smart/found/, smart/records.log, smart/progress.log.
Environment: WORKERS (4), SLICE (300), MAX_SPACE (3e8), MEM_SPACE (8e8, summed over running cells), MAX_DEG (4e5).
"""
import json, math, os, random, re, shutil, subprocess, sys, threading, time
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "..", "..", "constant-weight-codes")
OUT = os.path.join(HERE, "smart")
BEST, FOUND, WORK, CACHE, SEEDS = (os.path.join(OUT, x) for x in ("best", "found", "work", "cache", "seeds"))
WORKERS = int(os.environ.get("WORKERS", "4"))
SLICE = int(os.environ.get("SLICE", "300"))
MAX_SPACE = float(os.environ.get("MAX_SPACE", "3e8"))
MEM_SPACE = float(os.environ.get("MEM_SPACE", "8e8"))
MAX_DEG = float(os.environ.get("MAX_DEG", "4e5"))
lock, fetch_lock = threading.Lock(), threading.Lock()
running, cells, table = {}, {}, {}


def log(name, msg):
    with open(os.path.join(OUT, name), "a") as f:
        f.write(time.strftime("%m-%d %H:%M:%S ") + msg + "\n")


def load(path):
    return [int(l.split()[0], 16) for l in open(path) if l.strip() and l[0] not in "$#"]


def save(path, words):
    with open(path + ".tmp", "w") as f:
        f.write("".join("%X\n" % x for x in words))
    os.replace(path + ".tmp", path)


def valid(words, n, d, w):
    """Exact: weight-w words are at distance >= d iff no (w - d/2 + 1)-subset of ones occurs twice."""
    if len(set(words)) != len(words):
        return False
    t, seen = w - d // 2 + 1, set()
    for x in words:
        if x >> n or bin(x).count("1") != w:
            return False
        ones = [i for i in range(n) if x >> i & 1]
        for c in combinations(ones, t):
            if c in seen:
                return False
            seen.add(c)
    return True


def key(n, d, w):
    return f"{n}.{d}.{min(w, n - w)}"


def setup():
    for p in (BEST, FOUND, WORK, CACHE, SEEDS):
        os.makedirs(p, exist_ok=True)
    try:
        import certifi
        os.environ.setdefault("SSL_CERT_FILE", certifi.where())
    except ImportError:
        pass
    src = json.load(open(os.path.join(SITE, "docs", "data", "sources.json")))
    site_best = {}
    for r in json.load(open(os.path.join(SITE, "docs", "data", "records.json"))):
        k = key(r["n"], r["d"], r["w"])
        if r["size"] > site_best.get(k, (0,))[0]:
            site_best[k] = (r["size"], os.path.join(SITE, r["file"]), r["w"])
    for c in json.load(open(os.path.join(SITE, "docs", "data", "table.json")))["cells"]:
        n, d, w = c["n"], c["d"], c["w"]
        k = key(n, d, w)
        table[k] = dict(n=n, d=d, w=w, lo=c["lo"], hi=c["hi"], link=c["link"], site=site_best.get(k))
        if c["lo"] >= c["hi"] or d < 4:
            continue
        space = math.comb(n, w)
        deg = sum(math.comb(w, r) * math.comb(n - w, r) for r in range(1, d // 2))
        if n > 64 or space > MAX_SPACE or deg > MAX_DEG or d // 2 - 1 > 6:
            continue
        texts = " ".join(str(src["by_d"].get(str(d), {}).get(l) or src["global"].get(l) or "") for l in c["lsrc"])
        prior = (2.0 if "2026" in texts else 1.0) * (1.5 if c.get("recent") else 1.0) * (1.3 if d <= 6 else 1.0)
        cells[k] = dict(table[k], space=space, deg=deg, prior=prior, runs=0, zeros=0, heat=0.0, best=0, dead=False,
                        seeded=False, seeds={}, untried=[])
    # history from earlier searches: slices and gains per cell
    pat = re.compile(r"A\((\d+),(\d+),(\d+)\).*?(\d+) -> (\d+)\s+gain \+(\d+)")
    for name in ("progress.log", os.path.join("long", "progress.log"), os.path.join("smart", "progress.log")):
        p = os.path.join(HERE, name)
        if not os.path.exists(p):
            continue
        for line in open(p):
            m = pat.search(line)
            if m:
                c = cells.get(key(int(m[1]), int(m[2]), int(m[3])))
                if c:
                    note(c, int(m[6]) if int(m[5]) > c["lo"] else 0)  # reaching the table's value is not a gain
    print(f"{len(cells)} open cells; {sum(1 for c in cells.values() if c['runs'])} with history", flush=True)


def note(c, gain):
    c["runs"] += 1
    c["heat"] = c["heat"] * 0.8 + (1 if gain else 0)
    c["zeros"] = 0 if gain else c["zeros"] + 1


def weight(c):
    behind = 0.3 if c["best"] and c["best"] < c["lo"] and not c["untried"] else 1.0  # our code is below the table's value
    if not c["runs"]:
        return 4 * c["prior"]
    return behind * c["prior"] * (1 + 4 * c["heat"]) / (1 + c["zeros"])


def known_code(k):
    """Best valid code we have for table cell k (weight = the cell's w), or None. Cached on disk."""
    c = table.get(k)
    if not c:
        return None
    n, d, w = c["n"], c["d"], c["w"]
    for folder in (BEST, CACHE):
        p = os.path.join(folder, k + ".txt")
        if os.path.exists(p):
            return load(p)
    p = os.path.join(CACHE, k + ".txt")
    if os.path.exists(p + ".none"):
        return None
    cand = []
    old = os.path.join(HERE, "long", "best", k + ".txt")
    if os.path.exists(old):
        cand.append(load(old))
    if c["site"]:
        ws = load(c["site"][1])
        if c["site"][2] != w:
            ws = [x ^ ((1 << n) - 1) for x in ws]
        cand.append(ws)
    if c["link"] and (not cand or max(map(len, cand)) < c["lo"]):
        tmp = os.path.join(WORK, k + ".fetch.txt")
        with fetch_lock:
            subprocess.run([sys.executable, os.path.join(SITE, "tools", "fetch_code.py"), str(n), str(d), str(w), tmp], capture_output=True, text=True)
            time.sleep(1)
        if os.path.exists(tmp):
            cand.append(load(tmp))
            os.remove(tmp)
    cand = sorted(cand, key=len, reverse=True)
    for ws in cand:
        if valid(ws, n, d, w):
            save(p, ws)
            return ws
    open(p + ".none", "w").close()
    return None


def as_weight(k, want_w):
    """Code of cell k with words of weight want_w (complemented when the cell stores the other weight)."""
    ws = known_code(k)
    if ws is None:
        return None
    c = table[k]
    return ws if c["w"] == want_w else [x ^ ((1 << c["n"]) - 1) for x in ws]


def derive(n, d, w):
    """Codes for A(n,d,w) from the four neighbouring cells: {name: words}."""
    out = {}
    def drop(x, i):
        return (x & ((1 << i) - 1)) | ((x >> (i + 1)) << i)
    for name, (n2, w2), keep in (("short0", (n + 1, w), 0), ("short1", (n + 1, w + 1), 1)):
        if not 0 < w2 < n2:
            continue
        ws = as_weight(key(n2, d, w2), w2)
        if not ws:
            continue
        cnt = [0] * n2
        for x in ws:
            for i in range(n2):
                cnt[i] += x >> i & 1
        i = (min if keep == 0 else max)(range(n2), key=lambda i: cnt[i])
        out[name] = [drop(x, i) for x in ws if (x >> i & 1) == keep]
    for name, (n2, w2), bit in (("ext0", (n - 1, w), 0), ("ext1", (n - 1, w - 1), 1)):
        if not 0 < w2 < n2:
            continue
        ws = as_weight(key(n2, d, w2), w2)
        if ws:
            out[name] = [x | (bit << (n - 1)) for x in ws]
    return out


def record(k, words, how):
    c = cells[k]
    n, d, w = c["n"], c["d"], c["w"]
    best = os.path.join(BEST, k + ".txt")
    save(best, words)
    for p in os.listdir(FOUND):
        if p.startswith(f"a{k}."):
            os.remove(os.path.join(FOUND, p))
    if len(words) > c["lo"]:
        shutil.copy(best, os.path.join(FOUND, f"a{k}.{len(words)}.txt"))
        log("records.log", f"A({n},{d},{w})  {c['best']} -> {len(words)}  +{len(words) - c['best']}  (table {c['lo']}, upper {c['hi']}; {how})")
    c["best"] = len(words)
    for k2 in (key(n - 1, d, w), key(n - 1, d, w - 1), key(n + 1, d, w), key(n + 1, d, w + 1)):
        if k2 in cells:
            cells[k2]["seeded"] = False


def prepare(k):
    """Best code on disk, derived seeds built. False when the cell has no start code at all."""
    c = cells[k]
    n, d, w = c["n"], c["d"], c["w"]
    best = os.path.join(BEST, k + ".txt")
    if not os.path.exists(best):
        ws = known_code(k)
        if ws:
            save(best, ws)
    c["best"] = len(load(best)) if os.path.exists(best) else 0
    if not c["seeded"]:
        c["seeded"] = True
        os.makedirs(os.path.join(SEEDS, k), exist_ok=True)
        for name, ws in derive(n, d, w).items():
            if not ws or not valid(ws, n, d, w):
                continue
            if len(ws) > c["best"]:
                record(k, ws, f"derived {name}")
            elif len(ws) >= 0.5 * c["best"] and c["seeds"].get(name) != len(ws):
                save(os.path.join(SEEDS, k, name + ".txt"), ws)
                c["seeds"][name] = len(ws)
                if name not in c["untried"]:
                    c["untried"].append(name)
    return c["best"] > 0


def pick_seed(c):
    if c["untried"] and random.random() < 0.5:
        return c["untried"].pop(0)
    kept = [s for s in c["seeds"] if s not in c["untried"]]
    return random.choice(kept) if kept and random.random() < 0.25 else "best"


def worker(i):
    wd = os.path.join(WORK, f"w{i}")
    os.makedirs(wd, exist_ok=True)
    while True:
        with lock:
            used = sum(cells[k]["space"] for k in running)
            cand = [k for k, c in cells.items() if k not in running and not c["dead"] and used + c["space"] <= MEM_SPACE]
            k = random.choices(cand, weights=[weight(cells[x]) for x in cand])[0] if cand else None
            if k:
                running[k] = 1
        if not k:
            time.sleep(20)
            continue
        c = cells[k]
        try:
            if not prepare(k) or c["best"] >= c["hi"]:
                c["dead"] = True
                continue
            n, d, w = c["n"], c["d"], c["w"]
            seed = pick_seed(c)
            start = os.path.join(BEST, k + ".txt") if seed == "best" else os.path.join(SEEDS, k, seed + ".txt")
            out = os.path.join(wd, "out.txt")
            if os.path.exists(out):
                os.remove(out)
            t0, before = time.time(), c["best"]
            r = subprocess.run([os.path.join(HERE, "hunt3"), str(n), str(d), str(w), start, out, str(SLICE), str(random.randrange(1 << 30))],
                               capture_output=True, text=True, env=dict(os.environ, CACHE_GB="0.5"))
            m = re.search(r"start (\d+) best (\d+)", r.stdout)
            got = int(m[2]) if m else 0
            gain = 0
            if r.returncode:
                log("progress.log", f"A({n},{d},{w}) hunt3 failed: {r.stderr.strip()[-100:]}")
                c["dead"] = True
            elif os.path.exists(out):
                ws = load(out)
                if len(ws) > c["best"] and valid(ws, n, d, w):
                    gain = len(ws) - c["best"]
                    record(k, ws, f"hunt3 from {seed}")
                elif seed != "best":
                    if len(ws) >= c["best"] - max(2, c["best"] // 500):
                        shutil.move(out, start)
                        c["seeds"][seed] = len(ws)
                    else:
                        c["seeds"].pop(seed, None)
            elif seed != "best" and got < c["best"] - max(2, c["best"] // 500):
                c["seeds"].pop(seed, None)
            real = gain if c["best"] > c["lo"] else 0
            note(c, real)
            log("progress.log", f"A({n},{d},{w}) {time.time() - t0:.0f}s  {before} -> {c['best']}  gain +{real}  seed {seed} reached {got}" + ("" if real == gain else f"  (catch-up +{gain}, table {c['lo']})"))
        except Exception as e:  # keep the worker alive
            log("progress.log", f"{k} error: {e!r}")
            c["dead"] = True
        finally:
            with lock:
                running.pop(k, None)


if __name__ == "__main__":
    setup()
    for i in range(WORKERS):
        threading.Thread(target=worker, args=(i,), daemon=True).start()
    while True:
        time.sleep(60)
