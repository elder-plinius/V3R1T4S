"""
Junction-5 Branch 4f (~15m, zero downloads, stemmed from 4e):
  2x parallel 780s SPB-MaxSAT (mem=3400) on the top 2 sub-0.01% railway-timetabling targets:
    - 6ad341a037 (+152, +0.0075%)
    - 7e0aa11845 (+92, +0.0088%)
"""
import concurrent.futures
import json
import os
import shutil
import threading
import time

import anytime_common as ac

CHARLIE_DIR = ac.CHARLIE_DIR
WORK_DIR = os.path.join(CHARLIE_DIR, "work", "j5_4f")
LOG_JSONL = os.path.join(ac.LOGS_DIR, "j5_4f.jsonl")
SUMMARY_JSON = os.path.join(ac.LOGS_DIR, "j5_4f_summary.json")


def main():
    os.makedirs(WORK_DIR, exist_ok=True)
    if os.path.exists(LOG_JSONL):
        os.remove(LOG_JSONL)
    t_all = time.time()

    man = json.load(open(os.path.join(CHARLIE_DIR, "j4_branch4b_manifest.json")))["ok"]
    by_short = {r["hash"][:10]: r for r in man}
    lock = threading.Lock()
    results = []

    def record(res: dict):
        with lock:
            results.append(res)
            with open(LOG_JSONL, "a") as f:
                f.write(json.dumps(res) + "\n")

    print(f"[{ac.now_s()}] === BRANCH 4f START (2x 780s SPB, mem=3400) ===", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
        futs = []
        for sh, seed in [("6ad341a037", 5541), ("7e0aa11845", 5542)]:
            r = by_short.get(sh)
            if r and ac.best_banked_cost(r["hash"]) is None:
                futs.append(ex.submit(ac.run_spb, r, 780, seed, WORK_DIR, None, 3400))
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            record(res)
            m_s = f"{res['margin']:+d}" if res.get("margin") is not None else "-"
            print(
                f"  [4f {res['solver']:14s}] {res['family'][:20]:20s} {res['hash'][:10]} "
                f"st={res['status']:8s} bkc={res['bkc']:>8d} cost={str(res.get('cost')):>8s} ({m_s}) {res['secs']}s",
                flush=True,
            )

    shutil.rmtree(WORK_DIR, ignore_errors=True)
    wins = [r for r in results if r.get("banked")]
    uniq = {r["hash"]: r for r in wins}
    summary = {
        "elapsed_min": round((time.time() - t_all) / 60.0, 2),
        "total_runs": len(results),
        "new_wins_count": len(uniq),
        "wins": list(uniq.values()),
    }
    with open(SUMMARY_JSON, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n[{ac.now_s()}] === BRANCH 4f DONE in {summary['elapsed_min']}m | runs={len(results)} | NEW WINS={len(uniq)} ===", flush=True)


if __name__ == "__main__":
    main()
