"""Quiet search over the table's lists for longer codes (n > 32) with hunt3.

Each worker picks the open cell with the fewest runs, fetches its record code on first use,
runs hunt3 for SLICE seconds from the best code so far and keeps a larger, verified result.
Results: long/best/<n>.<d>.<w>.txt, long/found/, long/records.log, long/progress.log.
Environment: WORKERS (4), SLICE (300), ONLY_D (e.g. "4,6"), MAX_SPACE (2e8), MAX_DEG (4e5).
"""
import json, math, os, random, shutil, subprocess, sys, threading, time

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "..", "..", "constant-weight-codes")
OUT = os.path.join(HERE, "long")
BEST, FOUND, WORK = (os.path.join(OUT, x) for x in ("best", "found", "work"))
WORKERS = int(os.environ.get("WORKERS", "4"))
SLICE = int(os.environ.get("SLICE", "300"))
ONLY_D = {int(x) for x in os.environ.get("ONLY_D", "").split(",") if x}
MAX_SPACE = float(os.environ.get("MAX_SPACE", "2e8"))
MAX_DEG = float(os.environ.get("MAX_DEG", "4e5"))
lock = threading.Lock()
running, cells = set(), {}


def log(name, msg):
    with open(os.path.join(OUT, name), "a") as f:
        f.write(time.strftime("%m-%d %H:%M:%S ") + msg + "\n")


def size_of(path):
    return sum(1 for l in open(path) if l.strip() and l[0] not in "$#")


def verified(path, n, d, w):
    r = subprocess.run([sys.executable, os.path.join(SITE, "verify.py"), path, str(n), str(d), str(w)], capture_output=True, text=True)
    return r.stdout.strip().startswith("OK")


def setup():
    for p in (BEST, FOUND, WORK):
        os.makedirs(p, exist_ok=True)
    try:
        import certifi
        os.environ.setdefault("SSL_CERT_FILE", certifi.where())
    except ImportError:
        pass
    recs = json.load(open(os.path.join(SITE, "docs", "data", "records.json")))
    site_best = {}
    for r in recs:
        k = (r["n"], r["d"], r["w"])
        if r["size"] > site_best.get(k, (0,))[0]:
            site_best[k] = (r["size"], os.path.join(SITE, r["file"]))
    for c in json.load(open(os.path.join(SITE, "docs", "data", "table.json")))["cells"]:
        n, d, w = c["n"], c["d"], c["w"]
        if not c.get("long") or n <= 32 or c["lo"] >= c["hi"] or (ONLY_D and d not in ONLY_D):
            continue
        deg = sum(math.comb(w, r) * math.comb(n - w, r) for r in range(1, d // 2))
        if math.comb(n, w) > MAX_SPACE or deg > MAX_DEG or not (c["link"] or (n, d, w) in site_best):
            continue
        cells[f"{n}.{d}.{w}"] = dict(n=n, d=d, w=w, lo=c["lo"], hi=c["hi"], link=c["link"], site=site_best.get((n, d, w)),
                                     deg=deg, runs=0, best=0, dead=False)
    print(f"{len(cells)} long cells to search", flush=True)


def prepare(k):
    """Make sure long/best/<k>.txt holds the largest valid code we know; False when there is none."""
    c = cells[k]
    best = os.path.join(BEST, k + ".txt")
    if not os.path.exists(best):
        tmp = os.path.join(WORK, k + ".start.txt")
        r = subprocess.run([sys.executable, os.path.join(SITE, "tools", "fetch_code.py"), str(c["n"]), str(c["d"]), str(c["w"]), tmp],
                           capture_output=True, text=True)
        if not os.path.exists(tmp) or not verified(tmp, c["n"], c["d"], c["w"]):
            log("progress.log", f"A({c['n']},{c['d']},{c['w']}) no usable start code: {(r.stdout + r.stderr).strip()[-120:]}")
            return False
        shutil.move(tmp, best)
    if c["site"] and c["site"][0] > size_of(best):
        shutil.copy(c["site"][1], best)
    c["best"] = size_of(best)
    return True


def worker(i):
    wd = os.path.join(WORK, f"w{i}")
    os.makedirs(wd, exist_ok=True)
    while True:
        with lock:
            cand = [k for k, c in cells.items() if k not in running and not c["dead"]]
            k = min(cand, key=lambda k: (cells[k]["runs"], cells[k]["d"], cells[k]["deg"], random.random())) if cand else None
            if k:
                running.add(k)
        if not k:
            time.sleep(20)
            continue
        c = cells[k]
        try:
            if not c["best"] and not prepare(k):
                c["dead"] = True
                continue
            if c["best"] >= c["hi"]:
                c["dead"] = True
                continue
            n, d, w = c["n"], c["d"], c["w"]
            best, out = os.path.join(BEST, k + ".txt"), os.path.join(wd, "out.txt")
            if os.path.exists(out):
                os.remove(out)
            t0 = time.time()
            r = subprocess.run([os.path.join(HERE, "hunt3"), str(n), str(d), str(w), best, out, str(SLICE), str(random.randrange(1 << 30))],
                               capture_output=True, text=True, env=dict(os.environ, CACHE_GB="0.5"))
            gain = 0
            if os.path.exists(out) and size_of(out) > c["best"] and verified(out, n, d, w):
                size = size_of(out)
                gain = size - c["best"]
                shutil.move(out, best)
                for p in os.listdir(FOUND):
                    if p.startswith(f"a{k}."):
                        os.remove(os.path.join(FOUND, p))
                shutil.copy(best, os.path.join(FOUND, f"a{k}.{size}.txt"))
                log("records.log", f"A({n},{d},{w})  {c['best']} -> {size}  +{gain}  (table {c['lo']}, upper {c['hi']})")
                c["best"] = size
            elif r.returncode:
                log("progress.log", f"A({n},{d},{w}) hunt3 failed: {r.stderr.strip()[-100:]}")
                c["dead"] = True
            c["runs"] += 1
            log("progress.log", f"A({n},{d},{w}) {time.time() - t0:.0f}s  {c['best'] - gain} -> {c['best']}  gain +{gain}")
        finally:
            with lock:
                running.discard(k)


if __name__ == "__main__":
    setup()
    for i in range(WORKERS):
        threading.Thread(target=worker, args=(i,), daemon=True).start()
    while True:
        time.sleep(60)
