"""Andy run 5 (Boss 2026-12-13): P1, N5, N4, two P2 rows, M4; hard stop 12:30 local. Rows and steps from plan.json.
Steps: par = SPB-MaxSAT (several seeds) + TT-Open-WBO-Inc side by side; loa = Loandra; cp = CP-SAT from the best answer so far.
A win stops the row. Before each row Bobby's verdicts.csv is read: CANNOT WIN = skipped, NEW BAR = new number to beat."""
import csv, glob, json, lzma, os, shutil, signal, subprocess, sys, threading, time
WS = "WORKSPACE"; BASE = WS + "/scans/2026-12-13-andy-run5"; CH = WS + "/scans/2026-12-03-maxsat-charlie"
PY = WS + "/.venv-research/bin/python"; SPB = CH + "/solvers/SPB-MaxSAT/SPB-MaxSAT"; LOA = CH + "/solvers/loandra/loandra_release"
TTW = CH + "/solvers/tt-open-wbo-inc/code/tt-open-wbo-inc-IntelSATSolver_release"
VERD = WS + "/scans/2026-12-13-bobby-source-check/verdicts.csv"
sys.path.insert(0, WS + "/scans/2026-12-03-maxsat-scout/code"); sys.path.insert(0, CH)
from anytime_common import wcnf_xz_to_old_wcnf, wcnf_xz_decompress
from loandra_common import is_old_wcnf
STAGE = sys.argv[1]
DEADLINE = float(os.environ.get("DEADLINE") or time.mktime((2026, 12, 13, 12, 25, 0, 0, 0, -1)))
LOG = open(f"{BASE}/logs/{STAGE}.jsonl", "a"); LK = threading.Lock(); LIVE = {}; CAP = 10000
def log(**k):
    k["t"] = time.strftime("%H:%M:%S")
    with LK: LOG.write(json.dumps(k) + "\n"); LOG.flush()
def left(): return DEADLINE - time.time()
def rss_mb(pid):
    try:
        for ln in open(f"/proc/{pid}/status"):
            if ln.startswith("VmRSS:"): return int(ln.split()[1]) // 1024
    except OSError: pass
    return 0
def avail_mb(): return next(int(l.split()[1]) // 1024 for l in open("/proc/meminfo") if l.startswith("MemAvailable"))
def set_cap():
    global CAP
    CAP = max(4000, min(12000, avail_mb() - 1300)); os.environ["MAXSAT_MEM_MB"] = str(CAP)
def run(cmd, secs):
    """Stops at secs or the deadline. If all solvers together pass the cap, the largest one is killed."""
    secs = max(5, min(secs, left() - 40))
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, start_new_session=True)
    with LK: open(f"{BASE}/logs/pids.txt", "a").write(f"{p.pid}\n"); LIVE[p.pid] = 0
    out = []; th = threading.Thread(target=lambda: out.extend(p.stdout), daemon=True); th.start()
    t0, peak, killed, termed = time.time(), 0, None, False
    while p.poll() is None:
        r = rss_mb(p.pid); peak = max(peak, r)
        with LK: LIVE[p.pid] = r; tot = sum(LIVE.values()); big = max(LIVE, key=LIVE.get)
        if (tot > CAP and big == p.pid) or avail_mb() < 500 and big == p.pid: os.killpg(p.pid, signal.SIGKILL); killed = "memory"; break
        el = time.time() - t0
        if el > secs and not termed: os.killpg(p.pid, signal.SIGTERM); termed = True
        if el > secs + 30: os.killpg(p.pid, signal.SIGKILL); killed = "timeout"; break
        time.sleep(1)
    p.wait(); th.join(timeout=60)
    with LK: LIVE.pop(p.pid, None)
    return "".join(out), peak, killed, round(time.time() - t0, 1)
def parse_v(text, nv, out):
    v = [ln[1:].strip() for ln in text.splitlines() if ln.startswith("v")]
    if not v: return False
    s = " ".join(v)
    if set(s.replace(" ", "")) <= {"0", "1"}:
        bits = s.replace(" ", ""); lits = [i + 1 if b == "1" else -(i + 1) for i, b in enumerate(bits[:nv])]
    else: lits = [int(t) for t in s.split() if t != "0" and abs(int(t)) <= nv]
    have = {abs(l) for l in lits}; lits += [-i for i in range(1, nv + 1) if i not in have]
    open(out, "w").write(" ".join(map(str, lits)) + "\n"); return True
def check(inst, sol):
    if not os.path.exists(sol): return None
    r = subprocess.run([PY, "-I", WS + "/scans/2026-12-03-maxsat-scout/code/wcnf_check.py", inst, sol], capture_output=True, text=True)
    for ln in r.stdout.split("\n"):
        if ln.startswith("valid"): return int(ln.split()[1])
    return None
def bank(o, cost, sol, solver):
    dst = f"{BASE}/sols/{o['h10']}_{cost}.sol.xz"
    with open(sol, "rb") as f, lzma.open(dst, "wb") as g: shutil.copyfileobj(f, g)
    if cost < int(o["bar"]):
        shutil.copy(dst, f"{BASE}/wins/WIN_{o['family']}_{o['h10']}_{cost}.sol.xz")
        log(event="WIN", h10=o["h10"], family=o["family"], cost=cost, bar=int(o["bar"]), B=int(o["B"]), solver=solver)
def verdict(h):
    try: return next((r for r in csv.DictReader(open(VERD)) if r["hash"] == h), None)
    except OSError: return None
def solve(o):
    h, h10 = o["hash"], o["h10"]; inst = f"{CH}/inst/{h}.wcnf.xz"; nc = int(o["clauses"])
    wd = f"{BASE}/work/{h10}"; shutil.rmtree(wd, ignore_errors=True); os.makedirs(wd)
    best, bsol, proven, steps, banked = None, None, False, [], None; bar = int(o["bar"]); t0 = time.time(); th = o["threads"]
    def take(sol, solver):
        nonlocal best, bsol, banked
        c = check(inst, sol); steps.append((solver, c))
        if c is not None and (best is None or c < best):
            best = c; bsol = f"{wd}/best.sol"; shutil.copy(sol, bsol)
            if o["ours"] in ("", None) or c < int(o["ours"]): bank(o, c, bsol, solver); banked = c
        return c
    def open_row(): return not proven and (best is None or best >= bar) and left() > 150
    def par(sec):
        n0 = len(steps); old, new = f"{wd}/old.wcnf", f"{wd}/new.wcnf"; nv = wcnf_xz_to_old_wcnf(inst, old)["nv"]; wcnf_xz_decompress(inst, new)
        k = o["seeds"] if isinstance(o["seeds"], list) else [7, 11, 23, 42][:o["seeds"]]; res = {}
        sec = int(max(10, min(sec, left() - 60)))
        def one(name, cmd, s): res[name] = run(cmd, s)
        ts = [threading.Thread(target=one, args=(f"spb_s{s}", [SPB, old, "-seed", str(s), "-cutoff", str(sec)], sec + 10)) for s in k] + [threading.Thread(target=one, args=("ttwbo", [TTW, new], sec))]
        [t.start() for t in ts]; [t.join() for t in ts]; os.remove(old); os.remove(new)
        for name, (out, pk, kl, dt) in sorted(res.items()):
            if parse_v(out, nv, f"{wd}/{name}.sol"): take(f"{wd}/{name}.sol", name)
            else: steps.append((name, f"no answer {kl} peak={pk}MB"))
        steps.append(("par_peaks", {n: r[1] for n, r in res.items()})); log(event="step", h10=h10, steps=steps[n0:])
    def loa(sec):
        n0 = len(steps); f = f"{wd}/new.wcnf"; nv = wcnf_xz_decompress(inst, f); nv = nv["nv"] if isinstance(nv, dict) else nv
        out, pk, kl, dt = run([LOA, "-print-model", "-preprocess", "-cb-local-search"] + (["-old-format"] if is_old_wcnf(inst) else []) + [f], sec); os.remove(f)
        if parse_v(out, nv, f"{wd}/loa.sol"): take(f"{wd}/loa.sol", "loandra")
        steps.append(("loandra_status", f"{kl} peak={pk}MB {dt}s")); log(event="step", h10=h10, steps=steps[n0:])
    def cp(sec, seed):
        nonlocal proven, th
        n0 = len(steps); set_cap()
        if os.path.exists(f"{wd}/cp.sol"): os.remove(f"{wd}/cp.sol")
        os.environ["CPSAT_SEED"] = str(seed)
        out, pk, kl, dt = run([PY, "-I", f"{BASE}/code/maxsat_worker.py", inst, "cpsat", str(sec), f"{wd}/cp.sol", str(th)] + ([bsol] if bsol else []), sec + 180)
        st = [ln for ln in out.splitlines() if ln.startswith("STATUS")]
        c = take(f"{wd}/cp.sol", "cpsat") if os.path.exists(f"{wd}/cp.sol") else None
        if st and st[-1].startswith("STATUS OPTIMUM") and c is not None: proven = True
        steps.append(("cpsat_status", st[-1][:90] if st else kl, f"threads={th} seed={seed} peak={pk}MB cap={CAP} {dt}s")); log(event="step", h10=h10, steps=steps[n0:])
        if not st and left() > 100: th = max(2, th - 2)
    try:
        for i, w in enumerate(o["warm"]):
            f = f"{wd}/warm{i}.sol"
            with (lzma.open(w) if w.endswith("xz") else open(w, "rb")) as a, open(f, "wb") as b: shutil.copyfileobj(a, b)
            take(f, "warm")
        for s in o["steps"]:
            if not open_row(): break
            set_cap(); {"par": par, "loa": loa, "cp": cp}[s[0]](*s[1:])
        if best is not None and banked is None and not o["warm"]: bank(o, best, bsol, "best")
    except Exception as e:
        steps.append(("error", repr(e)[:200]))
    log(event="done", h10=h10, family=o["family"], sub=o["bin"], size=o["size"], bar=bar, B=int(o["B"]), prev=o["ours"], best=best,
        win=(best is not None and best < bar), proven_opt=proven, steps=steps, secs=round(time.time() - t0)); shutil.rmtree(wd, ignore_errors=True)
def main():
    open(f"{BASE}/logs/pids.txt", "a").write(f"{os.getpid()}\n"); path = f"{BASE}/logs/{STAGE}.jsonl"; beg, fin = {}, set()
    for l in open(path):
        try: d = json.loads(l)
        except ValueError: continue
        if d.get("event") == "begin": beg[d["h10"]] = beg.get(d["h10"], 0) + 1
        if d.get("event") in ("done", "skipped"): fin.add(d["h10"])
    rows = [o for o in json.load(open(BASE + "/plan.json")) if o["bin"] == STAGE and o["h10"] not in fin]
    log(event="start", stage=STAGE, n=len(rows), pid=os.getpid(), deadline=time.ctime(DEADLINE), avail=avail_mb())
    for o in rows:
        if beg.get(o["h10"], 0) >= 2: log(event="skipped", why="crashed twice", h10=o["h10"]); continue
        if left() < 600: log(event="skipped_deadline", h10=o["h10"]); continue
        v = verdict(o["hash"]); pv = (v or {}).get("published_value", "").replace(",", "")
        if v and v["verdict"] == "CANNOT WIN": log(event="skipped", why="published optimum " + pv, h10=o["h10"]); continue
        if v and pv.isdigit() and int(pv) < int(o["bar"]): log(event="new_bar", h10=o["h10"], old=o["bar"], new=pv); o["bar"] = pv
        log(event="begin", h10=o["h10"], avail=avail_mb()); solve(o)
    log(event="end", stage=STAGE)
if __name__ == "__main__": main()
