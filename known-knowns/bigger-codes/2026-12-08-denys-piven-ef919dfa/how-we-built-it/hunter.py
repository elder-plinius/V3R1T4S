"""Overnight search over every open cell of Brouwer's table of constant weight codes.

Engine: hunt (hunt.c), an iterated local search over the whole word space; cells where the
space or the neighbourhood is too large fall back to ruin and recreate (../gen/rr.py).

Seeds per cell, largest wins: Brouwer's record code (../runs/codes), codes in the site
repository, our own earlier results (../runs/best, run/best), and codes derived from
neighbouring cells (shortening, lengthening, complement). A cell with no seed starts from
one word and the engine fills it greedily.

Scheduling: every cell gets a first slice; after that most workers go to the cells that
gained the most in their last slice, the rest keep cycling through all cells.

Every larger code is checked by vfy (all conflicts, hash lookup) before it replaces the best.
Codes above the record (table bound and other people's codes in the site repository) are
copied to run/found/ and listed in FOUND.md.

Start/stop: sh run.sh start | stop | status
"""
import glob
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SEARCH = os.path.dirname(HERE)
SITE = os.path.expanduser("~/Projects/constant-weight-codes")
RUN = os.path.join(HERE, "run")
BEST, FOUND, WORK = (os.path.join(RUN, x) for x in ("best", "found", "work"))
STATE = os.path.join(RUN, "state.json")
WORKERS = int(os.environ.get("WORKERS", "5"))
RR_WORKERS = int(os.environ.get("RR_WORKERS", "1"))
MEM_BUDGET = float(os.environ.get("MEM_GB", "12")) * 2 ** 30
ME = "DenysPiven"

lock = threading.Lock()
cells = {}      # key "n.d.w" -> dict
running = {}    # key -> memory in use


def words(path):
    return [int(l.split()[0], 16) for l in open(path) if l.strip() and l[0] not in "$#"]


def write(path, ws):
    with open(path, "w") as f:
        f.write("$BASE=16\n" + "".join("%08X\n" % x for x in ws))


def key(n, d, w):
    return f"{n}.{d}.{w}"


def space(n, w):
    return math.comb(n, w)


def degree(n, d, w):
    return sum(math.comb(w, r) * math.comb(n - w, r) for r in range(1, d // 2))


def vfy(path, n, d, w):
    r = subprocess.run([os.path.join(HERE, "vfy"), str(n), str(d), str(w), path], capture_output=True, text=True, cwd=HERE)
    return r.stdout.startswith("OK"), r.stdout.strip()


# ---------------------------------------------------------------- seeds
def collect_seeds(table):
    """Largest valid code known to us for every cell that has one: key -> (size, path, source)."""
    seeds = {}

    def offer(k, path, src):
        try:
            size = sum(1 for l in open(path) if l.strip() and l[0] not in "$#")
        except OSError:
            return
        if size > seeds.get(k, (0,))[0]:
            seeds[k] = (size, path, src)

    for p in glob.glob(os.path.join(SEARCH, "runs", "codes", "*.txt")):
        offer(os.path.basename(p)[:-4], p, "table code")
    for p in glob.glob(os.path.join(SITE, "codes", "d*", "a*.txt")):
        m = re.match(r"a(\d+)\.(\d+)\.(\d+)\.\d+\.txt$", os.path.basename(p))
        if m:
            offer(key(*map(int, m.groups())), p, "site repository")
    for p in glob.glob(os.path.join(SEARCH, "runs", "best", "*.txt")) + glob.glob(os.path.join(BEST, "*.txt")):
        offer(os.path.basename(p)[:-4], p, "earlier run")
    return seeds


def derive(n, d, w, get):
    """Codes for (n,d,w) from neighbouring cells; get(n,d,w) returns a word list or None."""
    out = []
    c = get(n + 1, d, w)
    if c:  # drop the coordinate with the most zeros
        i = min(range(n + 1), key=lambda j: sum(x >> j & 1 for x in c))
        out.append([(x & ((1 << i) - 1)) | (x >> (i + 1) << i) for x in c if not x >> i & 1])
    c = get(n + 1, d, w + 1)
    if c:  # keep the words with a one in the best coordinate, drop it
        i = max(range(n + 1), key=lambda j: sum(x >> j & 1 for x in c))
        out.append([(x & ((1 << i) - 1)) | (x >> (i + 1) << i) for x in c if x >> i & 1])
    c = get(n - 1, d, w)
    if c:
        out.append(list(c))
    c = get(n - 1, d, w - 1)
    if c:
        out.append([x | 1 << (n - 1) for x in c])
    return max(out, key=len) if out else None


def setup():
    for p in (BEST, FOUND, WORK):
        os.makedirs(p, exist_ok=True)
    table = json.load(open(os.path.join(SITE, "docs", "data", "table.json")))["cells"]
    recs = json.load(open(os.path.join(SITE, "docs", "data", "records.json")))
    others = {}
    for r in recs:
        if r.get("github") != ME:
            k = key(r["n"], r["d"], min(r["w"], r["n"] - r["w"]))
            others[k] = max(others.get(k, 0), r["size"])
    seeds = collect_seeds(table)
    old = json.load(open(STATE)) if os.path.exists(STATE) else {}
    cache = {}

    def get(n, d, w):
        k = key(n, d, w)
        if k not in cache:
            kc = key(n, d, n - w)
            if k in seeds:
                cache[k] = words(seeds[k][1])
            elif kc in seeds and 2 * w > n:   # the table lists w <= n/2; the complement gives the rest
                cache[k] = [x ^ ((1 << n) - 1) for x in words(seeds[kc][1])]
            else:
                cache[k] = None
        return cache[k]

    opened = [c for c in table if c["lo"] < c["hi"]]
    for _ in range(2):  # derived seeds, two passes so that they can chain
        for c in sorted(opened, key=lambda c: c["n"]):
            n, d, w = c["n"], c["d"], c["w"]
            k = key(n, d, w)
            if space(n, w) > 3e8:
                continue
            dv = derive(n, d, w, get)
            if dv and len(dv) > seeds.get(k, (0,))[0]:
                p = os.path.join(WORK, f"derived.{k}.txt")
                write(p, dv)
                ok, msg = vfy(p, n, d, w)
                if ok:
                    seeds[k] = (len(dv), p, "derived from a neighbouring cell")
                    cache[k] = dv
    for c in opened:
        n, d, w = c["n"], c["d"], c["w"]
        k = key(n, d, w)
        best = os.path.join(BEST, k + ".txt")
        size, path, src = seeds.get(k, (0, None, "one word"))
        if path is None:
            write(best, [(1 << w) - 1])
            size = 1
        elif os.path.abspath(path) != os.path.abspath(best):
            ok, msg = vfy(path, n, d, w)
            if not ok:
                print("bad seed", k, src, msg, flush=True)
                write(best, [(1 << w) - 1])
                size, src = 1, "one word"
            else:
                shutil.copy(path, best)
        mem = space(n, w) * 6 + degree(n, d, w) * 8
        st = old.get(k, {})
        cells[k] = {"n": n, "d": d, "w": w, "table": c["lo"], "upper": c["hi"], "record": max(c["lo"], others.get(k, 0)),
                    "best": size, "seed": st.get("seed", src), "seed_size": st.get("seed_size", size),
                    "engine": "hunt" if mem <= 1.4e9 and degree(n, d, w) <= 600000 else "rr", "mem": mem,
                    "runs": st.get("runs", 0), "secs": st.get("secs", 0), "last_gain": 0, "last_secs": 1, "last_run": 0}
        if size > cells[k]["record"]:
            publish(k)
    save_state()
    print(f"{len(cells)} open cells, {sum(c['engine'] == 'hunt' for c in cells.values())} with the whole-space engine, "
          f"{sum(c['best'] >= c['record'] for c in cells.values())} start at or above the record", flush=True)


# ---------------------------------------------------------------- bookkeeping
def save_state():
    tmp = STATE + ".tmp"
    json.dump(cells, open(tmp, "w"), indent=0)
    os.replace(tmp, STATE)
    rows = sorted((c for c in cells.values() if c["best"] > c["record"]), key=lambda c: (c["d"], c["n"], c["w"]))
    with open(os.path.join(HERE, "FOUND.md"), "w") as f:
        f.write(f"# Codes above the record ({time.strftime('%Y-%m-%d %H:%M')})\n\n")
        f.write("Checked by vfy (every conflict neighbourhood looked up). Files in run/found/.\n\n")
        f.write("| cell | record | ours | gain | upper bound | search time |\n|---|---|---|---|---|---|\n")
        for c in rows:
            f.write(f"| A({c['n']},{c['d']},{c['w']}) | {c['record']} | {c['best']} | +{c['best'] - c['record']} | {c['upper']} | {c['secs'] / 60:.0f} min |\n")
        f.write(f"\n{len(rows)} cells improved, {sum(c['best'] - c['record'] for c in rows)} words in total. "
                f"{sum(c['runs'] > 0 for c in cells.values())} of {len(cells)} open cells searched so far.\n")


def publish(k):
    c = cells[k]
    for p in glob.glob(os.path.join(FOUND, f"a{k}.*H")):
        os.remove(p)
    shutil.copy(os.path.join(BEST, k + ".txt"), os.path.join(FOUND, f"a{k}.{c['best']}H"))


def pick(engine):
    """Choose the next cell for a worker (call with the lock held)."""
    used = sum(running.values())
    cand = [k for k, c in cells.items() if c["engine"] == engine and k not in running and used + c["mem"] <= MEM_BUDGET]
    if not cand:
        return None, 0
    fresh = [k for k in cand if cells[k]["runs"] == 0]
    if fresh:  # first pass: cells at the record first, small spaces first
        k = min(fresh, key=lambda k: (cells[k]["best"] < cells[k]["record"], cells[k]["mem"]))
        return k, 120
    hot = [k for k in cand if cells[k]["last_gain"] > 0]
    if hot and random.random() < 0.7:
        k = max(hot, key=lambda k: cells[k]["last_gain"] / cells[k]["last_secs"] / max(1, cells[k]["best"]))
        return k, 300
    # keep cycling; cells far below the record (weak seed) get a turn four times less often
    k = min(cand, key=lambda k: (cells[k]["runs"] * (4 if cells[k]["best"] < 0.97 * cells[k]["record"] else 1), random.random()))
    return k, 180


def worker(i, engine):
    wd = os.path.join(WORK, f"{engine}{i}")
    os.makedirs(wd, exist_ok=True)
    while True:
        with lock:
            k, secs = pick(engine)
            if k:
                running[k] = cells[k]["mem"]
        if not k:
            time.sleep(10)
            continue
        c = cells[k]
        n, d, w = c["n"], c["d"], c["w"]
        best = os.path.join(BEST, k + ".txt")
        out = os.path.join(wd, "out.txt")
        if os.path.exists(out):
            os.remove(out)
        t0 = time.time()
        try:
            seed = str(random.randrange(1 << 30))
            if engine == "hunt":
                subprocess.run([os.path.join(HERE, "hunt"), str(n), str(d), str(w), best, out, str(secs), seed],
                               capture_output=True, text=True, cwd=HERE)
            else:
                frac = random.choice([0.08, 0.12, 0.2, 0.3])
                subprocess.run([sys.executable, os.path.join(SEARCH, "gen", "rr.py"), str(n), str(d), str(w), best, out, seed,
                                "30", wd, str(frac), "5"], capture_output=True, text=True, cwd=HERE)
            gain = 0
            if os.path.exists(out):
                size = sum(1 for l in open(out) if l.strip() and l[0] not in "$#")
                if size > c["best"]:
                    ok, msg = vfy(out, n, d, w)
                    if ok:
                        shutil.copy(out, best)
                        gain = size - c["best"]
                    else:
                        with open(os.path.join(HERE, "found.log"), "a") as f:
                            f.write(time.strftime("%Y-%m-%d %H:%M ") + f"A({n},{d},{w}) size {size} REJECTED: {msg}\n")
        except Exception as e:  # keep the worker alive
            gain = 0
            print("worker error", k, repr(e), flush=True)
        dt = time.time() - t0
        with lock:
            c["runs"] += 1
            c["secs"] += dt
            c["last_gain"], c["last_secs"], c["last_run"] = gain, max(dt, 1), time.time()
            if gain:
                c["best"] += gain
                if c["best"] > c["record"]:
                    publish(k)
                    with open(os.path.join(HERE, "found.log"), "a") as f:
                        f.write(time.strftime("%Y-%m-%d %H:%M ") + f"A({n},{d},{w}) >= {c['best']} (record {c['record']}, +{c['best'] - c['record']})\n")
            del running[k]
            save_state()
            mark = "  " if not gain else ("**" if c["best"] > c["record"] else "+ ")
            tail = ""
            if gain and c["best"] > c["record"]:
                total = sum(max(0, x["best"] - x["record"]) for x in cells.values())
                tail = f"   NEW RECORD: +{c['best'] - c['record']} over {c['record']}  (all cells together: +{total})"
            line = time.strftime("%H:%M:%S ") + f"{mark} A({n},{d},{w}) {engine:4} {dt:4.0f}s  {c['best'] - gain} -> {c['best']}  gain +{gain}{tail}\n"
            with open(os.path.join(HERE, "progress.log"), "a") as f:
                f.write(line)
            if tail:
                with open(os.path.join(HERE, "records.log"), "a") as f:
                    f.write(time.strftime("%H:%M:%S ") + f"A({n},{d},{w})  {max(c['record'], c['best'] - gain)} -> {c['best']}  +{c['best'] - max(c['record'], c['best'] - gain)}"
                            + (f"  (total +{c['best'] - c['record']} over {c['record']})" if c['best'] - gain > c['record'] else "") + "\n")


if __name__ == "__main__":
    setup()
    ts = [threading.Thread(target=worker, args=(i, "hunt"), daemon=True) for i in range(WORKERS)]
    ts += [threading.Thread(target=worker, args=(i, "rr"), daemon=True) for i in range(RR_WORKERS)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
