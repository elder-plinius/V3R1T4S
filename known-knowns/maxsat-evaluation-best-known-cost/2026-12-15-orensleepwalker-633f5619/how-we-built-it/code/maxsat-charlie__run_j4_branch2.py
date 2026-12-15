"""
Junction-4 Branch 2: Cat 3 (`<= 2022` Vintage Mid/Large)
Runs a time-bounded 3-wave 6-core campaign:
  Wave 2.1 (~35-40m): OR-Tools CP-SAT (`150s`, 2t x 3 parallel) on S3_Mid/<=400k tractable families
  Wave 2.2 (~35-38m): SPB-MaxSAT (`90s`, 4 parallel S3_Mid / 3 parallel S4_Large) across remaining instances
  Wave 2.3 (~30-32m): TT-Open-WBO-Inc (`100s`, 4 parallel) on SPB NO_MODEL/tight near-misses + frontier
"""
import concurrent.futures
import json
import os
import shutil
import threading
import time

import anytime_common as ac

CHARLIE_DIR = ac.CHARLIE_DIR
WORK_DIR = os.path.join(CHARLIE_DIR, "work", "j4_b2")
LOG_JSONL = os.path.join(CHARLIE_DIR, "logs", "j4_branch2.jsonl")
SUMMARY_JSON = os.path.join(CHARLIE_DIR, "logs", "j4_branch2_summary.json")

CPSAT_FAMS = {
    "parametric-role-based-access-control-maintenance",
    "interpretable-rule-based-classifiers",
    "correlation-clustering",
    "bounded-treewidth-bayesian-networks",
    "lisbon-wedding",
    "timetabling",
    "xai-mindset",
    "causal-discovery",
    "close-solutions",
    "highschool-timetabling",
    "fault-diagnosis",
}

TTWBO_FRONTIER_FAMS = {
    "interpretable-rule-based-classifiers",
    "decision-trees",
    "correlation-clustering",
    "parametric-role-based-access-control-maintenance",
    "single-cell-dna-sequencing",
    "generalized-hypertree-width",
    "lisbon-wedding",
    "atcoss",
    "bounded-treewidth-bayesian-networks",
}

MAX_TOTAL_SECS = 110 * 60


def main():
    os.makedirs(WORK_DIR, exist_ok=True)
    t_all = time.time()
    man = json.load(open(os.path.join(CHARLIE_DIR, "j4_branch2_manifest.json")))["ok"]
    print(f"[{ac.now_s()}] === BRANCH 2 START ({len(man)} instances, budget={MAX_TOTAL_SECS/60:.0f}m) ===", flush=True)

    lock = threading.Lock()
    results = []
    best_by_hash = {}

    def record(res: dict):
        with lock:
            results.append(res)
            with open(LOG_JSONL, "a") as f:
                f.write(json.dumps(res) + "\n")
            c = res.get("cost")
            h = res["hash"]
            if c is not None:
                prev = best_by_hash.get(h)
                if prev is None or c < prev["cost"]:
                    best_by_hash[h] = res

    # Wave 2.1: CP-SAT (150s, 2t x 3)
    cpsat_pool = [
        r for r in man
        if r["family"] in CPSAT_FAMS
        and (r["size_bucket"].startswith("S3_Mid") or (r.get("tot_clauses") or 10**9) <= 400_000)
    ]
    cpsat_pool.sort(key=lambda r: (0 if "rbac" in r["family"] or "interpretable" in r["family"] else 1, int(r.get("tot_clauses") or 0)))
    print(f"[{ac.now_s()}] --- Wave 2.1: OR-Tools CP-SAT (150s, 2t x 3) on {len(cpsat_pool)} S3_Mid/tractable instances ---", flush=True)
    t_w1 = time.time()
    if cpsat_pool:
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
            futs = []
            for r in cpsat_pool:
                if time.time() - t_w1 > 40 * 60:
                    break
                futs.append(ex.submit(ac.run_cpsat, r, 150, 2, WORK_DIR))
            for fut in concurrent.futures.as_completed(futs):
                res = fut.result()
                record(res)
                m_s = f"{res['margin']:+d}" if res["margin"] is not None else "-"
                print(f"  [2.1 CPSAT] {res['family'][:26]:26s} {res['hash'][:10]} st={res['status']:10s} bkc={res['bkc']:>9d} cost={str(res['cost']):>9s} ({m_s}) {res['secs']}s", flush=True)

    # Wave 2.2: SPB-MaxSAT (90s)
    opt_done = {h for h, v in best_by_hash.items() if v.get("proven_opt") or v.get("cost", 10**18) < v["bkc"]}
    spb_s3 = [r for r in man if r["hash"] not in opt_done and r["size_bucket"].startswith("S3_Mid")]
    spb_s4 = [r for r in man if r["hash"] not in opt_done and not r["size_bucket"].startswith("S3_Mid")]
    print(f"[{ac.now_s()}] --- Wave 2.2: SPB-MaxSAT (90s) on {len(spb_s3)} S3_Mid (4x) + {len(spb_s4)} S4_Large (3x) ---", flush=True)
    t_w2 = time.time()
    for batch_name, batch, workers, mem in [("S3", spb_s3, 4, 1800), ("S4", spb_s4, 3, 2200)]:
        if not batch or (time.time() - t_w2 > 38 * 60) or (time.time() - t_all > MAX_TOTAL_SECS - 28 * 60):
            continue
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
            futs = []
            for i, r in enumerate(batch):
                if (time.time() - t_w2 > 38 * 60) or (time.time() - t_all > MAX_TOTAL_SECS - 28 * 60):
                    break
                futs.append(ex.submit(ac.run_spb, r, 90, 2001 + i, WORK_DIR, None, mem))
            for fut in concurrent.futures.as_completed(futs):
                res = fut.result()
                record(res)
                m_s = f"{res['margin']:+d}" if res["margin"] is not None else "-"
                print(f"  [2.2 SPB-{batch_name}] {res['family'][:26]:26s} {res['hash'][:10]} st={res['status']:10s} bkc={res['bkc']:>9d} cost={str(res['cost']):>9s} ({m_s}) {res['secs']}s", flush=True)

    # Wave 2.3: TT-Open-WBO-Inc (100s, 4x)
    win_or_opt = {h for h, v in best_by_hash.items() if v.get("proven_opt") or v.get("cost", 10**18) < v["bkc"]}
    def tt_prio(r):
        h = r["hash"]
        best = best_by_hash.get(h)
        if best is None or best.get("cost") is None:
            return (0, int(r.get("tot_clauses") or 0))
        m = best["margin"]
        bkc = max(1, best["bkc"])
        if 0 <= m <= max(50, int(0.05 * bkc)):
            return (1, m / bkc)
        if r["family"] in TTWBO_FRONTIER_FAMS:
            return (2, int(r.get("tot_clauses") or 0))
        return (3, int(r.get("tot_clauses") or 0))

    tt_pool = [r for r in man if r["hash"] not in win_or_opt]
    tt_pool.sort(key=tt_prio)
    print(f"[{ac.now_s()}] --- Wave 2.3: TT-Open-WBO-Inc (100s, 4x) on top priority from {len(tt_pool)} remaining ---", flush=True)
    t_w3 = time.time()
    if tt_pool and (time.time() - t_all < MAX_TOTAL_SECS - 4 * 60):
        idx = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
            while idx < len(tt_pool) and (time.time() - t_w3 < 32 * 60) and (time.time() - t_all < MAX_TOTAL_SECS - 2 * 60):
                chunk = tt_pool[idx : idx + 8]
                idx += 8
                futs = [ex.submit(ac.run_ttwbo, r, 100, WORK_DIR, None, None, None, 1800) for r in chunk]
                for fut in concurrent.futures.as_completed(futs):
                    res = fut.result()
                    record(res)
                    m_s = f"{res['margin']:+d}" if res["margin"] is not None else "-"
                    print(f"  [2.3 TTWBO] {res['family'][:26]:26s} {res['hash'][:10]} st={res['status']:10s} bkc={res['bkc']:>9d} cost={str(res['cost']):>9s} ({m_s}) {res['secs']}s", flush=True)

    shutil.rmtree(WORK_DIR, ignore_errors=True)
    wins = [r for r in results if r.get("banked")]
    ties = [h for h, v in best_by_hash.items() if v.get("margin") == 0]
    near = [v for v in best_by_hash.values() if v.get("margin") is not None and 0 < v["margin"] <= max(50, int(0.02 * max(1, v["bkc"])))]
    summary = {
        "elapsed_min": round((time.time() - t_all) / 60.0, 2),
        "total_runs": len(results),
        "unique_instances_tested": len({r["hash"] for r in results}),
        "new_wins_count": len(wins),
        "wins": wins,
        "ties_count": len(ties),
        "near_misses_count": len(near),
        "best_by_hash": best_by_hash,
    }
    with open(SUMMARY_JSON, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n[{ac.now_s()}] === BRANCH 2 DONE in {summary['elapsed_min']}m | runs={len(results)} | NEW WINS={len(wins)} | ties={len(ties)} | near<=2%={len(near)} ===", flush=True)


if __name__ == "__main__":
    main()
