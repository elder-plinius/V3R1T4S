"""
Junction-4 Snipe S3 (~42-45m): J4 Sub-2.5% Heavyweight & Untested-6w-CP-SAT Sniper
  Wave S3.1 (~16m): Standalone unhinted 6w CP-SAT (`240s`, 5500 MB RLIMIT) on 4 tractable J4
                    near-misses that never ran 6w CP-SAT (`xai-mindset 88a7c40956` +3 & `8fb8f6b553` +15,
                    `decision-trees d1384cf3f3` +19, `single-machine-scheduling 76f95f6c10` +5)
  Wave S3.2 (~25m): Deep `480s` / `360s` multi-seed SPB-MaxSAT (4x, mem=2200) across:
                    - Batch 1 (`480s`): `f891f51339`, `8e1a344085`, `4c1825b8c1`, `b8c4ef0511`
                    - Batch 2 (`480s`): `df26d31e58`, `42be37d6ac`, `7d70d6baf8`, `4a5a0acaac`
                    - Batch 3 (`360s`): `4d1e07ae29`, `a3b1a9891b`, `6d79a21316`, `b8c4ef0511` (fresh seed)
"""
import concurrent.futures
import json
import os
import shutil
import threading
import time

import anytime_common as ac

CHARLIE_DIR = ac.CHARLIE_DIR
INST_DIR = os.path.join(CHARLIE_DIR, "inst")
WORK_DIR = os.path.join(CHARLIE_DIR, "work", "j4_s3")
LOG_JSONL = os.path.join(CHARLIE_DIR, "logs", "j4_snipe_s3.jsonl")
SUMMARY_JSON = os.path.join(CHARLIE_DIR, "logs", "j4_snipe_s3_summary.json")


def load_eligible_map():
    rows = json.load(open(os.path.join(CHARLIE_DIR, "triage_open.json")))["eligible_open"]
    out = {}
    for r in rows:
        p = os.path.join(INST_DIR, r["hash"] + ".wcnf.xz")
        if os.path.exists(p):
            rc = dict(r)
            rc["path"] = p
            out[r["hash"][:10]] = rc
    return out


def main():
    os.makedirs(WORK_DIR, exist_ok=True)
    t_all = time.time()
    by_pref = load_eligible_map()

    lock = threading.Lock()
    results = []

    def record(res: dict):
        with lock:
            results.append(res)
            with open(LOG_JSONL, "a") as f:
                f.write(json.dumps(res) + "\n")

    print(f"[{ac.now_s()}] === SNIPE S3 START ===", flush=True)

    # Wave S3.1: 6w CP-SAT (`240s`, 5500 MB) on 4 tractable J4 near-misses
    cp_targets = [by_pref[p] for p in ("88a7c40956", "8fb8f6b553", "d1384cf3f3", "76f95f6c10") if p in by_pref and ac.best_banked_cost(by_pref[p]["hash"]) is None]
    print(f"[{ac.now_s()}] --- Wave S3.1: Unhinted 6w CP-SAT (240s, 5500 MB) on {len(cp_targets)} targets ---", flush=True)
    for r in cp_targets:
        res = ac.run_cpsat(r, 240, 6, WORK_DIR, hint_sol=None, solver_label="cpsat_6w_240s")
        record(res)
        m_s = f"{res['margin']:+d}" if res["margin"] is not None else "-"
        print(f"  [S3.1 CPSAT-6w] {res['family'][:25]:25s} {res['hash'][:10]} st={res['status']:8s} bkc={res['bkc']:>8d} cost={str(res['cost']):>8s} ({m_s}) {res['secs']}s", flush=True)

    # Wave S3.2: 3 batches of deep SPB-MaxSAT (4 parallel, mem=2200)
    batches = [
        ("B1_480s", 480, [("f891f51339", 3301), ("8e1a344085", 3301), ("4c1825b8c1", 3301), ("b8c4ef0511", 3301)]),
        ("B2_480s", 480, [("df26d31e58", 3302), ("42be37d6ac", 3302), ("7d70d6baf8", 3302), ("4a5a0acaac", 3302)]),
        ("B3_360s", 360, [("4d1e07ae29", 3303), ("a3b1a9891b", 3303), ("6d79a21316", 3303), ("b8c4ef0511", 3304)]),
    ]
    for bname, sec, items in batches:
        todo = [(by_pref[p], sd) for p, sd in items if p in by_pref and ac.best_banked_cost(by_pref[p]["hash"]) is None]
        if not todo:
            continue
        print(f"[{ac.now_s()}] --- Wave S3.2 {bname}: SPB-MaxSAT ({sec}s, {len(todo)}x) ---", flush=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=min(4, len(todo))) as ex:
            futs = [ex.submit(ac.run_spb, r, sec, sd, WORK_DIR, None, 2200) for r, sd in todo]
            for fut in concurrent.futures.as_completed(futs):
                res = fut.result()
                record(res)
                m_s = f"{res['margin']:+d}" if res["margin"] is not None else "-"
                print(f"  [S3.2 {bname}] {res['family'][:25]:25s} {res['hash'][:10]} st={res['status']:8s} bkc={res['bkc']:>8d} cost={str(res['cost']):>8s} ({m_s}) {res['secs']}s", flush=True)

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
    print(f"\n[{ac.now_s()}] === SNIPE S3 DONE in {summary['elapsed_min']}m | runs={len(results)} | NEW WINS={len(uniq)} ===", flush=True)


if __name__ == "__main__":
    main()
