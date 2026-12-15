"""
Junction-8 Branch 2 ("16 GB Unlocked" 6w CP-SAT Pool, zero downloads):
  Runs sequential 6w OR-Tools CP-SAT (240s, MAXSAT_MEM_MB=12500) across the 30 cached
  560k..4.0M-clause un-won, non-proven-opt instances from CP-SAT-friendly families that
  never ran CP-SAT under the old 8 GB cap.
  Respects oh.secs_until_stop() > 420.
"""
import glob
import json
import os
import shutil
import time

import anytime_common as ac
import overnight_j8_helper as oh

CHARLIE_DIR = ac.CHARLIE_DIR
WORK_DIR = os.path.join(CHARLIE_DIR, "work", "j8_b2")
LOG_JSONL = os.path.join(ac.LOGS_DIR, "j8_branch2.jsonl")
SUMMARY_JSON = os.path.join(ac.LOGS_DIR, "j8_branch2_summary.json")

CP_FAMS = {
    "inconsistency-measurement": 0,
    "xai-mindset": 1,
    "optimizing-bdds": 2,
    "railway-transport": 3,
    "interpretable-rule-based-classifiers": 4,
    "correlation-clustering": 5,
    "generalized-hypertree-width": 6,
    "pareto-optimal-interpretation-synthesis": 7,
    "inductive-logic-programming-minimum-description-length": 8,
    "bounded-treewidth-bayesian-networks": 9,
    "decision-trees": 10,
}


def select_targets() -> list[dict]:
    wins = {os.path.basename(p).rsplit("_", 2)[1] for p in glob.glob(os.path.join(ac.WINS_DIR, "WIN_*.sol"))}
    cached = {}
    for mf in sorted(glob.glob(os.path.join(CHARLIE_DIR, "*manifest*.json"))):
        try:
            m = json.load(open(mf))
        except Exception:
            continue
        for r in m.get("ok", []):
            if isinstance(r, dict) and r.get("hash") and r["hash"][:10] not in wins:
                cached.setdefault(r["hash"], r)

    cpsat_ran, proven = set(), set()
    for lf in glob.glob(os.path.join(ac.LOGS_DIR, "*.jsonl")):
        with open(lf) as f:
            for l in f:
                try:
                    r = json.loads(l)
                except Exception:
                    continue
                h = r.get("hash")
                if not h:
                    continue
                if "cpsat" in str(r.get("solver", "")):
                    cpsat_ran.add(h)
                if r.get("proven_opt") and "oll" not in str(r.get("solver", "")):
                    proven.add(h)

    pool = [
        r for h, r in cached.items()
        if h not in proven
        and h not in cpsat_ran
        and 500_000 < (r.get("tot_clauses") or 0) <= 4_500_000
        and r.get("family") in CP_FAMS
        and ac.best_banked_cost(h) is None
    ]
    pool.sort(key=lambda r: (CP_FAMS.get(r["family"], 99), int(r.get("tot_clauses") or 0), int(r.get("vars") or 0)))
    return pool


def main():
    os.makedirs(WORK_DIR, exist_ok=True)
    if os.path.exists(LOG_JSONL):
        os.remove(LOG_JSONL)
    os.environ["MAXSAT_MEM_MB"] = "12500"
    t_all = time.time()

    pool = select_targets()
    print(f"[{ac.now_s()}] === JUNCTION-8 BRANCH 2 START ({len(pool)} targets, 1x 6w CP-SAT 240s, mem=12500 | {oh.mins_until_stop():.1f}m left) ===", flush=True)

    results = []
    for idx, rec in enumerate(pool, 1):
        if oh.secs_until_stop() <= 420:
            print(f"[{ac.now_s()}] [CLOCK GUARD] Stopping Branch 2 early ({oh.mins_until_stop():.1f}m left)", flush=True)
            break
        if ac.best_banked_cost(rec["hash"]) is not None:
            continue
        res = ac.run_cpsat(rec, 240, 6, WORK_DIR)
        results.append(res)
        with open(LOG_JSONL, "a") as f:
            f.write(json.dumps(res) + "\n")
        m_s = f"{res['margin']:+d}" if res.get("margin") is not None else "-"
        print(
            f"  [J8.2 {idx:2d}/{len(pool)} {res['solver']:13s}] {res['family'][:25]:25s} {res['hash'][:10]} "
            f"st={res['status']:9s} bkc={res['bkc']:>10d} cost={str(res.get('cost')):>10s} ({m_s}) {res['secs']}s",
            flush=True,
        )

    shutil.rmtree(WORK_DIR, ignore_errors=True)
    wins = [r for r in results if r.get("banked")]
    uniq = {r["hash"]: r for r in wins}
    summary = {
        "elapsed_min": round((time.time() - t_all) / 60.0, 2),
        "total_runs": len(results),
        "planned_targets": len(pool),
        "new_wins_count": len(uniq),
        "wins": list(uniq.values()),
    }
    with open(SUMMARY_JSON, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n[{ac.now_s()}] === JUNCTION-8 BRANCH 2 DONE in {summary['elapsed_min']}m | runs={len(results)}/{len(pool)} | NEW WINS={len(uniq)} ===", flush=True)


if __name__ == "__main__":
    main()
