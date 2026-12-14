"""
Step-0 Gate for Branch 4 (`CON32` & `CON38`):
Tests `ttsa_con` (60s x 6 cores: 3 polygon sweeps sh=1,3,5 + 3 pure random init_mode=0)
followed by `30s` `con_cpsat_lns` on `CON32` (ILB=1,344, UB=1,358).
"""
import json
import os
import shutil
import subprocess
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import run_ttp_stage as rts  # noqa: E402
import supercluster_proto as sc1  # noqa: E402
import con_cpsat_lns as clns  # noqa: E402

BIN_CON = os.path.join(CHARLIE_DIR, "ttsa_con")
WDIR = os.path.join(CHARLIE_DIR, "work", "gate_con32")


def main():
    os.makedirs(WDIR, exist_ok=True)
    nm = "CON32"
    n = 32
    ub = 1358
    ilb = 1344
    D = tio.TC.load(tio.inst_xml_path(nm))["D"]
    dp = os.path.join(WDIR, "CON32.dist")
    tio.write_dist_file(nm, dp)

    # A/B test: 3 workers cooled ttsa_con vs 3 workers ttsa_v4!
    bin_v4 = os.path.join(CHARLIE_DIR, "ttsa_v4")
    procs = []
    specs = [
        ("con_swp", BIN_CON, 10, 0),
        ("con_r0",  BIN_CON, 0,  0),
        ("con_r1",  BIN_CON, 0,  0),
        ("v4_swp",  bin_v4,  10, 1),
        ("v4_r0",   bin_v4,  0,  0),
        ("v4_r1",   bin_v4,  0,  0),
    ]
    for wi, (lbl, bpath, imode, cfg_i) in enumerate(specs):
        op = os.path.join(WDIR, f"w{wi}.sched")
        jp = os.path.join(WDIR, f"w{wi}.json")
        if imode >= 10:
            r0 = rts.build_fresh_sweep_seed(nm, D, n, cfg_i)
            sp = os.path.join(WDIR, f"in{wi}.sched")
            tio.write_sched_file(r0, sp)
            cmd = [bpath, dp, "60", str(8001 + wi), str(imode), op, jp, sp]
        else:
            cmd = [bpath, dp, "60", str(8001 + wi), "0", op, jp]
        procs.append((wi, lbl, op, jp, subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)))

    best_tr, best_rows, best_lbl = 10**18, None, ""
    print("=== CON32 A/B Gate: 60s cooled ttsa_con vs ttsa_v4 (6-core parallel) ===", flush=True)
    for wi, lbl, op, jp, p in procs:
        p.communicate()
        j = json.load(open(jp))
        r = tio.read_sched_file(op)
        ok, vc, tr = sc1.check_valid_and_travel(D, r)
        print(f"  w{wi} ({lbl:7s}): valid={ok} v={vc} tr={tr} (excess={tr-ilb:+d}, vs UB={tr-ub:+d}) | feas={j['feas_pct']:.1f}% reheats={j['reheats']}", flush=True)
        if ok and tr < best_tr:
            best_tr, best_rows, best_lbl = tr, r, lbl

    print(f"\n=== CON32 Step-0 Gate: 35s fast con_cpsat_lns (k=7, W=8) from best ({best_lbl}: {best_tr}) ===", flush=True)
    t0 = time.time()
    lns_rows, lns_tr = clns.run_con_lns_cycle(best_rows, total_secs=35.0, k_teams=7, win_slots=8, seed=99)
    ok2, vc2, tr2 = sc1.check_valid_and_travel(D, lns_rows)
    print(f"  After 35s CON CP-SAT LNS ({time.time()-t0:.1f}s): valid={ok2} v={vc2} tr={tr2} (delta={tr2-best_tr:+d}, excess={tr2-ilb:+d}, vs UB={tr2-ub:+d})", flush=True)


if __name__ == "__main__":
    main()
