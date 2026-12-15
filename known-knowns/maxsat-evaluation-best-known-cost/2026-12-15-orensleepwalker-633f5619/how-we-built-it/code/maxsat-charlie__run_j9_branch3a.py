#!/usr/bin/env python3
"""
J9 Branch 3a: Focused deeper follow-up on the 7 targets that materially improved
in Branch 3 without yet winning/tying:
  - 51b87e0420 (railway-timetabling, +18 -> +3): 2400s SPB (1x mem=11000)
  - aa5346e0ca (railway-timetabling, +26951 -> +15097): 2400s SPB (1x mem=11000)
  - 6ad341a037 (+152 -> +105) & e261b085f6 (+85 -> +71): 2x 2400s SPB (mem=5500)
  - 8e1a344085 (+39 -> +37) & 84ae3dd7ee (+3 -> +2): 2x 1800s SPB (mem=5500)
  - 88a7c40956 (xai-mindset, +3 -> +2) & 2065174404 (judgment-aggregation, +2 -> +1): 1x 900s 6w CP-SAT each
"""
import json
import os
import resource
from concurrent.futures import ProcessPoolExecutor, as_completed

import anytime_common as ac

CHARLIE_DIR = ac.CHARLIE_DIR


def _spb_task(args: tuple[dict, int, int, str, int]) -> dict:
    rec, secs, seed, work_dir, mem_mb = args
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    return ac.run_spb(rec, secs, seed, work_dir, mem_mb=mem_mb)


def is_won(rec: dict) -> bool:
    b = ac.best_banked_cost(rec["hash"])
    return b is not None and b < int(rec["best_known_cost"])


def main() -> int:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    work_dir = os.path.join(CHARLIE_DIR, "work")
    os.makedirs(work_dir, exist_ok=True)
    with open(os.path.join(CHARLIE_DIR, "triage_open.json")) as f:
        triage = json.load(f)
    by_h10 = {
        r["hash"][:10]: dict(r, path=os.path.abspath(os.path.join(CHARLIE_DIR, "inst", f"{r['hash']}.wcnf.xz")))
        for r in triage["eligible_open"]
    }

    jsonl_path = os.path.join(CHARLIE_DIR, "logs", "j9_branch3a.jsonl")
    summary_path = os.path.join(CHARLIE_DIR, "logs", "j9_branch3a_summary.json")
    runs = []
    wins_new = []

    def record(res: dict, jfo) -> None:
        runs.append(res)
        jfo.write(json.dumps(res) + "\n")
        jfo.flush()
        if res.get("banked"):
            wins_new.append(res)
        print(
            f"[{ac.now_s()}] [3a] {res['hash'][:10]} ({res.get('family')}) | {res.get('solver')} -> "
            f"{res.get('status')} cost={res.get('cost')} margin={res.get('margin')} ({res.get('secs')}s)",
            flush=True,
        )

    with open(jsonl_path, "w") as jfo:
        # 1. 900s 6w CP-SAT on tiny +1/+2 integer near-misses
        for h10 in ("2065174404", "88a7c40956", "84ae3dd7ee"):
            rec = by_h10[h10]
            if not is_won(rec):
                record(ac.run_cpsat(rec, 900, 6, work_dir), jfo)

        # 2. 2x parallel 2400s SPB on mid-size improvers
        t2 = [
            (by_h10["6ad341a037"], 2400, 9393, work_dir, 5500),
            (by_h10["e261b085f6"], 2400, 9394, work_dir, 5500),
            (by_h10["8e1a344085"], 1800, 9395, work_dir, 5500),
            (by_h10["84ae3dd7ee"], 1800, 9396, work_dir, 5500),
        ]
        t2 = [t for t in t2 if not is_won(t[0])]
        if t2:
            with ProcessPoolExecutor(max_workers=2) as ex:
                for f in as_completed([ex.submit(_spb_task, t) for t in t2]):
                    record(f.result(), jfo)

        # 3. 1x 2400s SPB on 11.15M railway-timetabling improvers
        for h10, sd in (("51b87e0420", 9391), ("aa5346e0ca", 9392)):
            rec = by_h10[h10]
            if not is_won(rec):
                record(ac.run_spb(rec, 2400, sd, work_dir, mem_mb=11000), jfo)

    summary = {
        "branch": "J9 Branch 3a (Deep Follow-Up on Branch 3 Improvers)",
        "total_runs": len(runs),
        "new_wins_count": len(wins_new),
        "new_wins": wins_new,
        "runs": runs,
    }
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n[{ac.now_s()}] BRANCH 3a DONE: total_runs={len(runs)}, new_wins={len(wins_new)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
