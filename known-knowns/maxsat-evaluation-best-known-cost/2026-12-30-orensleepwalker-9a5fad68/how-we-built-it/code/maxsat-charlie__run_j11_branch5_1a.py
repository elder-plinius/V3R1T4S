#!/usr/bin/env python3
"""
Branch 5.1a: EvoMWIS (Unconfined + Konig Recombination) + Free-Interior Clique CP-SAT LNS
on the 4 remaining pure unweighted MWIS railway-timetabling targets:
  8e1a344085 (bkc=73906,  prior=73933)
  f980ce9d08 (bkc=116348, prior=116408)
  e261b085f6 (bkc=152915, prior=152986)
  f6b1ac2b4f (bkc=185457, prior=185498)

Phase 1: 4x parallel mwis_solver_v2 (600s x 3 seeds: 5111, 5112, 5113), then cross-seed --merge-ksols.
Phase 2: 2x parallel (@3 CP-SAT threads), 1800s mwis_cpsat_lns_v2 on targets still unwon after Phase 1.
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
import mwis_cpsat_lns_v2 as lns2

CHARLIE_DIR = ac.CHARLIE_DIR
WORK_DIR = os.path.join(CHARLIE_DIR, "work")
MWIS_V2_BIN = os.path.join(CHARLIE_DIR, "mwis_solver_v2")

PRIOR_51A = {
    "8e1a344085": 73933,
    "f980ce9d08": 116408,
    "e261b085f6": 152986,
    "f6b1ac2b4f": 185498,
}

RESULT_RE = re.compile(
    r"RESULT\s+cost=(\d+)\s+is_w=(\d+)\s+orig_v=(\d+)\s+orig_e=(\d+)\s+"
    r"kern_v=(\d+)\s+kern_e=(\d+)\s+merges=(\d+)\s+merge_gains=(\d+)\s+iters=(\d+)\s+secs=([0-9.]+)"
)


def is_won(rec: dict) -> bool:
    b = ac.best_banked_cost(rec["hash"])
    return b is not None and b < int(rec["best_known_cost"])


def load_51a_targets() -> list[dict]:
    with open(os.path.join(CHARLIE_DIR, "triage_open.json")) as f:
        triage = json.load(f)["eligible_open"]
    out = []
    for r in triage:
        h10 = r["hash"][:10]
        if h10 in PRIOR_51A:
            out.append({
                "h10": h10,
                "hash": r["hash"],
                "family": r["family"],
                "category": r.get("category"),
                "best_known_cost": int(r["best_known_cost"]),
                "prior_best": PRIOR_51A[h10],
                "nc": int(r["tot_clauses"]),
                "nv": int(r["vars"]),
                "path": os.path.abspath(os.path.join(CHARLIE_DIR, "inst", f"{r['hash']}.wcnf.xz")),
            })
    out.sort(key=lambda x: (x["nc"], x["h10"]))
    return out


def run_v2_seed(rec: dict, secs: int, seed: int, kprefix: str, mem_mb: int = 3500) -> dict:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    h, fam, bkc = rec["hash"], rec["family"], int(rec["best_known_cost"])
    label = f"mwis_v2_{secs}s_s{seed}"
    out_sol = os.path.join(WORK_DIR, f"{rec['h10']}_{label}_{os.getpid()}_{uuid.uuid4().hex[:6]}.sol")
    t0 = time.time()

    def _lim():
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        lim = mem_mb * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))

    try:
        cmd = f"ulimit -c 0 && xzcat '{rec['path']}' | '{MWIS_V2_BIN}' --secs {secs} --seed {seed} --out '{out_sol}' --dump-kernel '{kprefix}'"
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


def run_v2_merge(rec: dict, ksol_paths: list[str], out_prefix: str) -> dict:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    h, fam, bkc = rec["hash"], rec["family"], int(rec["best_known_cost"])
    label = "mwis_v2_konig_merge"
    out_sol = os.path.join(WORK_DIR, f"{rec['h10']}_merge_{os.getpid()}_{uuid.uuid4().hex[:6]}.sol")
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


def run_lns_v2_one(rec: dict, total_soft_w: int, kprefix: str, best_ksol: str, secs: int, seed: int) -> dict:
    return lns2.polish_kernel_lns_v2(
        rec=rec,
        total_soft_w=total_soft_w,
        kprefix=kprefix,
        best_ksol_path=best_ksol,
        secs=secs,
        threads=3,
        seed=seed,
        work_dir=WORK_DIR,
    )


def main() -> int:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    os.makedirs(WORK_DIR, exist_ok=True)
    os.makedirs(ac.LOGS_DIR, exist_ok=True)

    targets = load_51a_targets()
    if "--check" in sys.argv:
        assert len(targets) == 4, f"expected 4 targets, got {len(targets)}"
        print("CHECK_OK Branch 5.1a targets=", [(t["h10"], t["best_known_cost"], t["prior_best"]) for t in targets])
        return 0

    t0 = time.time()
    by_h10 = {t["h10"]: t for t in targets}
    track = {
        t["h10"]: {
            "h10": t["h10"], "hash": t["hash"], "family": t["family"], "category": t["category"],
            "bkc": t["best_known_cost"], "prior_best": t["prior_best"],
            "orig_v": None, "orig_e": None, "kern_v": None, "kern_e": None,
            "total_soft_w": None,
            "phase1_seed_bests": {},
            "phase1_merged_cost": None,
            "phase1_best_cost": None,
            "phase2_lns_cost": None,
            "phase2_passes": None,
            "phase2_imprs": None,
            "best_cost": None, "best_solver": None,
            "won": is_won(t), "newly_won": False, "tie": False, "strict_impr": False,
            "attempts": [],
        }
        for t in targets
    }
    wins_new = []
    jsonl_path = os.path.join(ac.LOGS_DIR, "j11_branch5_1a.jsonl")
    summary_path = os.path.join(ac.LOGS_DIR, "j11_branch5_1a_summary.json")

    try:
        with open(jsonl_path, "w") as jfo:
            # === Phase 1: 4x parallel mwis_solver_v2, 600s x 3 seeds (5111, 5112, 5113) ===
            seeds = [5111, 5112, 5113]
            jobs = [(rec, s) for s in seeds for rec in targets]
            print(f"[{ac.now_s()}] [5.1a Phase 1] Launching 12x mwis_solver_v2 jobs (4 targets x 3 seeds, 600s @4x/3500MB)...", flush=True)
            ksols_by_h10 = {t["h10"]: [] for t in targets}

            with ProcessPoolExecutor(max_workers=4) as ex:
                futs = {}
                for rec, seed in jobs:
                    kp = os.path.join(WORK_DIR, f"{rec['h10']}_p1_s{seed}")
                    futs[ex.submit(run_v2_seed, rec, 600, seed, kp, 3500)] = (rec["h10"], seed)
                for fut in as_completed(futs):
                    h10, seed = futs[fut]
                    res = fut.result()
                    res["phase"] = "P1_SEED"
                    kp = res.pop("kprefix", None)
                    item = track[h10]
                    item["attempts"].append(res)
                    if res.get("total_soft_w") and item["total_soft_w"] is None:
                        item["total_soft_w"] = res["total_soft_w"]
                        item["orig_v"] = res.get("orig_v")
                        item["orig_e"] = res.get("orig_e")
                        item["kern_v"] = res.get("kern_v")
                        item["kern_e"] = res.get("kern_e")
                    c = res.get("cost")
                    if c is not None:
                        item["phase1_seed_bests"][f"s{seed}"] = c
                        if item["best_cost"] is None or c < item["best_cost"]:
                            item["best_cost"] = c
                            item["best_solver"] = res["solver"]
                        if kp and os.path.exists(kp + ".ksol"):
                            ksols_by_h10[h10].append((c, kp + ".ksol", kp + ".kgraph"))
                    if res.get("banked"):
                        if not item["newly_won"]:
                            wins_new.append(res)
                        item["won"] = True
                        item["newly_won"] = True
                    jfo.write(json.dumps(res) + "\n")
                    jfo.flush()
                    print(
                        f"[{ac.now_s()}] [5.1a P1] {h10} s{seed} -> {res['status']} cost={c} "
                        f"(bkc={res['bkc']}, kern={res.get('orig_v')}->{res.get('kern_v')}v, "
                        f"merges={res.get('merges')}, mgain={res.get('merge_gains')}, iters={res.get('iters')}, {res.get('secs')}s)",
                        flush=True,
                    )

            # Cross-seed Konig Merge per target
            print(f"[{ac.now_s()}] [5.1a Phase 1 Merge] Running exact Konig recombination across seeds...", flush=True)
            for rec in targets:
                h10 = rec["h10"]
                item = track[h10]
                seed_k = sorted(ksols_by_h10[h10], key=lambda x: x[0])
                if not seed_k:
                    continue
                best_pref = os.path.join(WORK_DIR, f"{h10}_best")
                m_res = run_v2_merge(rec, [x[1] for x in seed_k], best_pref)
                m_res["phase"] = "P1_MERGE"
                item["attempts"].append(m_res)
                mc = m_res.get("cost")
                item["phase1_merged_cost"] = mc
                if mc is not None and (item["best_cost"] is None or mc <= item["best_cost"]):
                    item["best_cost"] = mc
                    item["best_solver"] = m_res["solver"]
                else:
                    # Fallback copy best seed kgraph/ksol to _best
                    shutil.copyfile(seed_k[0][2], best_pref + ".kgraph")
                    shutil.copyfile(seed_k[0][1], best_pref + ".ksol")
                item["phase1_best_cost"] = item["best_cost"]
                if m_res.get("banked"):
                    if not item["newly_won"]:
                        wins_new.append(m_res)
                    item["won"] = True
                    item["newly_won"] = True
                # Remove per-seed files now
                for _, ks_p, kg_p in seed_k:
                    for p in (ks_p, kg_p):
                        if os.path.exists(p):
                            try:
                                os.remove(p)
                            except OSError:
                                pass
                jfo.write(json.dumps(m_res) + "\n")
                jfo.flush()
                print(
                    f"[{ac.now_s()}] [5.1a MERGE] {h10} -> cost={mc} (seed_best={seed_k[0][0]}, "
                    f"bkc={rec['best_known_cost']}, mgain={m_res.get('merge_gains')}, {m_res.get('secs')}s)",
                    flush=True,
                )

            # === Phase 2: Free-Interior Clique CP-SAT LNS v2 on remaining unwon ===
            rem_p2 = [rec for rec in targets if not is_won(rec)]
            if rem_p2:
                print(f"[{ac.now_s()}] [5.1a Phase 2] Launching 1800s Free-Interior Clique CP-SAT LNS v2 (2x @3w) on {len(rem_p2)} targets...", flush=True)
                with ProcessPoolExecutor(max_workers=2) as ex:
                    futs = {}
                    for rec in rem_p2:
                        h10 = rec["h10"]
                        it = track[h10]
                        best_pref = os.path.join(WORK_DIR, f"{h10}_best")
                        futs[ex.submit(run_lns_v2_one, rec, it["total_soft_w"], best_pref, best_pref + ".ksol", 1800, 5211)] = h10
                    for fut in as_completed(futs):
                        h10 = futs[fut]
                        res = fut.result()
                        res["phase"] = "P2_LNS_V2"
                        item = track[h10]
                        item["attempts"].append(res)
                        c = res.get("cost")
                        item["phase2_lns_cost"] = c
                        item["phase2_passes"] = res.get("passes")
                        item["phase2_imprs"] = res.get("improvements")
                        if c is not None and (item["best_cost"] is None or c < item["best_cost"]):
                            item["best_cost"] = c
                            item["best_solver"] = res["solver"]
                        if res.get("banked"):
                            if not item["newly_won"]:
                                wins_new.append(res)
                            item["won"] = True
                            item["newly_won"] = True
                        jfo.write(json.dumps(res) + "\n")
                        jfo.flush()
                        print(
                            f"[{ac.now_s()}] [5.1a P2] {h10} -> {res['status']} cost={c} "
                            f"(bkc={res['bkc']}, passes={res.get('passes')}, imprs={res.get('improvements')}, {res.get('secs')}s)",
                            flush=True,
                        )
    finally:
        for fn in os.listdir(WORK_DIR):
            if fn.endswith((".kgraph", ".ksol", ".sol", ".tmp")):
                try:
                    os.remove(os.path.join(WORK_DIR, fn))
                except OSError:
                    pass

    results = []
    new_ties = []
    strict_imprs = []
    rollover_51b = []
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
            rollover_51b.append(item["h10"])
        elif not item["won"]:
            rollover_51b.append(item["h10"])
        results.append(item)

    elapsed_s = round(time.time() - t0, 2)
    summary = {
        "branch": "J11 Branch 5.1a (EvoMWIS + Konig Merge + Free-Interior Clique CP-SAT LNS v2)",
        "total_targets": len(targets),
        "new_wins_count": len(wins_new),
        "new_wins": wins_new,
        "new_ties_count": len(new_ties),
        "new_ties": new_ties,
        "strict_improvements_count": len(strict_imprs),
        "strict_improvements": strict_imprs,
        "stemmed_5_1b": len(rollover_51b) > 0,
        "branch_5_1b_targets": rollover_51b,
        "elapsed_s": elapsed_s,
        "results": results,
    }
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)

    print(
        f"\n[{ac.now_s()}] BRANCH 5.1a DONE in {elapsed_s}s: wins={len(wins_new)}/4, "
        f"ties={len(new_ties)}, imprs={len(strict_imprs)}, rollover_5_1b={rollover_51b}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
