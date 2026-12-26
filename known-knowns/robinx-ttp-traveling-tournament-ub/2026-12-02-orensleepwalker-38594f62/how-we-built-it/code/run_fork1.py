"""
Fork 1 Upgraded 2-Stage Finish Pass on `CIRC32` (+0.44%) and `LINE20` (+1.29%)
(`scans/2026-11-28-ttp-charlie/run_fork1.py`)

Upgrades over Sniper Wave 2:
  1. Prime Z_p-Unlock (`sw = 1` and `2`-swap) paired directly with tight seam shifts `sh in {2, 3}`
     alongside pure `sw = -1` sweeps (`6` diverse workers in Stage A).
  2. Upgraded Instance-Specific CP-SAT Neighborhoods (`360s` per stage):
     - `CIRC32`: contiguous `5`-team and `6`-team ring arcs ranked by arc excess travel (`22s`/solve).
     - `LINE20`: `k = 7..8` (`35%-40%` of league!) 1D linear full-season clusters (`25s`/solve) +
       `12`-slot paired-round blocks (`ttp_cpsat_v5.solve_paired_rounds`).
  3. 2-Stage Interleaved Checkpoint Continuation (`Stage A -> CP-SAT -> Stage B Continuation -> CP-SAT`),
     matching the exact `8x -> 16x` trajectory that flipped `INCR20` from `+30` to `-50`.
  4. Saves the top 3 distinct `.sched` files in `work/saved_fork1/` for any non-won survivor so our
     Tabu / Beam backup starts directly at the lowest schedule achieved!
"""
from concurrent.futures import ThreadPoolExecutor
import datetime
import json
import os
import random
import resource
import subprocess
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402
import ttp_cpsat_v5 as cp5  # noqa: E402
import run_ttp_stage as rts  # noqa: E402

TTSA_V4 = os.path.join(CHARLIE_DIR, "ttsa_v4")
SAVED_DIR = os.path.join(tio.WORK_DIR, "saved_fork1")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def build_fork1_seed(name: str, D, n: int, sh: int, n_swaps: int, end_apex: bool, rot_idx: int):
    """Build fresh consecutive sweep with configurable `sh` and `n_swaps` (0, 1, or 2) for Z_p unlock."""
    hR = n - 1
    R = 2 * hR
    step = n // 2
    base_ord, is_1d, is_circ = rts._base_geo_cycle(D, n)

    if is_1d:
        p1 = (base_ord[:-1] + [base_ord[-1]]) if end_apex else (base_ord[1:] + [base_ord[0]])
    else:
        rot = (rot_idx * (n // 6)) % n
        p1 = [base_ord[(rot + 1 + k) % n] for k in range(n - 1)] + [base_ord[rot]]

    p2 = list(p1)
    if n_swaps >= 1 and n >= 6:
        pos1 = (n - 1) // 3
        p2[pos1], p2[pos1 + 1] = p2[pos1 + 1], p2[pos1]
    if n_swaps >= 2 and n >= 10:
        pos2 = (2 * (n - 1)) // 3
        if pos2 + 1 < n - 1 and abs(pos2 - ((n - 1) // 3)) >= 2:
            p2[pos2], p2[pos2 + 1] = p2[pos2 + 1], p2[pos2]

    for attempt in range(hR):
        cur_sh = (sh + attempt) % hR
        if cur_sh == 0:
            continue
        fh = {}
        rows = [[0] * R for _ in range(n)]
        if n_swaps == 0:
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
        if any(abs(rows[t][hR - 1]) == abs(rows[t][hR]) for t in range(n)):
            continue
        opt_rows, _ = pol.solve_global_swaphomes(D, rows, secs=2.5, workers=6)
        return opt_rows
    return rows


def polish_circ32_arcs(D, rows, total_secs: float = 240.0, seed: int = 1):
    """Targeted CIRC32 CP-SAT: sweep contiguous 5-team and 6-team ring arcs ordered by arc travel!"""
    lim = int(4.5 * 1024 * 1024 * 1024)
    try:
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
    except Exception:
        pass

    n = len(rows)
    R = len(rows[0])
    deadline = time.time() + total_secs
    rng = random.Random(seed)
    cur_rows, cur_tr = pol.solve_global_swaphomes(D, rows, secs=3.0, workers=6)

    step = 0
    while time.time() + 4.0 < deadline:
        step += 1
        rem = deadline - time.time()
        # Compute per-team travel around the 32-team circle
        t_cost = []
        for t in range(n):
            p = t; c = 0
            for s in range(R):
                v = cur_rows[t][s]; lc = t if v > 0 else (-v - 1)
                c += D[(p, lc)]; p = lc
            c += D[(p, t)]
            t_cost.append(c)

        k_sz = 5 if (step % 3 != 0) else 6
        per_s = 22.0 if k_sz == 5 else 28.0
        if step % 4 == 0:
            # Paired-round block across all 32 teams
            W = cp5.select_paired_slots(cur_rows, 8, rng)
            cand_rows, cand_tr = cp5.solve_paired_rounds(
                D, cur_rows, W, secs=min(20.0, max(3.0, rem - 1.0)), workers=6, seed=seed + step * 37
            )
        else:
            # Rank all 32 contiguous k_sz-arcs by sum of team travel + small jitter
            arcs = []
            for s0 in range(n):
                arc = [(s0 + j) % n for j in range(k_sz)]
                sc = sum(t_cost[u] for u in arc) + rng.uniform(0, 6.0)
                arcs.append((sc, arc))
            arcs.sort(reverse=True)
            chosen_arc = arcs[(step - 1) % min(8, n)][1]
            cand_rows, cand_tr = pol.solve_k_teams_full_season(
                D, cur_rows, chosen_arc, secs=min(per_s, max(3.0, rem - 1.0)), workers=6, seed=seed + step * 53
            )

        if cand_tr < cur_tr:
            cur_rows, cur_tr = cand_rows, cand_tr
            if time.time() + 2.5 < deadline:
                cur_rows, cur_tr = pol.solve_global_swaphomes(D, cur_rows, secs=min(3.0, deadline - time.time()), workers=6)
    return cur_rows, cur_tr


def polish_line20_heavy1d(D, rows, total_secs: float = 240.0, seed: int = 1):
    """Targeted LINE20 CP-SAT: unlock k = 7..8 teams (35%-40% of league, linear 1D!) + 12-slot paired rounds!"""
    lim = int(4.5 * 1024 * 1024 * 1024)
    try:
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
    except Exception:
        pass

    n = len(rows)
    R = len(rows[0])
    deadline = time.time() + total_secs
    rng = random.Random(seed)
    cur_rows, cur_tr = pol.solve_global_swaphomes(D, rows, secs=2.5, workers=6)
    nbrs = {i: sorted([j for j in range(n) if j != i], key=lambda j: D[(i, j)] + D[(j, i)]) for i in range(n)}

    step = 0
    while time.time() + 4.0 < deadline:
        step += 1
        rem = deadline - time.time()
        if step % 3 == 0:
            # 12-slot paired-round block across all 20 teams (1D linear!)
            W = cp5.select_paired_slots(cur_rows, 12, rng)
            cand_rows, cand_tr = cp5.solve_paired_rounds(
                D, cur_rows, W, secs=min(22.0, max(3.0, rem - 1.0)), workers=6, seed=seed + step * 41
            )
        else:
            k_sz = 7 if (step % 2 == 1) else 8
            if step % 4 == 1:
                # Contiguous 7-team segment on the 1D line
                start_t = rng.randrange(0, n - k_sz + 1)
                k_teams = list(range(start_t, start_t + k_sz))
            elif step % 4 == 2:
                # Worst-travel team + nearest k_sz-1 neighbors
                t_cost = []
                for t in range(n):
                    p = t; c = 0
                    for s in range(R):
                        v = cur_rows[t][s]; lc = t if v > 0 else (-v - 1)
                        c += D[(p, lc)]; p = lc
                    c += D[(p, t)]
                    t_cost.append((c, t))
                t_cost.sort(reverse=True)
                wt = t_cost[(step // 4) % 4][1]
                k_teams = [wt] + nbrs[wt][: k_sz - 1]
            else:
                k_teams = rng.sample(range(n), k_sz)
            cand_rows, cand_tr = pol.solve_k_teams_full_season(
                D, cur_rows, k_teams, secs=min(26.0, max(3.0, rem - 1.0)), workers=6, seed=seed + step * 67
            )

        if cand_tr < cur_tr:
            cur_rows, cur_tr = cand_rows, cand_tr
            if time.time() + 2.0 < deadline:
                cur_rows, cur_tr = pol.solve_global_swaphomes(D, cur_rows, secs=min(2.5, deadline - time.time()), workers=6)
    return cur_rows, cur_tr


def run_fork1_instance(name: str, binfo: dict, base_seed: int):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    hR = n - 1
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    os.makedirs(SAVED_DIR, exist_ok=True)

    dp = os.path.join(tio.WORK_DIR, f"_f1_{name}.dist")
    tio.write_dist_file(name, dp)

    pol_fn = polish_circ32_arcs if name == "CIRC32" else polish_line20_heavy1d

    # --- STAGE A: 6 diverse starts (2 pure sweeps + 4 Z_p-unlocked sw=1/2 sweeps on sh=2,3) x 1350s ---
    # (sh, n_swaps, end_apex, rot_idx, mode)
    a_specs = [
        (3, 0, False, 0, 10),
        (2, 0, True,  1, 10),
        (3, 1, False, 2, 10),
        (2, 1, True,  3, 10),
        (3, 2, False, 4, 11),
        (max(2, hR - 2), 1, False, 5, 11),
    ]
    a_in = []
    for w_i, (sh, nsw, ea, ri, md) in enumerate(a_specs):
        r_init = build_fork1_seed(name, D, n, sh=sh, n_swaps=nsw, end_apex=ea, rot_idx=ri)
        ip = os.path.join(tio.WORK_DIR, f"_f1_{name}_a_in{w_i}.sched")
        tio.write_sched_file(r_init, ip)
        a_in.append(ip)

    def run_ttsa_batch(tag_s: str, secs: float, seed_off: int, in_paths: list, modes: list):
        def rw(w_i):
            op = os.path.join(tio.WORK_DIR, f"_f1_{name}_{tag_s}_w{w_i}.out")
            jp = os.path.join(tio.WORK_DIR, f"_f1_{name}_{tag_s}_w{w_i}.json")
            if os.path.exists(op):
                os.remove(op)
            sd = base_seed + seed_off + w_i * 10007
            subprocess.run([TTSA_V4, dp, f"{secs:.1f}", str(sd), str(modes[w_i]), op, jp, in_paths[w_i]], check=True)
            return json.load(open(jp)), op, jp, w_i

        with ThreadPoolExecutor(max_workers=6) as ex:
            outs = list(ex.map(rw, range(6)))
        outs.sort(key=lambda z: z[0]["best"])
        rows_list = [(z[0], tio.read_sched_file(z[1]), z[3]) for z in outs if z[0]["best"] > 0 and os.path.exists(z[1])]
        for _, op, jp, _ in outs:
            for p in (op, jp):
                if os.path.exists(p):
                    os.remove(p)
        return rows_list

    print(f"\n[{now_s()}] === FORK 1 [{name} n={n} UB={ub}]: Starting Stage A (1350s TTSA + 360s Upgraded CP-SAT) ===", flush=True)
    a_res = run_ttsa_batch("A", 1350.0, 0, a_in, [x[4] for x in a_specs])
    for ip in a_in:
        if os.path.exists(ip):
            os.remove(ip)

    a_ttsa_best = a_res[0][0]["best"]
    print(
        f"[{now_s()}] [{name}] Stage A TTSA best={a_ttsa_best} ({a_ttsa_best - ub:+d}) "
        f"all={[(r[0]['best'], f'w{r[2]}') for r in a_res]} last_imp={a_res[0][0]['last_imp_sec']:.0f}s/1350s",
        flush=True,
    )

    # Upgraded CP-SAT on top 2 from Stage A (230s + 130s = 360s)
    p1_r, p1_tr = pol_fn(D, a_res[0][1], total_secs=230.0, seed=base_seed + 101)
    p2_r, p2_tr = pol_fn(D, a_res[1][1], total_secs=130.0, seed=base_seed + 202)
    print(f"[{now_s()}] [{name}] Stage A CP-SAT: top0 {a_res[0][0]['best']}->{p1_tr} | top1 {a_res[1][0]['best']}->{p2_tr}", flush=True)

    pool = [(p1_tr, p1_r), (p2_tr, p2_r)] + [(r[0]["best"], r[1]) for r in a_res[2:]]
    pool.sort(key=lambda z: z[0])
    stage_a_best = pool[0][0]

    # Check if already won in Stage A!
    if stage_a_best < ub:
        final_tr, final_rows = pool[0]
        stage_b_best = final_tr
    else:
        # --- STAGE B: 1350s Checkpoint Continuation from Stage A+CP-SAT winners + Final 360s CP-SAT! ---
        print(f"[{now_s()}] === [{name}] Starting Stage B Checkpoint Continuation (1350s TTSA + 360s CP-SAT) from {stage_a_best} ===", flush=True)
        b_sources = [pool[0][1], pool[0][1], pool[1][1], pool[1][1], pool[2][1], pool[0][1]]
        b_modes = [10, 11, 10, 11, 11, 11]
        b_in = []
        for w_i, src_r in enumerate(b_sources):
            ip = os.path.join(tio.WORK_DIR, f"_f1_{name}_b_in{w_i}.sched")
            tio.write_sched_file(src_r, ip)
            b_in.append(ip)

        b_res = run_ttsa_batch("B", 1350.0, 500003, b_in, b_modes)
        for ip in b_in:
            if os.path.exists(ip):
                os.remove(ip)

        b_ttsa_best = b_res[0][0]["best"]
        print(
            f"[{now_s()}] [{name}] Stage B TTSA best={b_ttsa_best} ({b_ttsa_best - ub:+d}) "
            f"all={[r[0]['best'] for r in b_res]} last_imp={b_res[0][0]['last_imp_sec']:.0f}s/1350s",
            flush=True,
        )

        # Pick top 2 distinct schedules across pool + b_res for final CP-SAT!
        cand_all = [(r[0]["best"], r[1]) for r in b_res] + pool[:2]
        cand_all.sort(key=lambda z: z[0])
        f1_r, f1_tr = pol_fn(D, cand_all[0][1], total_secs=230.0, seed=base_seed + 303)
        f2_r, f2_tr = pol_fn(D, cand_all[1][1], total_secs=130.0, seed=base_seed + 404)
        print(f"[{now_s()}] [{name}] Stage B CP-SAT: top0 {cand_all[0][0]}->{f1_tr} | top1 {cand_all[1][0]}->{f2_tr}", flush=True)

        final_pool = [(f1_tr, f1_r), (f2_tr, f2_r)] + cand_all
        final_pool.sort(key=lambda z: z[0])
        final_tr, final_rows = final_pool[0]
        stage_b_best = final_tr
        pool = final_pool

    if os.path.exists(dp):
        os.remove(dp)

    is_win = (final_tr < ub)
    if is_win:
        out_xml = os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
    else:
        out_xml = os.path.join(tio.WORK_DIR, f"_chk_f1_{name}_{final_tr}.xml")
        # Save top 3 distinct schedules in `work/saved_fork1/` for Tabu / Beam backup!
        saved_cnt = 0
        seen_hashes = set()
        for tr_v, r_v in pool:
            sig = tuple(tuple(row) for row in r_v)
            if sig in seen_hashes:
                continue
            seen_hashes.add(sig)
            sp = os.path.join(SAVED_DIR, f"{name}_top{saved_cnt}_{tr_v}.sched")
            tio.write_sched_file(r_v, sp)
            saved_cnt += 1
            if saved_cnt >= 3:
                break

    tio.sched_to_robinx_xml(name, final_rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win and os.path.exists(out_xml):
        os.remove(out_xml)

    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "fork1",
        "name": name,
        "n": n,
        "target_ub": ub,
        "stage_a_ttsa": a_ttsa_best,
        "stage_a_final": stage_a_best,
        "final": final_tr,
        "win": is_win,
        "delta": gap,
        "delta_pct": gap_pct,
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": out_xml if is_win else None,
        "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"],
        "robinx": ver["robinx"],
        "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [{name}]: {final_tr} vs {ub} | {st_s} | {rec['wall_secs']:.1f}s ===", flush=True)
    return rec


def main():
    bmap = tio.load_board_map()
    out_jsonl = os.path.join(tio.LOGS_DIR, "fork1.jsonl")
    tio.log_pid("start", stage="fork1", targets=["CIRC32", "LINE20"])
    wins = 0
    for idx, nm in enumerate(["CIRC32", "LINE20"]):
        rec = run_fork1_instance(nm, bmap[nm], base_seed=9600000 + idx * 200003)
        if rec["win"]:
            wins += 1
        with open(out_jsonl, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    tio.log_pid("done", stage="fork1", wins=wins, count=2)
    print(f"\n[{now_s()}] === FORK 1 COMPLETE: {wins}/2 NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
