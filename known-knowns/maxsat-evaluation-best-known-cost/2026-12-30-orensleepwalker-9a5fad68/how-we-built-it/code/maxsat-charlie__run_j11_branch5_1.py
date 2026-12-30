#!/usr/bin/env python3
"""
Branch 5.1: Native C++ CSR MWIS Engine (mwis_solver) + Kernel-Subgraph CP-SAT LNS (mwis_cpsat_lns)
across all 9 railway-timetabling targets.
  Stage A Wave 1: 3x parallel, 300s, seed=5101, mem=3500 MB
  Stage A Wave 2: 3x parallel, 600s x 2 seeds (5102, 5103) on targets unwon after Wave 1
  Stage B Polish: 2x parallel (3 CP-SAT threads each), 600s per remaining unwon target (<=45m cap)
Silent mode (no Telegram), RLIMIT_CORE=(0, 0), full cleanup of work/.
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
import mwis_cpsat_lns as lns
import recon_b5_scan as r5

CHARLIE_DIR = ac.CHARLIE_DIR
WORK_DIR = os.path.join(CHARLIE_DIR, "work")
MWIS_BIN = os.path.join(CHARLIE_DIR, "mwis_solver")

RESULT_RE = re.compile(
    r"RESULT\s+cost=(\d+)\s+is_w=(\d+)\s+orig_v=(\d+)\s+orig_e=(\d+)\s+"
    r"kern_v=(\d+)\s+kern_e=(\d+)\s+iters=(\d+)\s+secs=([0-9.]+)"
)


def is_won(rec: dict) -> bool:
    b = ac.best_banked_cost(rec["hash"])
    return b is not None and b < int(rec["best_known_cost"])


def load_b51_targets() -> list[dict]:
    with open(os.path.join(CHARLIE_DIR, "triage_open.json")) as f:
        triage_by_h10 = {r["hash"][:10]: r for r in json.load(f)["eligible_open"]}
    rts = [t for t in r5.load_targets() if t["family"] == "railway-timetabling"]
    out = []
    for t in rts:
        raw = triage_by_h10[t["h10"]]
        out.append({
            "h10": t["h10"],
            "hash": raw["hash"],
            "family": raw["family"],
            "category": raw.get("category"),
            "best_known_cost": int(raw["best_known_cost"]),
            "prior_best": t["prior_best"],
            "nc": int(t["nc"]),
            "nv": int(t["nv"]),
            "path": t["path"],
        })
    out.sort(key=lambda x: (x["nc"], x["h10"]))
    return out


def run_mwis_one(rec: dict, secs: int, seed: int, label: str, kprefix: str | None = None, mem_mb: int = 3500) -> dict:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    h, fam, bkc = rec["hash"], rec["family"], int(rec["best_known_cost"])
    tag = f"{h[:10]}_{label}_{os.getpid()}_{uuid.uuid4().hex[:6]}"
    out_sol = os.path.join(WORK_DIR, f"{tag}.sol")
    t0 = time.time()

    def _lim():
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        lim = mem_mb * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))

    try:
        dump_flag = f"--dump-kernel '{kprefix}'" if kprefix else ""
        cmd = f"ulimit -c 0 && xzcat '{rec['path']}' | '{MWIS_BIN}' --secs {secs} --seed {seed} --out '{out_sol}' {dump_flag}"
        p = subprocess.run(
            ["bash", "-c", cmd],
            capture_output=True, text=True, timeout=secs + 90, preexec_fn=_lim,
        )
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
        orig_v = int(m.group(3))
        orig_e = int(m.group(4))
        kern_v = int(m.group(5))
        kern_e = int(m.group(6))
        iters = int(m.group(7))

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
        ver["orig_v"] = orig_v
        ver["orig_e"] = orig_e
        ver["kern_v"] = kern_v
        ver["kern_e"] = kern_e
        ver["iters"] = iters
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


def run_lns_one(rec: dict, total_soft_w: int, kprefix: str, best_ksol: str, secs: int, seed: int) -> dict:
    return lns.polish_kernel_lns(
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

    targets = load_b51_targets()
    if "--check" in sys.argv:
        assert len(targets) == 9, f"expected 9 targets, got {len(targets)}"
        print(f"CHECK_OK Branch 5.1 targets={len(targets)} -> {[t['h10'] for t in targets]}")
        return 0

    t0 = time.time()
    by_h10 = {t["h10"]: t for t in targets}
    track = {
        t["h10"]: {
            "h10": t["h10"], "hash": t["hash"], "family": t["family"], "category": t["category"],
            "bkc": t["best_known_cost"], "prior_best": t["prior_best"],
            "best_cost": None, "best_solver": None, "total_soft_w": None,
            "orig_v": None, "orig_e": None, "kern_v": None, "kern_e": None,
            "won": is_won(t), "newly_won": False, "tie": False, "strict_impr": False,
            "best_kgraph": None, "best_ksol": None, "attempts": [],
        }
        for t in targets
    }
    wins_new = []
    temp_prefixes = []

    jsonl_path = os.path.join(ac.LOGS_DIR, "j11_branch5_1.jsonl")
    summary_path = os.path.join(ac.LOGS_DIR, "j11_branch5_1_summary.json")

    def absorb(h10: str, res: dict, stage: str) -> None:
        item = track[h10]
        res["stage"] = stage
        kp = res.pop("kprefix", None)
        item["attempts"].append(res)
        if res.get("total_soft_w") and item["total_soft_w"] is None:
            item["total_soft_w"] = res["total_soft_w"]
            item["orig_v"] = res.get("orig_v")
            item["orig_e"] = res.get("orig_e")
            item["kern_v"] = res.get("kern_v")
            item["kern_e"] = res.get("kern_e")
        c = res.get("cost")
        if c is not None and (item["best_cost"] is None or c < item["best_cost"]):
            item["best_cost"] = c
            item["best_solver"] = res.get("solver")
            if kp and os.path.exists(kp + ".kgraph") and os.path.exists(kp + ".ksol"):
                best_kg = os.path.join(WORK_DIR, f"{h10}_best.kgraph")
                best_ks = os.path.join(WORK_DIR, f"{h10}_best.ksol")
                shutil.copyfile(kp + ".kgraph", best_kg)
                shutil.copyfile(kp + ".ksol", best_ks)
                item["best_kgraph"] = best_kg
                item["best_ksol"] = best_ks
        if kp:
            for ext in (".kgraph", ".ksol"):
                p = kp + ext
                if os.path.exists(p):
                    try:
                        os.remove(p)
                    except OSError:
                        pass
        if res.get("banked"):
            if not item["newly_won"]:
                wins_new.append(res)
            item["won"] = True
            item["newly_won"] = True

    try:
        with open(jsonl_path, "w") as jfo:
            # === Stage A Wave 1: 3x parallel, 300s, seed 5101 ===
            print(f"[{ac.now_s()}] [5.1 Stage A Wave 1] Launching 300s mwis_solver on {len(targets)} targets (3x, 3500 MB)...", flush=True)
            with ProcessPoolExecutor(max_workers=3) as ex:
                futs = {}
                for rec in targets:
                    kp = os.path.join(WORK_DIR, f"{rec['h10']}_w1_5101")
                    temp_prefixes.append(kp)
                    futs[ex.submit(run_mwis_one, rec, 300, 5101, "mwis_300s_s5101", kp, 3500)] = rec["h10"]
                for fut in as_completed(futs):
                    h10 = futs[fut]
                    res = fut.result()
                    absorb(h10, res, "A_W1")
                    jfo.write(json.dumps(res) + "\n")
                    jfo.flush()
                    print(
                        f"[{ac.now_s()}] [5.1 W1] {h10} -> {res['status']} cost={res.get('cost')} "
                        f"(bkc={res['bkc']}, prior={track[h10]['prior_best']}, "
                        f"kern={res.get('orig_v')}->{res.get('kern_v')}v, iters={res.get('iters')}, {res.get('secs')}s)",
                        flush=True,
                    )

            # === Stage A Wave 2: 3x parallel, 600s x 2 seeds (5102, 5103) on remaining unwon ===
            rem_w2 = [by_h10[t["h10"]] for t in targets if not is_won(t)]
            if rem_w2:
                jobs_w2 = [(rec, seed) for rec in rem_w2 for seed in (5102, 5103)]
                print(f"[{ac.now_s()}] [5.1 Stage A Wave 2] Launching 600s mwis_solver x2 seeds on {len(rem_w2)} unwon targets ({len(jobs_w2)} jobs @3x)...", flush=True)
                with ProcessPoolExecutor(max_workers=3) as ex:
                    futs = {}
                    for rec, seed in jobs_w2:
                        kp = os.path.join(WORK_DIR, f"{rec['h10']}_w2_{seed}")
                        temp_prefixes.append(kp)
                        futs[ex.submit(run_mwis_one, rec, 600, seed, f"mwis_600s_s{seed}", kp, 3500)] = rec["h10"]
                    for fut in as_completed(futs):
                        h10 = futs[fut]
                        res = fut.result()
                        absorb(h10, res, "A_W2")
                        jfo.write(json.dumps(res) + "\n")
                        jfo.flush()
                        print(
                            f"[{ac.now_s()}] [5.1 W2] {h10} s{res.get('seed')} -> {res['status']} cost={res.get('cost')} "
                            f"(bkc={res['bkc']}, iters={res.get('iters')}, {res.get('secs')}s)",
                            flush=True,
                        )

            # === Stage B: Kernel-Subgraph CP-SAT LNS Polish on remaining unwon ===
            rem_b = [by_h10[t["h10"]] for t in targets if not is_won(t) and track[t["h10"]]["best_kgraph"]]
            if rem_b:
                stage_b_dl = time.time() + 2700.0
                print(f"[{ac.now_s()}] [5.1 Stage B] Launching CP-SAT Kernel LNS (2x @3w, up to 600s, cap=45m) on {len(rem_b)} unwon targets...", flush=True)
                with ProcessPoolExecutor(max_workers=2) as ex:
                    futs = {}
                    for rec in rem_b:
                        rem_s = int(stage_b_dl - time.time())
                        if rem_s < 60:
                            break
                        h10 = rec["h10"]
                        it = track[h10]
                        best_pref = os.path.join(WORK_DIR, f"{h10}_best")
                        lns_secs = min(600, rem_s)
                        futs[ex.submit(run_lns_one, rec, it["total_soft_w"], best_pref, it["best_ksol"], lns_secs, 5201)] = h10
                    for fut in as_completed(futs):
                        h10 = futs[fut]
                        res = fut.result()
                        absorb(h10, res, "B_LNS")
                        jfo.write(json.dumps(res) + "\n")
                        jfo.flush()
                        print(
                            f"[{ac.now_s()}] [5.1 LNS] {h10} -> {res['status']} cost={res.get('cost')} "
                            f"(bkc={res['bkc']}, imprs={res.get('improvements')}, {res.get('secs')}s)",
                            flush=True,
                        )
    finally:
        # Clean up ALL temporary kernel files in work/
        for fn in os.listdir(WORK_DIR):
            if fn.endswith((".kgraph", ".ksol", ".sol", ".tmp")):
                try:
                    os.remove(os.path.join(WORK_DIR, fn))
                except OSError:
                    pass

    # Final classification per target
    results = []
    new_ties = []
    strict_imprs = []
    for t in targets:
        item = track[t["h10"]]
        item.pop("best_kgraph", None)
        item.pop("best_ksol", None)
        bc = item["best_cost"]
        bkc = item["bkc"]
        pb = item["prior_best"]
        if not item["won"] and bc is not None:
            if bc == bkc:
                item["tie"] = True
                new_ties.append({"h10": item["h10"], "hash": item["hash"], "bkc": bkc, "cost": bc, "solver": item["best_solver"]})
            elif pb is None or bc < pb:
                item["strict_impr"] = True
                strict_imprs.append({"h10": item["h10"], "hash": item["hash"], "prior": pb, "new": bc, "bkc": bkc, "solver": item["best_solver"]})
        results.append(item)

    elapsed_s = round(time.time() - t0, 2)
    summary = {
        "branch": "J11 Branch 5.1 (Native C++ CSR MWIS Kernelization + ILS + Kernel CP-SAT LNS on railway-timetabling)",
        "total_targets": len(targets),
        "new_wins_count": len(wins_new),
        "new_wins": wins_new,
        "new_ties_count": len(new_ties),
        "new_ties": new_ties,
        "strict_improvements_count": len(strict_imprs),
        "strict_improvements": strict_imprs,
        "stemmed_5_1a": len(strict_imprs) > 0,
        "branch_5_1a_targets": [x["h10"] for x in strict_imprs],
        "elapsed_s": elapsed_s,
        "results": results,
    }
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)

    print(
        f"\n[{ac.now_s()}] BRANCH 5.1 DONE in {elapsed_s}s: wins={len(wins_new)}/9, "
        f"ties={len(new_ties)}, imprs={len(strict_imprs)}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
