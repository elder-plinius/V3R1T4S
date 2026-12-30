#!/usr/bin/env python3
"""
Branch 5.1b: Multi-Trajectory LNS + Post-LNS Konig Merge + Warm EvoMWIS Tunneling +
Global Clique-Compressed CP-SAT Polish on the final 3 railway-timetabling targets:
  8e1a344085 (bkc=73906,  prior=73910,  +4)
  f980ce9d08 (bkc=116348, prior=116349, +1)
  e261b085f6 (bkc=152915, prior=152924, +9)

Silent (no Telegram), RLIMIT_CORE=(0, 0), cleans work/.
"""
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import os
import re
import resource
import shutil
import subprocess
import sys
import time
import uuid

import anytime_common as ac
import global_cpsat_polish as gcp
import mwis_cpsat_lns_v3 as lns3

CHARLIE_DIR = ac.CHARLIE_DIR
WORK_DIR = os.path.join(CHARLIE_DIR, "work")
MWIS_V2_BIN = os.path.join(CHARLIE_DIR, "mwis_solver_v2")

PRIOR_51B = {
    "8e1a344085": 73910,
    "f980ce9d08": 116349,
    "e261b085f6": 152924,
}

RESULT_RE = re.compile(
    r"RESULT\s+cost=(\d+)\s+is_w=(\d+)\s+orig_v=(\d+)\s+orig_e=(\d+)\s+"
    r"kern_v=(\d+)\s+kern_e=(\d+)\s+merges=(\d+)\s+merge_gains=(\d+)\s+iters=(\d+)\s+secs=([0-9.]+)"
)


def is_won(rec: dict) -> bool:
    b = ac.best_banked_cost(rec["hash"])
    return b is not None and b < int(rec["best_known_cost"])


def load_51b_targets() -> list[dict]:
    with open(os.path.join(CHARLIE_DIR, "triage_open.json")) as f:
        triage = json.load(f)["eligible_open"]
    out = []
    for r in triage:
        h10 = r["hash"][:10]
        if h10 in PRIOR_51B:
            out.append({
                "h10": h10,
                "hash": r["hash"],
                "family": r["family"],
                "category": r.get("category"),
                "best_known_cost": int(r["best_known_cost"]),
                "prior_best": PRIOR_51B[h10],
                "nc": int(r["tot_clauses"]),
                "nv": int(r["vars"]),
                "path": os.path.abspath(os.path.join(CHARLIE_DIR, "inst", f"{r['hash']}.wcnf.xz")),
            })
    out.sort(key=lambda x: (x["nc"], x["h10"]))
    return out


def run_v2_seed(rec: dict, secs: int, seed: int, kprefix: str, warm_ksol: str | None = None, mem_mb: int = 3500) -> dict:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    h, fam, bkc = rec["hash"], rec["family"], int(rec["best_known_cost"])
    lbl_prefix = "mwis_v2_warm" if warm_ksol else "mwis_v2"
    label = f"{lbl_prefix}_{secs}s_s{seed}"
    out_sol = os.path.join(WORK_DIR, f"{rec['h10']}_{label}_{os.getpid()}_{uuid.uuid4().hex[:6]}.sol")
    t0 = time.time()

    def _lim():
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        lim = mem_mb * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))

    try:
        warm_flag = f"--warm-ksol '{warm_ksol}'" if warm_ksol else ""
        cmd = (
            f"ulimit -c 0 && xzcat '{rec['path']}' | '{MWIS_V2_BIN}' "
            f"--secs {secs} --seed {seed} {warm_flag} --out '{out_sol}' --dump-kernel '{kprefix}'"
        )
        p = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True, timeout=secs + 120, preexec_fn=_lim)
        dt = time.time() - t0
        m = RESULT_RE.search(p.stdout or "")
        if p.returncode != 0 or not m or not os.path.exists(out_sol):
            return {
                "h10": rec["h10"], "hash": h, "family": fam, "solver": label, "seed": seed,
                "bkc": bkc, "cost": None, "status": f"ERR(rc={p.returncode})",
                "stderr": (p.stderr or "")[-300:], "secs": round(dt, 2), "banked": False,
            }
        cost_rep = int(m.group(1))
        is_w = int(m.group(2))
        ver = ac.verify_and_bank(rec, out_sol, label, dt)
        if ver is None:
            return {
                "h10": rec["h10"], "hash": h, "family": fam, "solver": label, "seed": seed,
                "bkc": bkc, "cost": None, "status": "INVALID", "secs": round(dt, 2), "banked": False,
            }
        ver["h10"] = rec["h10"]
        ver["seed"] = seed
        ver["is_w"] = is_w
        ver["total_soft_w"] = cost_rep + is_w
        ver["orig_v"] = int(m.group(3))
        ver["orig_e"] = int(m.group(4))
        ver["kern_v"] = int(m.group(5))
        ver["kern_e"] = int(m.group(6))
        ver["merges"] = int(m.group(7))
        ver["merge_gains"] = int(m.group(8))
        ver["iters"] = int(m.group(9))
        ver["kprefix"] = kprefix
        ver["status"] = "WIN" if ver["cost"] < bkc else ("TIE" if ver["cost"] == bkc else "FEAS")
        return ver
    except Exception as e:
        return {
            "h10": rec["h10"], "hash": h, "family": fam, "solver": label, "seed": seed,
            "bkc": bkc, "cost": None, "status": f"ERR:{e}", "secs": round(time.time() - t0, 2), "banked": False,
        }
    finally:
        if os.path.exists(out_sol):
            try:
                os.remove(out_sol)
            except OSError:
                pass


def run_v2_merge(rec: dict, ksol_paths: list[str], out_prefix: str, label: str) -> dict:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    h, fam, bkc = rec["hash"], rec["family"], int(rec["best_known_cost"])
    out_sol = os.path.join(WORK_DIR, f"{rec['h10']}_{label}_{os.getpid()}_{uuid.uuid4().hex[:6]}.sol")
    t0 = time.time()
    try:
        arg = ",".join(ksol_paths)
        cmd = f"ulimit -c 0 && xzcat '{rec['path']}' | '{MWIS_V2_BIN}' --merge-ksols '{arg}' --dump-kernel '{out_prefix}' --out '{out_sol}'"
        p = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True, timeout=180)
        dt = time.time() - t0
        m = RESULT_RE.search(p.stdout or "")
        if p.returncode != 0 or not m or not os.path.exists(out_sol):
            return {
                "h10": rec["h10"], "hash": h, "family": fam, "solver": label,
                "bkc": bkc, "cost": None, "status": f"ERR(rc={p.returncode})",
                "stderr": (p.stderr or "")[-300:], "secs": round(dt, 2), "banked": False,
            }
        cost_rep = int(m.group(1))
        is_w = int(m.group(2))
        ver = ac.verify_and_bank(rec, out_sol, label, dt)
        if ver is None:
            return {
                "h10": rec["h10"], "hash": h, "family": fam, "solver": label,
                "bkc": bkc, "cost": None, "status": "INVALID", "secs": round(dt, 2), "banked": False,
            }
        ver["h10"] = rec["h10"]
        ver["is_w"] = is_w
        ver["total_soft_w"] = cost_rep + is_w
        ver["merges"] = int(m.group(7))
        ver["merge_gains"] = int(m.group(8))
        ver["status"] = "WIN" if ver["cost"] < bkc else ("TIE" if ver["cost"] == bkc else "FEAS")
        return ver
    finally:
        if os.path.exists(out_sol):
            try:
                os.remove(out_sol)
            except OSError:
                pass


def run_lns_v3_worker(
    rec: dict,
    total_soft_w: int,
    kprefix: str,
    in_ksol: str,
    out_ksol: str,
    secs: int,
    seed: int,
    perturb_pct: float,
) -> dict:
    return lns3.polish_kernel_lns_v3(
        rec=rec,
        total_soft_w=total_soft_w,
        kprefix=kprefix,
        in_ksol_path=in_ksol,
        out_ksol_path=out_ksol,
        secs=secs,
        threads=3,
        seed=seed,
        work_dir=WORK_DIR,
        perturb_pct=perturb_pct,
    )


def main() -> int:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    os.makedirs(WORK_DIR, exist_ok=True)
    os.makedirs(ac.LOGS_DIR, exist_ok=True)

    targets = load_51b_targets()
    if "--check" in sys.argv:
        assert len(targets) == 3, f"expected 3 targets, got {len(targets)}"
        print("CHECK_OK Branch 5.1b targets=", [(t["h10"], t["best_known_cost"], t["prior_best"]) for t in targets])
        return 0

    t0 = time.time()
    by_h10 = {t["h10"]: t for t in targets}
    track = {
        t["h10"]: {
            "h10": t["h10"], "hash": t["hash"], "family": t["family"], "category": t["category"],
            "bkc": t["best_known_cost"], "prior_best": t["prior_best"],
            "total_soft_w": None, "orig_v": None, "kern_v": None,
            "stage1_seeds": {},
            "stage1_roundA_post_lns": {},
            "stage1_roundA_merge": None,
            "stage1_roundB_post_lns": {},
            "stage1_roundB_merge": None,
            "stage2_warm_seeds": {},
            "stage2_lns_cost": None,
            "stage2_best": None,
            "stage3_global_cpsat": None,
            "best_cost": None, "best_solver": None,
            "won": is_won(t), "newly_won": False, "tie": False, "strict_impr": False,
            "attempts": [],
        }
        for t in targets
    }
    wins_new = []
    jsonl_path = os.path.join(ac.LOGS_DIR, "j11_branch5_1b.jsonl")
    summary_path = os.path.join(ac.LOGS_DIR, "j11_branch5_1b_summary.json")

    def note_res(h10: str, res: dict, stage_lbl: str) -> None:
        res["stage"] = stage_lbl
        item = track[h10]
        item["attempts"].append(res)
        c = res.get("cost")
        if c is not None and (item["best_cost"] is None or c < item["best_cost"]):
            item["best_cost"] = c
            item["best_solver"] = res["solver"]
        if res.get("banked"):
            if not item["newly_won"]:
                wins_new.append(res)
            item["won"] = True
            item["newly_won"] = True

    try:
        with open(jsonl_path, "w") as jfo:
            # === Stage 1A: 3 independent 120s EvoMWIS seeds per target (3x parallel) ===
            seeds_1a = [5121, 5122, 5123]
            jobs_1a = [(rec, s) for s in seeds_1a for rec in targets]
            print(f"[{ac.now_s()}] [5.1b Stage 1 Seeds] Launching 9x 120s mwis_solver_v2 jobs (@3x/3500MB)...", flush=True)
            seed_ksols = {t["h10"]: {} for t in targets}

            with ProcessPoolExecutor(max_workers=3) as ex:
                futs = {}
                for rec, s in jobs_1a:
                    kp = os.path.join(WORK_DIR, f"{rec['h10']}_s1_{s}")
                    futs[ex.submit(run_v2_seed, rec, 120, s, kp, None, 3500)] = (rec["h10"], s)
                for fut in as_completed(futs):
                    h10, s = futs[fut]
                    res = fut.result()
                    kp = res.pop("kprefix", None)
                    item = track[h10]
                    if res.get("total_soft_w") and item["total_soft_w"] is None:
                        item["total_soft_w"] = res["total_soft_w"]
                        item["orig_v"] = res.get("orig_v")
                        item["kern_v"] = res.get("kern_v")
                    if res.get("cost") is not None:
                        item["stage1_seeds"][f"s{s}"] = res["cost"]
                        if kp and os.path.exists(kp + ".kgraph"):
                            base_kp = os.path.join(WORK_DIR, f"{h10}_base")
                            if not os.path.exists(base_kp + ".kgraph"):
                                shutil.copyfile(kp + ".kgraph", base_kp + ".kgraph")
                            os.remove(kp + ".kgraph")
                        if kp and os.path.exists(kp + ".ksol"):
                            seed_ksols[h10][s] = kp + ".ksol"
                    note_res(h10, res, "S1_SEED")
                    jfo.write(json.dumps(res) + "\n")
                    jfo.flush()
                    print(f"[{ac.now_s()}] [5.1b S1 Seed] {h10} s{s} -> cost={res.get('cost')} ({res.get('secs')}s)", flush=True)

            # === Stage 1 Round A: LNS v3 (300s) on trajectories 1..3 + Post-LNS Konig Merge ===
            rem_rA = [rec for rec in targets if not is_won(rec)]
            if rem_rA:
                jobs_rA = [(rec, s) for rec in rem_rA for s in seeds_1a if s in seed_ksols[rec["h10"]]]
                print(f"[{ac.now_s()}] [5.1b Stage 1 Round A] Launching {len(jobs_rA)} LNS v3 (300s @2x3w)...", flush=True)
                rA_ksols = {r["h10"]: [] for r in rem_rA}
                with ProcessPoolExecutor(max_workers=2) as ex:
                    futs = {}
                    for rec, s in jobs_rA:
                        h10 = rec["h10"]
                        base_kp = os.path.join(WORK_DIR, f"{h10}_base")
                        in_ks = seed_ksols[h10][s]
                        out_ks = os.path.join(WORK_DIR, f"{h10}_rA_{s}.ksol")
                        futs[ex.submit(run_lns_v3_worker, rec, track[h10]["total_soft_w"], base_kp, in_ks, out_ks, 300, s, 0.0)] = (h10, s)
                    for fut in as_completed(futs):
                        h10, s = futs[fut]
                        res = fut.result()
                        ks_p = res.pop("ksol_path", None)
                        if res.get("cost") is not None:
                            track[h10]["stage1_roundA_post_lns"][f"s{s}"] = res["cost"]
                            if ks_p and os.path.exists(ks_p):
                                rA_ksols[h10].append((res["cost"], ks_p))
                        note_res(h10, res, "S1_ROUNDA_LNS")
                        jfo.write(json.dumps(res) + "\n")
                        jfo.flush()
                        print(f"[{ac.now_s()}] [5.1b R-A LNS] {h10} s{s} -> {res['status']} cost={res.get('cost')} (imprs={res.get('improvements')}, {res.get('secs')}s)", flush=True)

                for rec in rem_rA:
                    h10 = rec["h10"]
                    ks_list = sorted(rA_ksols[h10], key=lambda x: x[0])
                    if not ks_list:
                        continue
                    m_pref = os.path.join(WORK_DIR, f"{h10}_roundA_best")
                    m_res = run_v2_merge(rec, [x[1] for x in ks_list], m_pref, "b51b_roundA_konig_merge")
                    track[h10]["stage1_roundA_merge"] = m_res.get("cost")
                    note_res(h10, m_res, "S1_ROUNDA_MERGE")
                    jfo.write(json.dumps(m_res) + "\n")
                    jfo.flush()
                    print(
                        f"[{ac.now_s()}] [5.1b R-A MERGE] {h10} -> {m_res['status']} cost={m_res.get('cost')} "
                        f"(best_traj={ks_list[0][0]}, bkc={rec['best_known_cost']}, mgain={m_res.get('merge_gains')})",
                        flush=True,
                    )

            # === Stage 1 Round B: 5% Perturb + LNS v3 (300s, 3 trajectories) + Post-LNS Konig Merge ===
            rem_rB = [rec for rec in targets if not is_won(rec) and os.path.exists(os.path.join(WORK_DIR, f"{rec['h10']}_roundA_best.ksol"))]
            if rem_rB:
                seeds_rB = [5224, 5225, 5226]
                jobs_rB = [(rec, s) for rec in rem_rB for s in seeds_rB]
                print(f"[{ac.now_s()}] [5.1b Stage 1 Round B] Launching {len(jobs_rB)} perturbed (5%) LNS v3 (300s @2x3w)...", flush=True)
                rB_ksols = {r["h10"]: [] for r in rem_rB}
                with ProcessPoolExecutor(max_workers=2) as ex:
                    futs = {}
                    for rec, s in jobs_rB:
                        h10 = rec["h10"]
                        base_kp = os.path.join(WORK_DIR, f"{h10}_base")
                        in_ks = os.path.join(WORK_DIR, f"{h10}_roundA_best.ksol")
                        out_ks = os.path.join(WORK_DIR, f"{h10}_rB_{s}.ksol")
                        futs[ex.submit(run_lns_v3_worker, rec, track[h10]["total_soft_w"], base_kp, in_ks, out_ks, 300, s, 0.05)] = (h10, s)
                    for fut in as_completed(futs):
                        h10, s = futs[fut]
                        res = fut.result()
                        ks_p = res.pop("ksol_path", None)
                        if res.get("cost") is not None:
                            track[h10]["stage1_roundB_post_lns"][f"s{s}"] = res["cost"]
                            if ks_p and os.path.exists(ks_p):
                                rB_ksols[h10].append((res["cost"], ks_p))
                        note_res(h10, res, "S1_ROUNDB_LNS")
                        jfo.write(json.dumps(res) + "\n")
                        jfo.flush()
                        print(f"[{ac.now_s()}] [5.1b R-B LNS] {h10} s{s} -> {res['status']} cost={res.get('cost')} (imprs={res.get('improvements')}, {res.get('secs')}s)", flush=True)

                for rec in rem_rB:
                    h10 = rec["h10"]
                    rA_ks = os.path.join(WORK_DIR, f"{h10}_roundA_best.ksol")
                    all_ks = [rA_ks] + [x[1] for x in sorted(rB_ksols[h10], key=lambda x: x[0])]
                    m_pref = os.path.join(WORK_DIR, f"{h10}_stage1_best")
                    m_res = run_v2_merge(rec, all_ks, m_pref, "b51b_roundB_konig_merge")
                    track[h10]["stage1_roundB_merge"] = m_res.get("cost")
                    note_res(h10, m_res, "S1_ROUNDB_MERGE")
                    jfo.write(json.dumps(m_res) + "\n")
                    jfo.flush()
                    print(
                        f"[{ac.now_s()}] [5.1b R-B MERGE] {h10} -> {m_res['status']} cost={m_res.get('cost')} "
                        f"(bkc={rec['best_known_cost']}, mgain={m_res.get('merge_gains')})",
                        flush=True,
                    )

            # Ensure _stage1_best.ksol exists even if Round B was skipped or failed
            for rec in targets:
                h10 = rec["h10"]
                s1_ks = os.path.join(WORK_DIR, f"{h10}_stage1_best.ksol")
                rA_ks = os.path.join(WORK_DIR, f"{h10}_roundA_best.ksol")
                if not os.path.exists(s1_ks) and os.path.exists(rA_ks):
                    shutil.copyfile(rA_ks, s1_ks)

            # === Stage 2: Warm-Started EvoMWIS Tunneling (300s x 2 seeds) + Merge + Seam LNS ===
            rem_s2 = [rec for rec in targets if not is_won(rec) and os.path.exists(os.path.join(WORK_DIR, f"{rec['h10']}_stage1_best.ksol"))]
            if rem_s2:
                seeds_s2 = [5131, 5132]
                jobs_s2 = [(rec, s) for rec in rem_s2 for s in seeds_s2]
                print(f"[{ac.now_s()}] [5.1b Stage 2] Launching {len(jobs_s2)} warm EvoMWIS tunneling runs (300s @3x)...", flush=True)
                warm_ksols = {r["h10"]: [] for r in rem_s2}
                with ProcessPoolExecutor(max_workers=3) as ex:
                    futs = {}
                    for rec, s in jobs_s2:
                        h10 = rec["h10"]
                        s1_ks = os.path.join(WORK_DIR, f"{h10}_stage1_best.ksol")
                        kp = os.path.join(WORK_DIR, f"{h10}_s2_{s}")
                        futs[ex.submit(run_v2_seed, rec, 300, s, kp, s1_ks, 3500)] = (h10, s)
                    for fut in as_completed(futs):
                        h10, s = futs[fut]
                        res = fut.result()
                        kp = res.pop("kprefix", None)
                        if res.get("cost") is not None:
                            track[h10]["stage2_warm_seeds"][f"s{s}"] = res["cost"]
                            if kp and os.path.exists(kp + ".ksol"):
                                warm_ksols[h10].append((res["cost"], kp + ".ksol"))
                            if kp and os.path.exists(kp + ".kgraph"):
                                os.remove(kp + ".kgraph")
                        note_res(h10, res, "S2_WARM_SEED")
                        jfo.write(json.dumps(res) + "\n")
                        jfo.flush()
                        print(f"[{ac.now_s()}] [5.1b S2 Warm] {h10} s{s} -> cost={res.get('cost')} ({res.get('secs')}s)", flush=True)

                # Konig merge Stage 1 best + Stage 2 warm seeds, then run 300s seam LNS v3
                for rec in rem_s2:
                    if is_won(rec):
                        continue
                    h10 = rec["h10"]
                    s1_ks = os.path.join(WORK_DIR, f"{h10}_stage1_best.ksol")
                    all_ks = [s1_ks] + [x[1] for x in sorted(warm_ksols[h10], key=lambda x: x[0])]
                    m_pref = os.path.join(WORK_DIR, f"{h10}_s2_merged")
                    m_res = run_v2_merge(rec, all_ks, m_pref, "b51b_stage2_konig_merge")
                    note_res(h10, m_res, "S2_MERGE")
                    jfo.write(json.dumps(m_res) + "\n")
                    jfo.flush()

                rem_s2_lns = [rec for rec in rem_s2 if not is_won(rec)]
                if rem_s2_lns:
                    print(f"[{ac.now_s()}] [5.1b Stage 2 Seam LNS] Polishing {len(rem_s2_lns)} targets (300s @2x3w)...", flush=True)
                    with ProcessPoolExecutor(max_workers=2) as ex:
                        futs = {}
                        for rec in rem_s2_lns:
                            h10 = rec["h10"]
                            base_kp = os.path.join(WORK_DIR, f"{h10}_base")
                            in_ks = os.path.join(WORK_DIR, f"{h10}_s2_merged.ksol")
                            out_ks = os.path.join(WORK_DIR, f"{h10}_stage2_best.ksol")
                            futs[ex.submit(run_lns_v3_worker, rec, track[h10]["total_soft_w"], base_kp, in_ks, out_ks, 300, 5231, 0.0)] = h10
                        for fut in as_completed(futs):
                            h10 = futs[fut]
                            res = fut.result()
                            res.pop("ksol_path", None)
                            track[h10]["stage2_lns_cost"] = res.get("cost")
                            track[h10]["stage2_best"] = min(x for x in (track[h10]["best_cost"], res.get("cost")) if x is not None)
                            note_res(h10, res, "S2_SEAM_LNS")
                            jfo.write(json.dumps(res) + "\n")
                            jfo.flush()
                            print(f"[{ac.now_s()}] [5.1b S2 LNS] {h10} -> {res['status']} cost={res.get('cost')} (imprs={res.get('improvements')})", flush=True)

            # === Stage 3: Global Clique-Compressed CP-SAT Polish (1x serial, 6w, 600s, 12GB) ===
            rem_s3 = [rec for rec in targets if not is_won(rec)]
            if rem_s3:
                print(f"[{ac.now_s()}] [5.1b Stage 3] Launching Global Clique CP-SAT (1x @6w, 600s, 12 GB) on {len(rem_s3)} targets...", flush=True)
                for rec in rem_s3:
                    h10 = rec["h10"]
                    base_kp = os.path.join(WORK_DIR, f"{h10}_base")
                    in_ks = os.path.join(WORK_DIR, f"{h10}_stage2_best.ksol")
                    if not os.path.exists(in_ks):
                        in_ks = os.path.join(WORK_DIR, f"{h10}_stage1_best.ksol")
                    out_ks = os.path.join(WORK_DIR, f"{h10}_stage3_best.ksol")
                    res = gcp.run_global_polish(
                        rec=rec,
                        total_soft_w=track[h10]["total_soft_w"],
                        kprefix=base_kp,
                        in_ksol_path=in_ks,
                        out_ksol_path=out_ks,
                        secs=600,
                        threads=6,
                        work_dir=WORK_DIR,
                        mem_mb=12288,
                    )
                    track[h10]["stage3_global_cpsat"] = res.get("cost")
                    note_res(h10, res, "S3_GLOBAL_CPSAT")
                    jfo.write(json.dumps(res) + "\n")
                    jfo.flush()
                    print(
                        f"[{ac.now_s()}] [5.1b S3 Global] {h10} -> {res['status']} cost={res.get('cost')} "
                        f"({res.get('secs')}s) | {res.get('worker_stdout', '')}",
                        flush=True,
                    )
    finally:
        for fn in os.listdir(WORK_DIR):
            if fn.endswith((".kgraph", ".ksol", ".cliques", ".sol")) or ".tmp" in fn:
                try:
                    os.remove(os.path.join(WORK_DIR, fn))
                except OSError:
                    pass

    results = []
    new_ties = []
    strict_imprs = []
    rollover_51c = []
    for t in targets:
        item = track[t["h10"]]
        bc = item["best_cost"]
        bkc = item["bkc"]
        pb = item["prior_best"]
        if not item["won"] and bc is not None:
            if bc == bkc:
                item["tie"] = True
                new_ties.append({"h10": item["h10"], "hash": item["hash"], "bkc": bkc, "cost": bc, "solver": item["best_solver"]})
            elif bc < pb:
                item["strict_impr"] = True
                strict_imprs.append({"h10": item["h10"], "hash": item["hash"], "prior": pb, "new": bc, "bkc": bkc, "solver": item["best_solver"]})
            rollover_51c.append(item["h10"])
        elif not item["won"]:
            rollover_51c.append(item["h10"])
        results.append(item)

    elapsed_s = round(time.time() - t0, 2)
    summary = {
        "branch": "J11 Branch 5.1b (Multi-Trajectory LNS + Post-LNS Konig Merge + Warm EvoMWIS + Global Clique CP-SAT)",
        "total_targets": len(targets),
        "new_wins_count": len(wins_new),
        "new_wins": wins_new,
        "new_ties_count": len(new_ties),
        "new_ties": new_ties,
        "strict_improvements_count": len(strict_imprs),
        "strict_improvements": strict_imprs,
        "stemmed_5_1c": len(rollover_51c) > 0,
        "branch_5_1c_targets": rollover_51c,
        "elapsed_s": elapsed_s,
        "results": results,
    }
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)

    print(
        f"\n[{ac.now_s()}] BRANCH 5.1b DONE in {elapsed_s}s: wins={len(wins_new)}/3, "
        f"ties={len(new_ties)}, imprs={len(strict_imprs)}, rollover_5_1c={rollover_51c}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
