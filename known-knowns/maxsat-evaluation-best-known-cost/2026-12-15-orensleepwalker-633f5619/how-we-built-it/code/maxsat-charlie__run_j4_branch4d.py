"""
Junction-4 Branch 4d (Tertiary Follow-Up from Branch 4 — orthogonal to saved 4b):
Exploits our Branch 2 CP-SAT discovery on `xai-mindset` (3/4 wins in Cat 3!) by running
OR-Tools CP-SAT (`180s`, 2t x 3) across ALL cached Cat 4/5 `xai-mindset` (6) + cached S3_Mid
untested-on-CPSAT families (`decision-trees`, `timetabling`, `single-machine-scheduling`,
`correlation-clustering`, `atcoss`). Zero downloads needed!
"""
import concurrent.futures
import json
import os
import shutil
import threading
import time

import anytime_common as ac

CHARLIE_DIR = ac.CHARLIE_DIR
WORK_DIR = os.path.join(CHARLIE_DIR, "work", "j4_b4d")
LOG_JSONL = os.path.join(CHARLIE_DIR, "logs", "j4_branch4d.jsonl")
SUMMARY_JSON = os.path.join(CHARLIE_DIR, "logs", "j4_branch4d_summary.json")

TARGET_FAMS = {
    "xai-mindset",
    "correlation-clustering",
    "timetabling",
    "single-machine-scheduling",
    "decision-trees",
    "atcoss",
}
MAX_TOTAL_SECS = 30 * 60


def main():
    os.makedirs(WORK_DIR, exist_ok=True)
    t_all = time.time()
    man = json.load(open(os.path.join(CHARLIE_DIR, "j4_branch4_manifest.json")))["ok"]
    pool = [
        r for r in man
        if r["family"] in TARGET_FAMS
        and r["size_bucket"].startswith("S3_Mid")
        and (r.get("tot_clauses") or 10**9) <= 800_000
        and ac.best_banked_cost(r["hash"]) is None
    ]
    pool.sort(key=lambda r: (0 if r["family"] == "xai-mindset" else 1, int(r.get("tot_clauses") or 0)))

    lock = threading.Lock()
    results = []

    def record(res: dict):
        with lock:
            results.append(res)
            with open(LOG_JSONL, "a") as f:
                f.write(json.dumps(res) + "\n")

    print(f"[{ac.now_s()}] === BRANCH 4d START ({len(pool)} cached S3_Mid CP-SAT targets, budget={MAX_TOTAL_SECS/60:.0f}m) ===", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        futs = []
        for r in pool:
            if time.time() - t_all > MAX_TOTAL_SECS - 4 * 60:
                break
            futs.append(ex.submit(ac.run_cpsat, r, 180, 2, WORK_DIR))
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            record(res)
            m_s = f"{res['margin']:+d}" if res["margin"] is not None else "-"
            print(f"  [4d CPSAT] {res['family'][:26]:26s} {res['hash'][:10]} st={res['status']:10s} bkc={res['bkc']:>9d} cost={str(res['cost']):>9s} ({m_s}) {res['secs']}s", flush=True)

    shutil.rmtree(WORK_DIR, ignore_errors=True)
    wins = [r for r in results if r.get("banked")]
    summary = {
        "elapsed_min": round((time.time() - t_all) / 60.0, 2),
        "total_runs": len(results),
        "new_wins_count": len(wins),
        "wins": wins,
    }
    with open(SUMMARY_JSON, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n[{ac.now_s()}] === BRANCH 4d DONE in {summary['elapsed_min']}m | runs={len(results)} | NEW WINS={len(wins)} ===", flush=True)


if __name__ == "__main__":
    main()
