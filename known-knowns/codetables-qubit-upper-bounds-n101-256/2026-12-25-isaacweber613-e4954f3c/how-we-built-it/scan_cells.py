#!/usr/bin/env python3
"""Exact shadow-LP batch scanner. Usage: scan_cells.py CELLS.json OUTDIR [workers] [window] [prec]
Writes OUTDIR/results.jsonl (one line per finished cell), certs in OUTDIR/certs, heartbeat."""
import json, os, sys, time, datetime, subprocess, traceback
from concurrent.futures import ProcessPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

def solve_one(cell, outdir, window, prec):
    import qlp
    n, k, d = int(cell["n"]), int(cell["k"]), int(cell["d"])
    t0 = time.time()
    try:
        K = qlp.kraw_table(n)
        r = qlp.solve_phase1(n, k, d, True, prec=prec, K=K, max_iter=60000, window=window)
    except Exception as ex:
        r = {"status": "error", "error": repr(ex)[:300]}
    cert = r.pop("cert", None)
    rec = {"n": n, "k": k, "d": d, "shadow": True, "tag": cell.get("tag", ""),
           "window": window, "prec": prec, **r, "wall": round(time.time() - t0, 1),
           "utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    if cert:
        fn = os.path.join(outdir, "certs", "cert_%d_%d_%d_sh.json" % (n, k, d))
        os.makedirs(os.path.dirname(fn), exist_ok=True)
        json.dump(cert, open(fn, "w"))
        outs = []
        ok = True
        for checker in ("check_cert.py", "check2_recurrence.py"):
            p = subprocess.run([sys.executable, "-I", os.path.join(HERE, checker), fn],
                               capture_output=True, text=True)
            outs.append((p.stdout + p.stderr).strip()[:200])
            ok = ok and p.returncode == 0
        rec["checker"] = outs
        rec["verified"] = ok
        rec["cert"] = os.path.relpath(fn, outdir)
    return rec

def main():
    cells = json.load(open(sys.argv[1], encoding="utf8"))
    outdir = sys.argv[2]
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    window = None if len(sys.argv) > 4 and sys.argv[4] == "full" else int(sys.argv[4]) if len(sys.argv) > 4 else 8
    prec = int(sys.argv[5]) if len(sys.argv) > 5 else 1536
    os.makedirs(os.path.join(outdir, "certs"), exist_ok=True)
    res_path = os.path.join(outdir, "results.jsonl")
    done = set()
    if os.path.exists(res_path):
        for line in open(res_path):
            try:
                r = json.loads(line); done.add((r["n"], r["k"], r["d"], r.get("window")))
            except Exception:
                pass
    todo = [c for c in cells if (int(c["n"]), int(c["k"]), int(c["d"]), window) not in done]
    with open(os.path.join(outdir, "pids.txt"), "a") as f:
        f.write("parent %d start %s todo %d workers %d window %s prec %d\n" % (
            os.getpid(), datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            len(todo), workers, window, prec))
    with open(os.path.join(outdir, "heartbeat.txt"), "a") as f:
        f.write(datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") + " start\n")
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(solve_one, c, outdir, window, prec): c for c in todo}
        for i, fut in enumerate(as_completed(futs), 1):
            try:
                rec = fut.result()
            except Exception:
                c = futs[fut]
                rec = {"n": c["n"], "k": c["k"], "d": c["d"], "status": "worker_error",
                       "error": traceback.format_exc()[-300:]}
            with open(res_path, "a") as f:
                f.write(json.dumps(rec) + "\n")
            with open(os.path.join(outdir, "heartbeat.txt"), "a") as f:
                f.write("%s %d/%d %s n=%s k=%s d=%s status=%s wall=%s%s\n" % (
                    datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                    i, len(todo), rec.get("status"), rec.get("n"), rec.get("k"), rec.get("d"),
                    rec.get("status"), rec.get("wall"), " VERIFIED" if rec.get("verified") else ""))
            print("%d/%d n=%s k=%s d=%s status=%s verified=%s wall=%s" % (
                i, len(todo), rec.get("n"), rec.get("k"), rec.get("d"), rec.get("status"),
                rec.get("verified"), rec.get("wall")), flush=True)
    print("SCAN DONE %.1fs" % (time.time() - t0), flush=True)

if __name__ == "__main__":
    main()
