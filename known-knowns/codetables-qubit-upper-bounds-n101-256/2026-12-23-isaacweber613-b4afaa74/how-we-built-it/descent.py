#!/usr/bin/env python3
"""Linear descent for one cell starting from an already verified certificate at upper U.

Usage: python descent.py OUTDIR n k upper lower START_CERT
Writes OUTDIR/results.jsonl, OUTDIR/certs/*.json, OUTDIR/start_check.txt, OUTDIR/summary.json.
"""
import json, os, shutil, subprocess, sys, time, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qlp

def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def check(here, fn):
    chk = subprocess.run([sys.executable, "-I", os.path.join(here, "check_cert.py"), fn],
                         capture_output=True, text=True)
    chk2 = subprocess.run([sys.executable, "-I", os.path.join(here, "check2_recurrence.py"), fn],
                          capture_output=True, text=True)
    return (chk.returncode, (chk.stdout.strip() + " " + chk.stderr.strip()).strip(),
            chk2.returncode, (chk2.stdout.strip() + " " + chk2.stderr.strip()).strip())

def main():
    outdir, n, k, upper, lower, start_cert = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    os.makedirs(os.path.join(outdir, "certs"), exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    res_path = os.path.join(outdir, "results.jsonl")
    # verify start cert at U and copy
    start_copy = os.path.join(outdir, "certs", "cert_%d_%d_%d_sh.json" % (n, k, upper))
    shutil.copyfile(start_cert, start_copy)
    r1, m1, r2, m2 = check(here, start_copy)
    with open(os.path.join(outdir, "start_check.txt"), "w") as f:
        f.write("%s\n%s\n" % (m1, m2))
    rec0 = {"n": n, "k": k, "d": upper, "shadow": True, "status": "infeasible",
            "source": "start_cert", "cert": os.path.relpath(start_copy, outdir),
            "check_cert": m1, "check_cert_rc": r1, "check2": m2, "check2_rc": r2, "utc": utc()}
    with open(res_path, "a") as f:
        f.write(json.dumps(rec0) + "\n")
    print("START", utc(), "n,k,U,L", n, k, upper, lower, "start_ok", r1 == 0 and r2 == 0, flush=True)
    if not (r1 == 0 and r2 == 0):
        print("START_CERT_FAILED", flush=True)
        return
    K = qlp.kraw_table(n)
    d = upper - 1
    last_infeasible = upper
    feasible_at = None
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
            r1, m1, r2, m2 = check(here, fn)
            rec["check_cert"], rec["check_cert_rc"] = m1, r1
            rec["check2"], rec["check2_rc"] = m2, r2
        with open(res_path, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print("RESULT", json.dumps(rec), flush=True)
        if rec["status"] == "infeasible" and rec.get("check_cert_rc") == 0 and rec.get("check2_rc") == 0:
            last_infeasible = d
            d -= 1
            continue
        if rec["status"] == "feasible":
            feasible_at = d
        break
    summary = {"n": n, "k": k, "upper": upper, "lower": lower,
               "last_infeasible_d": last_infeasible,
               "new_upper_bound": last_infeasible - 1,
               "feasible_at_d": feasible_at, "utc": utc()}
    with open(os.path.join(outdir, "summary.json"), "w") as f:
        json.dump(summary, f)
    print("DONE", json.dumps(summary), flush=True)

if __name__ == "__main__":
    main()
