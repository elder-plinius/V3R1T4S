"""
Junction-19 Branch 1 (`scans/2026-11-28-ttp-charlie/run_j19_branch1.py`, ~1.5h max):
  1. `GAL28` (n=28, UB=74,985, prev=75,969 +1.31%): Multi-Tour 3D TSP (30 randomized 2-opt tours x 28 apex_pos
     = 840 exact v==0 P_3 starts!) -> top 6 distinct starts + Global SwapHomes -> 1,350s 6x ttsa_v4 + 180s CP-SAT.
  2. `NFL28` (n=28, UB=592,321, prev=605,211 +2.18%): Same Multi-Tour 2D TSP x 28 apex_pos P_3 -> 1,350s v4 + 180s CP-SAT.
  3. `GAL38` (n=38, UB=204,298, saved=207,331 +1.49%): 3x continuation from saved 207,331 + 3x fresh pure sh=3 (1,500s + 180s CP-SAT).
"""
from concurrent.futures import ThreadPoolExecutor
import datetime
import json
import os
import random
import subprocess
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import ttp_cpsat_polish as pol  # noqa: E402
import run_ttp_stage as rts  # noqa: E402
import staggered_p3 as sp3  # noqa: E402
import run_strike5 as rs5  # noqa: E402

TTSA_V4 = os.path.join(CHARLIE_DIR, "ttsa_v4")
SAVED_S5 = os.path.join(tio.WORK_DIR, "saved_strike5")
SAVED_J19B1 = os.path.join(tio.WORK_DIR, "saved_j19_b1")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "j19_branch1.jsonl")


def now_s():
    return datetime.datetime.now().strftime("%H:%M:%S")


def gen_diverse_2opt_tours(D, n: int, count: int = 30, seed: int = 42):
    """Generate `count` distinct 2-opt locally optimal TSP tours via randomized NN & random restarts."""
    rng = random.Random(seed)
    tours = []
    seen = set()

    # Always include the canonical deterministic tour first
    base_t, _, _ = rts._base_geo_cycle(D, n)

    def canonical_sig(t):
        i0 = t.index(0)
        rot = tuple(t[i0:] + t[:i0])
        rev = tuple([0] + list(reversed(rot[1:])))
        return min(rot, rev)

    seen.add(canonical_sig(base_t))
    tours.append(base_t)

    for att in range(count * 6):
        if len(tours) >= count:
            break
        if att % 2 == 0:
            # Randomized greedy nearest-neighbor (pick among top-2/3 nearest)
            start = rng.randrange(n)
            vis = {start}
            t = [start]
            while len(t) < n:
                u = t[-1]
                rem = sorted([j for j in range(n) if j not in vis], key=lambda j: D[(u, j)])
                nxt = rem[0] if (len(rem) == 1 or rng.random() < 0.7) else rem[1]
                vis.add(nxt)
                t.append(nxt)
        else:
            t = list(range(n))
            rng.shuffle(t)

        # Full 2-opt polish on closed ring
        improved = True
        while improved:
            improved = False
            for i in range(n):
                a, b = t[i], t[(i + 1) % n]
                for j in range(i + 2, n):
                    if i == 0 and j == n - 1:
                        continue
                    c, d = t[j], t[(j + 1) % n]
                    if D[(a, c)] + D[(b, d)] < D[(a, b)] + D[(c, d)]:
                        t[i + 1 : j + 1] = reversed(t[i + 1 : j + 1])
                        improved = True
                        break
                if improved:
                    break

        sig = canonical_sig(t)
        if sig not in seen:
            seen.add(sig)
            tours.append(t)
    return tours


def bank_or_save(name: str, rows, final_tr: int, ub: int):
    is_win = (final_tr < ub)
    out_xml = (
        os.path.join(tio.WINS_DIR, f"WIN_{name}_{final_tr}.xml")
        if is_win
        else os.path.join(tio.WORK_DIR, f"_chk_j19b1_{name}_{final_tr}.xml")
    )
    tio.sched_to_robinx_xml(name, rows, out_xml, contributor="V3R1T4S")
    ver = tio.verify_solution_xml(name, out_xml)
    assert ver["travel"] == final_tr
    if not is_win:
        if os.path.exists(out_xml):
            os.remove(out_xml)
        os.makedirs(SAVED_J19B1, exist_ok=True)
        tio.write_sched_file(rows, os.path.join(SAVED_J19B1, f"{name}_{final_tr}.sched"))
    return is_win, (out_xml if is_win else None), ver


def run_multitour_p3(name: str, binfo: dict, base_seed: int, ttsa_secs: float = 1350.0, cp_secs: float = 180.0):
    t0 = time.time()
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, f"_j19b1_{name}.dist")
    tio.write_dist_file(name, dp)

    tours = gen_diverse_2opt_tours(D, n, count=30, seed=base_seed)
    cands = []
    single_best = 10**18
    for ti, tr_ord in enumerate(tours):
        for ap in range(n):
            rows_0, tr_0, ok, _ = sp3.build_staggered_p3(D, n, apex_pos=ap, polish_swaphomes=False, custom_tour=tr_ord)
            if ok:
                if ti == 0 and tr_0 < single_best:
                    single_best = tr_0
                cands.append((tr_0, ti, ap, rows_0))
    cands.sort(key=lambda z: z[0])

    # Pick top 6 distinct tours/starts (at most 2 per tour for true geometric diversity!)
    picked = []
    tour_cnt = {}
    for tr_0, ti, ap, rows_0 in cands:
        if tour_cnt.get(ti, 0) >= 2:
            continue
        tour_cnt[ti] = tour_cnt.get(ti, 0) + 1
        picked.append((tr_0, ti, ap, rows_0))
        if len(picked) >= 6:
            break

    print(
        f"[{now_s()}] === J19-B1 [{name} n={n} UB={ub}]: {len(tours)} tours ({len(cands)} starts) | "
        f"single_tour_t0={single_best} -> multi_tour_t0={picked[0][0]} (gain={single_best - picked[0][0]:+d}) | "
        f"top6={[(z[0], f't{z[1]}_a{z[2]}') for z in picked]} ===",
        flush=True,
    )

    in_paths = []
    tags = []
    for wi, (tr_0, ti, ap, rows_0) in enumerate(picked):
        opt_r, opt_tr = pol.solve_global_swaphomes(D, rows_0, secs=2.5, workers=6)
        ip = os.path.join(tio.WORK_DIR, f"_j19b1_{name}_in{wi}.sched")
        tio.write_sched_file(opt_r, ip)
        in_paths.append(ip)
        tags.append(f"t{ti}_a{ap}:{opt_tr}")

    modes = [10, 11, 10, 11, 10, 11]
    print(f"[{now_s()}] [{name}] After SwapHomes: {tags} -> 6x ttsa_v4 ({ttsa_secs:.0f}s)...", flush=True)

    def rw(w_i):
        op = os.path.join(tio.WORK_DIR, f"_j19b1_{name}_w{w_i}.out")
        jp = os.path.join(tio.WORK_DIR, f"_j19b1_{name}_w{w_i}.json")
        if os.path.exists(op):
            os.remove(op)
        sd = base_seed + w_i * 10007
        subprocess.run([TTSA_V4, dp, f"{ttsa_secs:.1f}", str(sd), str(modes[w_i]), op, jp, in_paths[w_i]], check=True)
        return json.load(open(jp)), op, jp, tags[w_i]

    with ThreadPoolExecutor(max_workers=6) as ex:
        outs = list(ex.map(rw, range(6)))
    outs.sort(key=lambda z: z[0]["best"])
    res = [(z[0], tio.read_sched_file(z[1]), z[3]) for z in outs if z[0]["best"] > 0 and os.path.exists(z[1])]
    for _, op, jp, _ in outs:
        for p in (op, jp):
            if os.path.exists(p):
                os.remove(p)
    for ip in in_paths:
        if os.path.exists(ip):
            os.remove(ip)
    if os.path.exists(dp):
        os.remove(dp)

    v4_best = res[0][0]["best"]
    win_tag = res[0][2]
    print(
        f"[{now_s()}] [{name}] TTSA best={v4_best} ({v4_best - ub:+d}, via {win_tag}) "
        f"all={[(r[0]['best'], r[2].split(':')[0]) for r in res]} last_imp={res[0][0]['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s",
        flush=True,
    )
    if v4_best < ub:
        final_rows, final_tr = res[0][1], v4_best
    else:
        p1_r, _, p1_tr = pol.polish_schedule_cpsat(name, res[0][1], total_secs=cp_secs * 0.65, workers=6, seed=base_seed + 11)
        p2_r, _, p2_tr = pol.polish_schedule_cpsat(name, res[1][1], total_secs=cp_secs * 0.35, workers=6, seed=base_seed + 22)
        final_rows, final_tr = (p2_r, p2_tr) if p2_tr < p1_tr else (p1_r, p1_tr)
        print(f"[{now_s()}] [{name}] CP-SAT: {v4_best} -> {final_tr} ({final_tr - ub:+d})", flush=True)

    is_win, win_xml, ver = bank_or_save(name, final_rows, final_tr, ub)
    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "j19_branch1", "name": name, "n": n, "target_ub": ub,
        "single_t0": single_best, "multi_t0": picked[0][0], "best_src": win_tag,
        "final": final_tr, "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "last_imp_sec": round(res[0][0]["last_imp_sec"], 1),
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": win_xml, "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [J19-B1 {name}]: {final_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def run_gal38_push(binfo: dict, base_seed: int, ttsa_secs: float = 1500.0, cp_secs: float = 180.0):
    t0 = time.time()
    name = "GAL38"
    n = binfo["n"]
    ub = binfo["target_ub"]
    I = tio.TC.load(tio.inst_xml_path(name))
    D = I["D"]
    os.makedirs(tio.WORK_DIR, exist_ok=True)
    dp = os.path.join(tio.WORK_DIR, "_j19b1_GAL38.dist")
    tio.write_dist_file(name, dp)

    ckpt = os.path.join(SAVED_S5, "GAL38_207331.sched")
    in_paths = [ckpt, ckpt, ckpt]
    tmp_in = []
    for fi in range(3):
        sw_r = rts.build_fresh_sweep_seed(name, D, n, 1)
        fp = os.path.join(tio.WORK_DIR, f"_j19b1_GAL38_fr{fi}.sched")
        tio.write_sched_file(sw_r, fp)
        in_paths.append(fp)
        tmp_in.append(fp)

    print(f"[{now_s()}] === J19-B1 [GAL38 n=38 UB={ub}]: 3x ckpt (207,331) + 3x fresh sh=3 ({ttsa_secs:.0f}s) ===", flush=True)
    res = rs5.run_v4_batch(dp, name, "J19G38", in_paths, [10, 11, 11, 10, 10, 11], secs=ttsa_secs, base_seed=base_seed)
    for fp in tmp_in:
        if os.path.exists(fp):
            os.remove(fp)
    if os.path.exists(dp):
        os.remove(dp)

    v4_best = res[0][0]["best"]
    print(f"[{now_s()}] [GAL38] TTSA best={v4_best} ({v4_best - ub:+d}) all={[r[0]['best'] for r in res]} last_imp={res[0][0]['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s", flush=True)
    if v4_best < ub:
        final_rows, final_tr = res[0][1], v4_best
    else:
        p1_r, _, p1_tr = pol.polish_schedule_cpsat(name, res[0][1], total_secs=cp_secs * 0.65, workers=6, seed=base_seed + 11)
        p2_r, _, p2_tr = pol.polish_schedule_cpsat(name, res[1][1], total_secs=cp_secs * 0.35, workers=6, seed=base_seed + 22)
        final_rows, final_tr = (p2_r, p2_tr) if p2_tr < p1_tr else (p1_r, p1_tr)
        print(f"[{now_s()}] [GAL38] CP-SAT: {v4_best} -> {final_tr} ({final_tr - ub:+d})", flush=True)

    is_win, win_xml, ver = bank_or_save(name, final_rows, final_tr, ub)
    gap = final_tr - ub
    gap_pct = round(100.0 * gap / ub, 3)
    rec = {
        "tag": "j19_branch1", "name": name, "n": n, "target_ub": ub,
        "final": final_tr, "win": is_win, "delta": gap, "delta_pct": gap_pct,
        "last_imp_sec": round(res[0][0]["last_imp_sec"], 1),
        "wall_secs": round(time.time() - t0, 1),
        "win_xml": win_xml, "sha256": ver["sha256"] if is_win else None,
        "ttp_check": ver["ttp_check"], "robinx": ver["robinx"], "diff_pct": ver["diff_pct"],
    }
    st_s = f"*** BANKED WORLD RECORD ({gap:+d}, {gap_pct:+.2f}%) ***" if is_win else f"miss ({gap:+d}, {gap_pct:+.2f}%)"
    print(f"[{now_s()}] === RESULT [J19-B1 GAL38]: {final_tr} vs {ub} | {st_s} | diff={ver['diff_pct']:.1f}% | {rec['wall_secs']:.1f}s ===\n", flush=True)
    return rec


def main():
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="j19_branch1", targets=["GAL28", "NFL28", "GAL38"])
    wins = 0
    for rec in [
        run_multitour_p3("GAL28", bmap["GAL28"], 610001),
        run_multitour_p3("NFL28", bmap["NFL28"], 620001),
        run_gal38_push(bmap["GAL38"], 630001),
    ]:
        if rec["win"]:
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    el_h = (time.time() - t0) / 3600.0
    tio.log_pid("done", stage="j19_branch1", wins=wins, count=3, elapsed_hours=round(el_h, 2))
    print(f"[{now_s()}] === J19 BRANCH 1 COMPLETE ({el_h:.2f}h): {wins}/3 NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
