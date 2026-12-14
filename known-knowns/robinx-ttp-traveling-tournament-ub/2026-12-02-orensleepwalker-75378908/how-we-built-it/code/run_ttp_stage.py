"""
Unified 6-Core Fresh-Start TTP Runner (`TTP-v4`)
(`scans/2026-11-28-ttp-charlie/run_ttp_stage.py`)

Architecture (`100%` Fresh Starts — Zero Record XMLs Read Until Final Verification):
  1. Builds `5` diverse algebraic Consecutive-Sweep schedules (`r(s) = s*(n/2) mod (n-1)` so consecutive
     slots sweep adjacent cities `+1` along the line/circle/TSP tour, mixing pure sweeps + 1-adjacent-swap
     `Z_p`-unlocked Half-2 sweeps across endpoint/cyclic apexes), each oriented to `0` violations via
     exact CP-SAT `solve_global_swaphomes` (`~2s`), PLUS `1` two-perm random-melt trajectory (`mode = 2`).
  2. Runs all `6` `ttsa_v4` C++ workers in parallel (`6` cores) with non-melting 6-wave annealing +
     periodic non-intrusive exhaustive 5-neighborhood lexicographic harvest.
  3. Polishes the top schedules with `6`-worker OR-Tools CP-SAT `solve_k_teams_full_season` + `solve_global_swaphomes`.
  4. Dual-verifies (`ttp_check.py` + `RobinX`) and saves every strict win (`< target_ub`) to `wins/WIN_<NAME>_<TR>.xml`!
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import os
import subprocess
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402

TTSA_BIN = os.path.join(CHARLIE_DIR, "ttsa_v4")

TIER_1A = [
    "LINE26", "CIRC26", "LINE20", "INCR20", "INCR26", "LINE38", "LINE32", "INCR32",
    "CIRC32", "INCR38", "CIRC38", "LINE18", "CIRC24", "INCR18", "INCR10", "LINE24",
]
TIER_1B = [
    "LINE14", "INCR14", "LINE12", "LINE16", "INCR16", "LINE10", "INCR12",
]
TIER_1C = [
    "CIRC22", "LINE28", "INCR24", "CIRC36", "CIRC28", "CIRC30", "LINE30", "INCR22",
    "LINE22", "LINE36", "INCR30", "INCR28", "BRA24", "INCR36", "CIRC34", "INCR34",
    "INCR40", "LINE34", "LINE40", "CIRC40",
]
CANARIES = ["INCR10", "LINE12", "LINE26", "CIRC26"]


def _base_geo_cycle(D, n: int):
    x_c = [D[(0, j)] for j in range(n)]
    is_1d = all(x_c[i] <= x_c[i + 1] for i in range(n - 1)) and all(
        D[(i, j)] == abs(x_c[i] - x_c[j]) for i in range(n) for j in range(n)
    )
    is_circ = all(D[(i, (i + 1) % n)] == D[(0, 1)] for i in range(n))
    if is_1d or is_circ:
        return list(range(n)), is_1d, is_circ
    # Nearest-neighbor TSP tour + 2-opt cleanup for general 2D/3D graphs (e.g. BRA24)
    best_tour = None
    best_len = 10**18
    for start in range(n):
        vis = {start}
        tour = [start]
        while len(tour) < n:
            u = tour[-1]
            nxt = min((j for j in range(n) if j not in vis), key=lambda j: D[(u, j)])
            vis.add(nxt)
            tour.append(nxt)
        # 2-opt polish on closed ring
        improved = True
        while improved:
            improved = False
            for i in range(n):
                a, b = tour[i], tour[(i + 1) % n]
                for j in range(i + 2, n):
                    if i == 0 and j == n - 1:
                        continue
                    c, d = tour[j], tour[(j + 1) % n]
                    if D[(a, c)] + D[(b, d)] < D[(a, b)] + D[(c, d)]:
                        tour[i + 1 : j + 1] = reversed(tour[i + 1 : j + 1])
                        improved = True
                        break
                if improved:
                    break
        tlen = sum(D[(tour[k], tour[(k + 1) % n])] for k in range(n))
        if tlen < best_len:
            best_len = tlen
            best_tour = tour
    return best_tour, False, False


def build_fresh_sweep_seed(name: str, D, n: int, cfg_idx: int):
    """Build 100% algebraic consecutive-sweep schedule (`v == 0` via CP-SAT Global SwapHomes)."""
    hR = n - 1
    R = 2 * hR
    step = n // 2  # 2 * step == 1 (mod n - 1) -> +1 consecutive neighbor sweep!
    base_ord, is_1d, is_circ = _base_geo_cycle(D, n)

    if is_1d:
        # On INCR, apex = 0 (tight low-cost end) beat apex = n-1 by 800-1500 pts!
        if name.startswith("INCR"):
            use_end_apex = False
        else:
            use_end_apex = (cfg_idx in (0, 2))
        if use_end_apex:
            p1 = base_ord[:-1] + [base_ord[-1]]  # apex = n - 1
        else:
            p1 = base_ord[1:] + [base_ord[0]]    # apex = 0
    else:
        # True cyclic rotation around the circle / TSP ring (`0` seam discontinuity!)
        rot = [0, n // 5, (2 * n) // 5, (3 * n) // 5, (4 * n) // 5][cfg_idx % 5]
        p1 = [base_ord[(rot + 1 + k) % n] for k in range(n - 1)] + [base_ord[rot]]

    p2 = list(p1)
    sw_map = {0: -1, 1: -1, 2: -1, 3: -1, 4: 1}
    sw = sw_map.get(cfg_idx, -1)
    if sw >= 0 and sw + 1 < n - 1:
        p2[sw], p2[sw + 1] = p2[sw + 1], p2[sw]

    # Stage 1 proved tight seam shifts (`sh = 2`) won 8/16 instances; cfg 4 pairs `sw = 1` Z_p-unlock with `sh = 2`:
    sh_list = [2, 3, max(2, hR - 2), min(hR - 1, 4), 2]
    sh = sh_list[cfg_idx % 5]

    for attempt in range(hR):
        cur_sh = (sh + attempt) % hR
        if cur_sh == 0:
            continue
        fh = {}
        rows = [[0] * R for _ in range(n)]
        if sw < 0:
            for s in range(hR):
                r = (s * step) % hR
                s2 = hR + ((s + cur_sh) % hR)
                for k in range(n // 2):
                    a = (n - 1) if k == 0 else (r + k) % hR
                    b = r if k == 0 else (r - k + hR) % hR
                    x, y = p1[a], p1[b]
                    rows[x][s] = y + 1
                    rows[y][s] = -(x + 1)
                    rows[x][s2] = -(y + 1)
                    rows[y][s2] = x + 1
        else:
            for s in range(hR):
                r = (s * step) % hR
                for k in range(n // 2):
                    a = (n - 1) if k == 0 else (r + k) % hR
                    b = r if k == 0 else (r - k + hR) % hR
                    x, y = p1[a], p1[b]
                    rows[x][s] = y + 1
                    rows[y][s] = -(x + 1)
                    fh[min(x, y), max(x, y)] = x
            for s in range(hR):
                r = (((s + cur_sh) % hR) * step) % hR
                s2 = hR + s
                for k in range(n // 2):
                    a = (n - 1) if k == 0 else (r + k) % hR
                    b = r if k == 0 else (r - k + hR) % hR
                    u, v = p2[a], p2[b]
                    h1 = fh[min(u, v), max(u, v)]
                    x, y = (v, u) if h1 == u else (u, v)
                    rows[x][s2] = y + 1
                    rows[y][s2] = -(x + 1)
        # Check seam SE1 `(hR-1, hR)`
        if any(abs(rows[t][hR - 1]) == abs(rows[t][hR]) for t in range(n)):
            continue
        opt_rows, _ = pol.solve_global_swaphomes(D, rows, secs=2.5, workers=6)
        return opt_rows
    return rows


def _run_one_ttsa_worker(args):
    dist_txt, secs, seed, mode, in_sched, sched_out, json_out = args
    cmd = [TTSA_BIN, dist_txt, f"{secs:.2f}", str(seed), str(mode), sched_out, json_out]
    if in_sched:
        cmd.append(in_sched)
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"ttsa_v4 failed (rc={proc.returncode}): {proc.stderr[-300:]}")
    st = json.load(open(json_out))
    return st, sched_out


def solve_instance(
    name: str,
    binfo: dict,
    ttsa_secs: float,
    cpsat_secs: float,
    base_seed: int,
    tag: str,
    profile: str = "standard",
    ckpt_in: str = None,
    ckpt_out: str = None,
):
    t0 = time.time()
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    os.makedirs(tio.WINS_DIR, exist_ok=True)
    os.makedirs(tio.LOGS_DIR, exist_ok=True)

    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    n = binfo["n"]
    dist_txt = os.path.join(tio.WORK_DIR, f"{name}.dist")
    tio.write_dist_file(name, dist_txt)

    use_ckpt = bool(ckpt_in and os.path.exists(ckpt_in))
    tasks = []
    in_files = []
    for w_i in range(6):
        seed = base_seed + w_i * 10007
        sched_p = os.path.join(tio.WORK_DIR, f"{name}_{tag}_w{w_i}.sched")
        json_p = os.path.join(tio.WORK_DIR, f"{name}_{tag}_w{w_i}.json")
        if os.path.exists(sched_p):
            os.remove(sched_p)

        if use_ckpt and w_i in (0, 1):
            # Continue directly from our own fresh-start checkpoint (w_i=0 gentle, w_i=1 wider escape wave)
            mode = 10 if w_i == 0 else 11
            tasks.append((dist_txt, ttsa_secs, seed, mode, ckpt_in, sched_p, json_p))
        elif profile == "small1b":
            # Dedicated 1B small-league mix (`n=10..16`): balanced sweeps + random two-perm melts (`mode=2`)
            if use_ckpt:
                # w_i=2,3 sweeps (`cfg=0,1`); w_i=4,5 melts (`mode=2`)
                if w_i in (2, 3):
                    sw_rows = build_fresh_sweep_seed(name, D, n, w_i - 2)
                    in_p = os.path.join(tio.WORK_DIR, f"{name}_{tag}_in{w_i}.sched")
                    tio.write_sched_file(sw_rows, in_p)
                    in_files.append(in_p)
                    tasks.append((dist_txt, ttsa_secs, seed, 10, in_p, sched_p, json_p))
                else:
                    tasks.append((dist_txt, ttsa_secs, seed, 2, None, sched_p, json_p))
            else:
                # Cold 1B: 3 tight-seam sweeps (`cfg=0,1,4`) + 3 random two-perm melts (`mode=2`)
                if w_i < 3:
                    cfg_i = (0, 1, 4)[w_i]
                    sw_rows = build_fresh_sweep_seed(name, D, n, cfg_i)
                    in_p = os.path.join(tio.WORK_DIR, f"{name}_{tag}_in{w_i}.sched")
                    tio.write_sched_file(sw_rows, in_p)
                    in_files.append(in_p)
                    tasks.append((dist_txt, ttsa_secs, seed, 10, in_p, sched_p, json_p))
                else:
                    tasks.append((dist_txt, ttsa_secs, seed, 2, None, sched_p, json_p))
        else:
            # Standard 1A/1C profile
            if use_ckpt:
                if w_i in (2, 3, 4):
                    cfg_i = (0, 1, 4)[w_i - 2]
                    sw_rows = build_fresh_sweep_seed(name, D, n, cfg_i)
                    in_p = os.path.join(tio.WORK_DIR, f"{name}_{tag}_in{w_i}.sched")
                    tio.write_sched_file(sw_rows, in_p)
                    in_files.append(in_p)
                    tasks.append((dist_txt, ttsa_secs, seed, 10, in_p, sched_p, json_p))
                else:
                    tasks.append((dist_txt, ttsa_secs, seed, 2, None, sched_p, json_p))
            else:
                if w_i < 5:
                    sw_rows = build_fresh_sweep_seed(name, D, n, w_i)
                    in_p = os.path.join(tio.WORK_DIR, f"{name}_{tag}_in{w_i}.sched")
                    tio.write_sched_file(sw_rows, in_p)
                    in_files.append(in_p)
                    tasks.append((dist_txt, ttsa_secs, seed, 10, in_p, sched_p, json_p))
                else:
                    tasks.append((dist_txt, ttsa_secs, seed, 2, None, sched_p, json_p))

    with ProcessPoolExecutor(max_workers=6) as ex:
        worker_outs = list(ex.map(_run_one_ttsa_worker, tasks))

    valid_workers = [(st, sp) for st, sp in worker_outs if st["best"] > 0 and os.path.exists(sp)]
    if not valid_workers:
        raise RuntimeError(f"[{name}] Zero feasible schedules found across 6 workers!")

    valid_workers.sort(key=lambda z: z[0]["best"])
    best_st, best_sp = valid_workers[0]
    seed_bests = [st["best"] for st, _ in valid_workers]
    ttsa_best = best_st["best"]
    ttsa_half = best_st["half_best"]
    best_rows = tio.read_sched_file(best_sp)

    if cpsat_secs > 1.0:
        if cpsat_secs >= 100.0 and len(valid_workers) >= 2:
            r1, _, p1 = pol.polish_schedule_cpsat(name, best_rows, total_secs=cpsat_secs * 0.65, workers=6, seed=base_seed + 1)
            r2_in = tio.read_sched_file(valid_workers[1][1])
            r2, _, p2 = pol.polish_schedule_cpsat(name, r2_in, total_secs=cpsat_secs * 0.35, workers=6, seed=base_seed + 2)
            if p2 < p1:
                pol_rows, final_tr = r2, p2
                best_st = valid_workers[1][0]
            else:
                pol_rows, final_tr = r1, p1
        else:
            pol_rows, _, final_tr = pol.polish_schedule_cpsat(name, best_rows, total_secs=cpsat_secs, workers=6, seed=base_seed + 1)
    else:
        pol_rows, final_tr = best_rows, ttsa_best

    # Persist best checkpoint (monotonically non-worsening, strictly our own fresh-start schedules)
    if ckpt_out:
        os.makedirs(os.path.dirname(ckpt_out), exist_ok=True)
        save_it = True
        if os.path.exists(ckpt_out):
            try:
                old_rows = tio.read_sched_file(ckpt_out)
                if pol.eval_sched_travel(D, old_rows) <= final_tr:
                    save_it = False
            except Exception:
                save_it = True
        if save_it:
            tmp_p = ckpt_out + ".tmp"
            tio.write_sched_file(pol_rows, tmp_p)
            os.replace(tmp_p, ckpt_out)

    # Clean up scratch files immediately
    for _, sp in worker_outs:
        for p in (sp, sp.replace(".sched", ".json")):
            if os.path.exists(p):
                os.remove(p)
    for ip in in_files + [dist_txt]:
        if os.path.exists(ip):
            os.remove(ip)

    target_ub = binfo["target_ub"]
    board_ub = binfo["board_ub"]
    eff_lb = binfo["eff_lb"]
    is_win = (final_tr < target_ub)

    if is_win:
        out_xml = os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
    else:
        out_xml = os.path.join(tio.WORK_DIR, f"_chk_{name}_{final_tr}.xml")

    tio.sched_to_robinx_xml(name, pol_rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win and os.path.exists(out_xml):
        os.remove(out_xml)

    gap_to_target = final_tr - target_ub
    gap_to_target_pct = round(100.0 * gap_to_target / target_ub, 3)

    rec = {
        "tag": tag,
        "name": name,
        "n": n,
        "eff_lb": eff_lb,
        "board_ub": board_ub,
        "target_ub": target_ub,
        "ttsa_half": ttsa_half,
        "ttsa_best": ttsa_best,
        "cpsat_best": final_tr,
        "cpsat_gain": ttsa_best - final_tr,
        "win": is_win,
        "delta_vs_target": gap_to_target,
        "delta_vs_target_pct": gap_to_target_pct,
        "seed_bests": seed_bests,
        "win_seed": best_st["seed"],
        "win_init_mode": best_st["init_mode"],
        "last_imp_sec": best_st["last_imp_sec"],
        "ttsa_secs": ttsa_secs,
        "cpsat_secs": cpsat_secs,
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": out_xml if is_win else None,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"],
        "robinx": ver["robinx"],
        "diff_games": ver["diff_games"],
        "total_games": ver["total_games"],
        "diff_pct": ver["diff_pct"],
    }
    status_str = f"*** FULL WIN ({gap_to_target:+d}) ***" if is_win else f"miss ({gap_to_target:+d}, {gap_to_target_pct:+.2f}%)"
    print(
        f"[{tag} {name:7s} n={n:2d}] target={target_ub:7d} | "
        f"half={ttsa_half:7d} -> ttsa={ttsa_best:7d} -> cpsat={final_tr:7d} | {status_str} | "
        f"seeds={seed_bests[:3]} last_imp={best_st['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s diff={ver['diff_pct']:.0f}% | {rec['wall_secs']:.1f}s",
        flush=True,
    )
    return rec


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--preset", choices=["canaries", "tier1a", "tier1b", "custom"], required=True)
    parser.add_argument("--instances", type=str, default="")
    parser.add_argument("--ttsa-secs", type=float, default=180.0)
    parser.add_argument("--cpsat-secs", type=float, default=90.0)
    parser.add_argument("--seed", type=int, default=20261128)
    parser.add_argument("--tag", type=str, default="run")
    parser.add_argument("--out-jsonl", type=str, required=True)
    args = parser.parse_args()

    bmap = tio.load_board_map()
    if args.preset == "canaries":
        names = CANARIES
    elif args.preset == "tier1a":
        names = TIER_1A
    elif args.preset == "tier1b":
        names = TIER_1B
    else:
        names = [x.strip() for x in args.instances.split(",") if x.strip()]

    tio.log_pid("start", stage=args.tag, preset=args.preset, count=len(names), ttsa_secs=args.ttsa_secs, cpsat_secs=args.cpsat_secs)
    wins = 0
    for idx, name in enumerate(names):
        rec = solve_instance(
            name, bmap[name],
            ttsa_secs=args.ttsa_secs, cpsat_secs=args.cpsat_secs,
            base_seed=args.seed + idx * 100003, tag=args.tag,
        )
        if rec["win"]:
            wins += 1
        with open(args.out_jsonl, "a") as jf:
            jf.write(json.dumps(rec) + "\n")

    tio.log_pid("done", stage=args.tag, wins=wins, count=len(names))
    print(f"=== [{args.tag}] Finished {len(names)} instances: {wins}/{len(names)} FULL WINS ===", flush=True)


if __name__ == "__main__":
    main()
