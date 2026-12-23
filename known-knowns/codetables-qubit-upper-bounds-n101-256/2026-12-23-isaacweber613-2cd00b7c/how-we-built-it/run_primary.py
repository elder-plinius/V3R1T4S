#!/usr/bin/env python3
"""Solve and descend the exact shadow-LP for a chosen qubit cell.

Usage: python run_primary.py OUTDIR n k upper lower
Writes OUTDIR/results.jsonl (checkpoint per d), certificates to OUTDIR/certs/,
and checker outputs into OUTDIR/checker_<d>.txt.
"""
import json, os, subprocess, sys, time, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qlp

def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def main():
    outdir = sys.argv[1]
    n, k, upper, lower = map(int, sys.argv[2:6])
    os.makedirs(os.path.join(outdir, "certs"), exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    res_path = os.path.join(outdir, "results.jsonl")
    K = qlp.kraw_table(n)
    print("START", utc(), "n,k,upper,lower", n, k, upper, lower, flush=True)
    d = upper
    while d > lower:
        t0 = time.time()
        r = qlp.solve_phase1(n, k, d, True, prec=1536, K=K, max_iter=60000, window=8)
        cert = r.pop("cert", None)
        rec = {"n": n, "k": k, "d": d, "shadow": True, "window": 8,
               "status": r.get("status"), "iters": r.get("iters"),
               "phase1_obj": r.get("phase1_obj"), "secs": r.get("secs"),
               "wall": round(time.time() - t0, 1), "utc": utc()}
        if cert:
            fn = os.path.join(outdir, "certs", "cert_%d_%d_%d_sh.json" % (n, k, d))
            with open(fn, "w") as f:
                json.dump(cert, f)
            rec["cert"] = os.path.relpath(fn, outdir)
            chk = subprocess.run([sys.executable, "-I", os.path.join(here, "check_cert.py"), fn],
                                 capture_output=True, text=True)
            chk2 = subprocess.run([sys.executable, "-I", os.path.join(here, "check2_recurrence.py"), fn],
                                  capture_output=True, text=True)
            rec["check_cert"] = (chk.stdout.strip() + " " + chk.stderr.strip()).strip()
            rec["check_cert_rc"] = chk.returncode
            rec["check2"] = (chk2.stdout.strip() + " " + chk2.stderr.strip()).strip()
            rec["check2_rc"] = chk2.returncode
            with open(os.path.join(outdir, "checker_%d.txt" % d), "w") as f:
                f.write(rec["check_cert"] + "\n" + rec["check2"] + "\n")
        with open(res_path, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print("RESULT", json.dumps(rec), flush=True)
        if rec["status"] == "infeasible" and rec.get("check_cert_rc") == 0 and rec.get("check2_rc") == 0:
            d -= 1
            continue
        break
    print("DONE", utc(), "stopped at d", d, flush=True)

if __name__ == "__main__":
    main()
