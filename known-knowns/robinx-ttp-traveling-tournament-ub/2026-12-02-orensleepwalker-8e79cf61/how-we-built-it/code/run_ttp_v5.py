"""
TTP-v5 Dual-Engine Runner (`TTP-v5-Small` for 1B & `TTP-v5-Large` for 1A + 1C)
(`scans/2026-11-28-ttp-charlie/run_ttp_v5.py`)

Key upgrades over TTP-v4:
  1. De-Synchronized / Boustrophedon Initializers (`sw != -1` ALWAYS):
     - Breaks the Prime `n - 1` polygon lock at `t = 0` (`85%-98%` PartialSwap mobility even for prime 17, 19, 23, 29, 31, 37!).
     - Eliminates Half-1/Half-2 mirror clash via reversed-direction / multi-transposed Half-2 permutations.
  2. Unshackled Strategic-Oscillation TTSA (`ttsa_v5` modes 20/21/22/2) with dynamic `v_cap = max(14, n/2)`
     and excess short-trip biased sampling.
  3. Interleaved Ping-Pong `TTSA <-> CP-SAT` cycles (`polish_v5_small` with `k = n - 2 / n` + `paired_rounds`;
     `polish_v5_large` with worst-team `k`-team + `paired_rounds`).
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import os
import random
import subprocess
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_v5 as pol5  # noqa: E402
import run_ttp_stage as rts  # noqa: E402

TTSA_V5_BIN = os.path.join(CHARLIE_DIR, "ttsa_v5")

STEP0_SMALL = ["LINE10", "LINE12", "INCR12"]
STEP0_LARGE = ["CIRC38", "LINE20", "BRA24", "LINE28"]


def build_desync_seed(name: str, D, n: int, cfg_idx: int, seed: int):
    """
    Build a 100% fresh de-synchronized geographic schedule (`v == 0` via Global SwapHomes).
    NEVER uses identical Half-1/Half-2 polygon (`sw = -1`), guaranteeing immediate PartialSwap mobility
    even when `n - 1` is prime!
    """
    rng = random.Random(seed + cfg_idx * 997)
    hR = n - 1
    R = 2 * hR
    base_ord, is_1d, is_circ = rts._base_geo_cycle(D, n)

    if is_1d:
        use_end = False if name.startswith("INCR") else (cfg_idx in (0, 2))
        p1 = (base_ord[:-1] + [base_ord[-1]]) if use_end else (base_ord[1:] + [base_ord[0]])
    else:
        rot = (cfg_idx * max(1, n // 5)) % n
        p1 = [base_ord[(rot + 1 + k) % n] for k in range(n - 1)] + [base_ord[rot]]

    # Half 2 permutation `p2`: ALWAYS structurally distinct from `p1`!
    p2 = list(p1)
    if cfg_idx == 0:
        # Boustrophedon (pendulum): reverse Half-2 sweep + 2 local adjacent swaps!
        rev_h2 = True
        n_swaps = max(2, n // 8)
    elif cfg_idx == 1:
        # Forward Half-2 + multi-disjoint local swaps (breaks Z_p into small components!)
        rev_h2 = False
        n_swaps = max(2, n // 6)
    elif cfg_idx == 2:
        # Canonical Kirkman step=1 sweep + 3 local swaps in Half 2!
        rev_h2 = False
        n_swaps = max(3, n // 5)
    elif cfg_idx == 3:
        # Reversed Half-2 + apex swap with adjacent city!
        rev_h2 = True
        p2[n - 1], p2[0] = p2[0], p2[n - 1]
        n_swaps = max(2, n // 7)
    else:
        # Shifted local pair swaps across the whole line/ring
        rev_h2 = (cfg_idx % 2 == 1)
        n_swaps = max(3, n // 4)

    # Apply disjoint adjacent transpositions on p2[0..n-2]
    stride = max(2, (n - 1) // max(1, n_swaps))
    offset = rng.randrange(max(1, stride))
    swapped = 0
    for k in range(offset, n - 2, stride):
        p2[k], p2[k + 1] = p2[k + 1], p2[k]
        swapped += 1
        if swapped >= n_swaps:
            break
    if swapped == 0 and n >= 4:
        p2[1], p2[2] = p2[2], p2[1]

    step1 = 1 if (cfg_idx == 2) else (n // 2)
    step2 = (hR - step1) % hR if rev_h2 else step1
    if step2 == 0:
        step2 = step1

    sh_pref = [2, 3, max(2, hR - 2), 4, max(2, hR // 3)][cfg_idx % 5]

    for attempt in range(hR):
        cur_sh = (sh_pref + attempt) % hR
        if cur_sh == 0:
            continue
        fh = {}
        rows = [[0] * R for _ in range(n)]
        for s in range(hR):
            r = (s * step1) % hR
            for k in range(n // 2):
                a = (n - 1) if k == 0 else (r + k) % hR
                b = r if k == 0 else (r - k + hR) % hR
                x, y = p1[a], p1[b]
                rows[x][s] = y + 1
                rows[y][s] = -(x + 1)
                fh[min(x, y), max(x, y)] = x
        for s in range(hR):
            r = (((s + cur_sh) % hR) * step2) % hR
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
        opt_rows, _ = pol5.solve_global_swaphomes(D, rows, secs=2.5, workers=6)
        return opt_rows
    return rows


def _run_v5_worker(args):
    dist_txt, secs, seed, mode, in_sched, sched_out, json_out = args
    cmd = [TTSA_V5_BIN, dist_txt, f"{secs:.2f}", str(seed), str(mode), sched_out, json_out]
    if in_sched:
        cmd.append(in_sched)
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"ttsa_v5 failed (rc={proc.returncode}): {proc.stderr[-300:]}")
    st = json.load(open(json_out))
    return st, sched_out


def solve_v5_instance(
    name: str,
    binfo: dict,
    engine: str,
    total_secs: float,
    base_seed: int,
    tag: str,
    ckpt_in: str = None,
    ckpt_out: str = None,
):
    """
    Unified TTP-v5 solver:
      - engine == 'small': TTP-v5-Small (1B, n=10..16) -> 2 ping-pong cycles of TTSA-v5 + exact k=n-2/n & paired_rounds CP-SAT!
      - engine == 'large': TTP-v5-Large (1A+1C, n=18..40) -> 2 ping-pong cycles of de-synced unshackled TTSA-v5 <-> CP-SAT!
    """
    t0 = time.time()
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    os.makedirs(tio.WINS_DIR, exist_ok=True)
    os.makedirs(tio.LOGS_DIR, exist_ok=True)

    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    n = binfo["n"]
    dist_txt = os.path.join(tio.WORK_DIR, f"{name}_{tag}.dist")
    tio.write_dist_file(name, dist_txt)

    # Split wall budget across 2 interleaved ping-pong cycles:
    if engine == "small":
        c1_ttsa = total_secs * 0.22
        c1_cp = total_secs * 0.33
        c2_ttsa = total_secs * 0.12
        c2_cp = total_secs * 0.33
    else:
        c1_ttsa = total_secs * 0.42
        c1_cp = total_secs * 0.16
        c2_ttsa = total_secs * 0.26
        c2_cp = total_secs * 0.16

    use_ckpt = bool(ckpt_in and os.path.exists(ckpt_in))
    cleanup_paths = [dist_txt]

    def run_ttsa_wave(wave_tag: str, secs: float, seed_off: int, warm_rows_list: list):
        tasks = []
        for w_i in range(6):
            sd = base_seed + seed_off + w_i * 10007
            sp = os.path.join(tio.WORK_DIR, f"{name}_{tag}_{wave_tag}_w{w_i}.sched")
            jp = os.path.join(tio.WORK_DIR, f"{name}_{tag}_{wave_tag}_w{w_i}.json")
            cleanup_paths.extend([sp, jp])
            if os.path.exists(sp):
                os.remove(sp)

            if w_i < len(warm_rows_list):
                ip = os.path.join(tio.WORK_DIR, f"{name}_{tag}_{wave_tag}_in{w_i}.sched")
                tio.write_sched_file(warm_rows_list[w_i], ip)
                cleanup_paths.append(ip)
                mode = (22 if w_i % 2 == 0 else 20)
                tasks.append((dist_txt, secs, sd, mode, ip, sp, jp))
            else:
                if engine == "small":
                    if w_i % 2 == 0:
                        sw_rows = build_desync_seed(name, D, n, w_i, sd)
                        ip = os.path.join(tio.WORK_DIR, f"{name}_{tag}_{wave_tag}_in{w_i}.sched")
                        tio.write_sched_file(sw_rows, ip)
                        cleanup_paths.append(ip)
                        tasks.append((dist_txt, secs, sd, 20, ip, sp, jp))
                    else:
                        tasks.append((dist_txt, secs, sd, 2, None, sp, jp))
                else:
                    # Large engine: diverse unshackled modes 20/21/22 + 1 random melt mode 2
                    if w_i < 5:
                        sw_rows = build_desync_seed(name, D, n, w_i, sd)
                        ip = os.path.join(tio.WORK_DIR, f"{name}_{tag}_{wave_tag}_in{w_i}.sched")
                        tio.write_sched_file(sw_rows, ip)
                        cleanup_paths.append(ip)
                        mode = (20, 20, 21, 21, 22)[w_i]
                        tasks.append((dist_txt, secs, sd, mode, ip, sp, jp))
                    else:
                        tasks.append((dist_txt, secs, sd, 2, None, sp, jp))

        with ProcessPoolExecutor(max_workers=6) as ex:
            outs = list(ex.map(_run_v5_worker, tasks))
        valids = [(st, sp) for st, sp in outs if st["best"] > 0 and os.path.exists(sp)]
        if not valids:
            raise RuntimeError(f"[{name}] Zero feasible schedules in {wave_tag}!")
        valids.sort(key=lambda z: z[0]["best"])
        return valids

    # --- CYCLE 1 ---
    init_warm = []
    if use_ckpt:
        ck_rows = tio.read_sched_file(ckpt_in)
        init_warm = [ck_rows, ck_rows]

    c1_outs = run_ttsa_wave("c1", c1_ttsa, 0, init_warm)
    c1_ttsa_best = c1_outs[0][0]["best"]
    c1_psr = round(sum(st["psr_pct"] for st, _ in c1_outs) / len(c1_outs), 1)
    c1_pst = round(sum(st["pst_pct"] for st, _ in c1_outs) / len(c1_outs), 1)

    pol_fn = pol5.polish_v5_small if engine == "small" else pol5.polish_v5_large
    r1_in = tio.read_sched_file(c1_outs[0][1])
    c1_rows, _, c1_tr = pol_fn(name, r1_in, total_secs=c1_cp, workers=6, seed=base_seed + 11)
    c1_cp_gain = c1_ttsa_best - c1_tr

    # --- CYCLE 2 (Ping-Pong: feed Cycle 1 CP-SAT winner + 2nd best back into TTSA-v5 -> final CP-SAT!) ---
    r2_alt = tio.read_sched_file(c1_outs[1][1]) if len(c1_outs) >= 2 else c1_rows
    c2_warm = [c1_rows, c1_rows, r2_alt] if engine == "large" else [c1_rows, c1_rows]
    c2_outs = run_ttsa_wave("c2", c2_ttsa, 500003, c2_warm)
    c2_ttsa_best = c2_outs[0][0]["best"]
    c2_in = tio.read_sched_file(c2_outs[0][1])
    if c1_tr < c2_ttsa_best:
        c2_in = c1_rows
        c2_ttsa_best = c1_tr
    final_rows, _, final_tr = pol_fn(name, c2_in, total_secs=c2_cp, workers=6, seed=base_seed + 29)
    if c1_tr < final_tr:
        final_rows, final_tr = c1_rows, c1_tr

    # Persist monotonic checkpoint if requested
    if ckpt_out:
        os.makedirs(os.path.dirname(ckpt_out), exist_ok=True)
        save_it = True
        if os.path.exists(ckpt_out):
            try:
                if pol5.eval_sched_travel(D, tio.read_sched_file(ckpt_out)) <= final_tr:
                    save_it = False
            except Exception:
                save_it = True
        if save_it:
            tmp_p = ckpt_out + ".tmp"
            tio.write_sched_file(final_rows, tmp_p)
            os.replace(tmp_p, ckpt_out)

    # Clean up scratch files immediately
    for p in set(cleanup_paths):
        if os.path.exists(p):
            os.remove(p)

    target_ub = binfo["target_ub"]
    is_win = (final_tr < target_ub)
    out_xml = os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml") if is_win else os.path.join(tio.WORK_DIR, f"_chk5_{name}_{final_tr}.xml")
    tio.sched_to_robinx_xml(name, final_rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win and os.path.exists(out_xml):
        os.remove(out_xml)

    gap = final_tr - target_ub
    gap_pct = round(100.0 * gap / target_ub, 3)
    rec = {
        "tag": tag,
        "engine": f"v5_{engine}",
        "name": name,
        "n": n,
        "target_ub": target_ub,
        "c1_ttsa": c1_ttsa_best,
        "c1_cp": c1_tr,
        "c2_ttsa": c2_ttsa_best,
        "final": final_tr,
        "c1_cp_gain": c1_cp_gain,
        "c2_cp_gain": c2_ttsa_best - final_tr,
        "psr_pct": c1_psr,
        "pst_pct": c1_pst,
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
    st_s = f"*** FULL WIN ({gap:+d}) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(
        f"[{tag} {engine:5s} {name:7s} n={n:2d}] target={target_ub:7d} | "
        f"c1:{c1_ttsa_best}->{c1_tr} | c2:{c2_ttsa_best}->{final_tr} | {st_s} | "
        f"mob(PSR={c1_psr:.0f}%,PST={c1_pst:.0f}%) diff={ver['diff_pct']:.0f}% | {rec['wall_secs']:.1f}s",
        flush=True,
    )
    return rec


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--preset", choices=["step0", "custom"], required=True)
    parser.add_argument("--engine", choices=["small", "large"], default="large")
    parser.add_argument("--instances", type=str, default="")
    parser.add_argument("--secs", type=float, default=240.0)
    parser.add_argument("--seed", type=int, default=5500001)
    parser.add_argument("--tag", type=str, default="v5_run")
    parser.add_argument("--out-jsonl", type=str, required=True)
    args = parser.parse_args()

    bmap = tio.load_board_map()
    tio.log_pid("start", stage=args.tag, preset=args.preset)
    wins = 0

    if args.preset == "step0":
        jobs = [(nm, "small", 180.0) for nm in STEP0_SMALL] + [(nm, "large", 240.0) for nm in STEP0_LARGE]
    else:
        names = [x.strip() for x in args.instances.split(",") if x.strip()]
        jobs = [(nm, args.engine, args.secs) for nm in names]

    for idx, (nm, eng, sc) in enumerate(jobs):
        rec = solve_v5_instance(nm, bmap[nm], engine=eng, total_secs=sc, base_seed=args.seed + idx * 100003, tag=args.tag)
        if rec["win"]:
            wins += 1
        with open(args.out_jsonl, "a") as jf:
            jf.write(json.dumps(rec) + "\n")

    tio.log_pid("done", stage=args.tag, wins=wins, count=len(jobs))
    print(f"=== [{args.tag}] Finished {len(jobs)} instances: {wins}/{len(jobs)} FULL WINS ===", flush=True)


if __name__ == "__main__":
    main()
