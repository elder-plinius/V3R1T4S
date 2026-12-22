#!/usr/bin/env python3
"""
J10 Branch 1.3: Hard Exact-Gap S/M Pool (~102 targets: 43S + 59M, 0L).
Runs Loandra 2.2 (-preprocess -cb-local-search, 300s cap) at:
  - 3x parallel (mem=4200 MB) on S (<= 500k clauses)
  - 2x parallel (mem=6200 MB) on M (500k - 5M clauses)
Includes in-slot fallback to -no-preprocess -cb-local-search if primary returns
no cost in < 240s and >= 60s remain in its 300s slot.
Rolls unfinished + non-win/non-tie strict improvements into 1.3a (unrun).
"""
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import os
import resource
import sys
import time

import anytime_common as ac
import loandra_common as lc
import recon_b5_scan as r5

CHARLIE_DIR = lc.CHARLIE_DIR
WORK_DIR = os.path.join(CHARLIE_DIR, "work")

B12_H10 = {
    "120300a787", "aea9c8a623", "52a8c39865", "7f0e69e772", "afab05a89e",
    "ec6e2d4ae1", "0176480087", "2065174404", "4d1e07ae29",
    "76f95f6c10", "6d79a21316", "84ae3dd7ee", "f891f51339", "4c1825b8c1",
    "8e1a344085", "add8b67c70", "f980ce9d08", "df26d31e58", "c11072a5d2",
    "e261b085f6", "7505535bd2",
    "51b87e0420", "6ad341a037", "997857e847", "f6b1ac2b4f",
    "aa5346e0ca", "fcb898bbb6", "ebbfbaaa32", "5422a57691",
}
B14_H10 = {
    "fd58cc4b60", "8225ef237f", "ad8d7cb84c", "f23e50983d", "5d52d65c28",
    "6f856da5e0", "1482d86c94", "8b020030f0", "f22a9b9391", "38753c1a62",
    "e663d06d76",
}


def load_b13_targets() -> tuple[list[dict], list[dict]]:
    with open(os.path.join(ac.LOGS_DIR, "j10_branch1_1_summary.json")) as f:
        d11 = json.load(f)
    b11_h10 = {(r.get("hash") or r.get("h10"))[:10] for r in d11["results"]}

    with open(os.path.join(CHARLIE_DIR, "triage_open.json")) as f:
        triage = json.load(f)
    triage_by_h10 = {r["hash"][:10]: r for r in triage["eligible_open"]}

    all_open = r5.load_targets()
    small_targets = []
    mid_targets = []
    for t in all_open:
        h10 = t["h10"]
        if h10 in b11_h10 or h10 in B12_H10 or h10 in B14_H10:
            continue
        raw = triage_by_h10[h10]
        rec = {
            "h10": h10,
            "hash": raw["hash"],
            "family": raw["family"],
            "best_known_cost": int(raw["best_known_cost"]),
            "category": raw.get("category"),
            "path": t["path"],
            "nc": int(t["nc"]),
            "prior_best": t["prior_best"],
        }
        if rec["nc"] <= 500_000:
            small_targets.append(rec)
        elif rec["nc"] <= 5_000_000:
            mid_targets.append(rec)
        else:
            raise ValueError(f"Unexpected L target in Branch 1.3: {h10} nc={rec['nc']}")

    small_targets.sort(key=lambda x: (x["nc"], x["family"], x["h10"]))
    mid_targets.sort(key=lambda x: (x["nc"], x["family"], x["h10"]))
    return small_targets, mid_targets


def solve_one(rec: dict, mem_mb: int, b13_deadline: float, tier: str) -> dict:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    h10 = rec["h10"]
    bkc = int(rec["best_known_cost"])
    prior_best = rec.get("prior_best")

    banked = ac.best_banked_cost(rec["hash"])
    if banked is not None and banked < bkc:
        return {
            "h10": h10, "hash": rec["hash"], "family": rec["family"], "category": rec.get("category"),
            "tier": tier, "nc": rec["nc"], "bkc": bkc, "prior_best": prior_best,
            "best_cost": banked, "won": True, "newly_won": False, "tie": False, "strict_impr": False,
            "skipped_already_won": True, "skipped_deadline": False, "attempts": [],
        }

    rem = int(b13_deadline - time.time())
    if rem < 45:
        return {
            "h10": h10, "hash": rec["hash"], "family": rec["family"], "category": rec.get("category"),
            "tier": tier, "nc": rec["nc"], "bkc": bkc, "prior_best": prior_best,
            "best_cost": None, "won": False, "newly_won": False, "tie": False, "strict_impr": False,
            "skipped_deadline": True, "attempts": [],
        }

    attempts = []
    primary_secs = min(300, rem)
    primary = lc.run_loandra(
        rec,
        secs=primary_secs,
        work_dir=WORK_DIR,
        extra_args=None,
        solver_label="loandra_pre_ls_300s",
        mem_mb=mem_mb,
    )
    attempts.append(primary)

    if primary.get("cost") is None and primary.get("secs", 0) < 240:
        fb_secs = min(300 - int(primary.get("secs", 0)), int(b13_deadline - time.time()))
        if fb_secs >= 60:
            fb = lc.run_loandra(
                rec,
                secs=fb_secs,
                work_dir=WORK_DIR,
                extra_args=["-no-preprocess", "-cb-local-search"],
                solver_label="loandra_nopre_ls_fb",
                mem_mb=mem_mb,
            )
            attempts.append(fb)

    best_cost = None
    best_solver = None
    newly_won = False
    new_win_rec = None
    for a in attempts:
        c = a.get("cost")
        if c is not None and (best_cost is None or c < best_cost):
            best_cost = c
            best_solver = a.get("solver")
        if a.get("banked"):
            newly_won = True
            new_win_rec = a

    won = newly_won or (best_cost is not None and best_cost < bkc)
    tie = (not won) and (best_cost is not None and best_cost == bkc)
    strict_impr = (
        (not won)
        and (not tie)
        and (best_cost is not None)
        and (prior_best is None or best_cost < prior_best)
    )

    return {
        "h10": h10,
        "hash": rec["hash"],
        "family": rec["family"],
        "category": rec.get("category"),
        "tier": tier,
        "nc": rec["nc"],
        "bkc": bkc,
        "prior_best": prior_best,
        "best_cost": best_cost,
        "best_solver": best_solver,
        "won": won,
        "newly_won": newly_won,
        "new_win_rec": new_win_rec,
        "tie": tie,
        "strict_impr": strict_impr,
        "skipped_deadline": False,
        "attempts": attempts,
    }


def main() -> int:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    os.makedirs(WORK_DIR, exist_ok=True)
    os.makedirs(ac.LOGS_DIR, exist_ok=True)

    small_targets, mid_targets = load_b13_targets()
    total = len(small_targets) + len(mid_targets)
    if "--check" in sys.argv:
        print(f"CHECK_OK total={total} S={len(small_targets)} M={len(mid_targets)}")
        return 0

    t0 = time.time()
    b13_deadline = float(sys.argv[1]) if len(sys.argv) >= 2 else (t0 + 15600.0)

    jsonl_path = os.path.join(ac.LOGS_DIR, "j10_branch1_3.jsonl")
    summary_path = os.path.join(ac.LOGS_DIR, "j10_branch1_3_summary.json")

    results = []
    wins_new = []
    new_ties = []
    strict_imprs = []
    unfinished = []

    print(
        f"[{ac.now_s()}] [1.3] Starting Branch 1.3: total={total} (S={len(small_targets)} @3x/4200MB, "
        f"M={len(mid_targets)} @2x/6200MB), budget={int(b13_deadline - t0)}s",
        flush=True,
    )

    with open(jsonl_path, "w") as jfo:
        for tier_name, pool, workers, mem_mb in [
            ("S", small_targets, 3, 4200),
            ("M", mid_targets, 2, 6200),
        ]:
            if not pool:
                continue
            print(f"[{ac.now_s()}] [1.3-{tier_name}] Launching {len(pool)} targets ({workers}x, {mem_mb} MB)...", flush=True)
            with ProcessPoolExecutor(max_workers=workers) as ex:
                futs = [ex.submit(solve_one, rec, mem_mb, b13_deadline, tier_name) for rec in pool]
                for idx, fut in enumerate(as_completed(futs), 1):
                    res = fut.result()
                    results.append(res)
                    jfo.write(json.dumps(res) + "\n")
                    jfo.flush()

                    if res.get("skipped_deadline"):
                        unfinished.append(res["h10"])
                    elif res.get("newly_won") and res.get("new_win_rec"):
                        wins_new.append(res["new_win_rec"])
                    elif res.get("tie"):
                        new_ties.append({
                            "h10": res["h10"], "hash": res["hash"], "family": res["family"],
                            "bkc": res["bkc"], "cost": res["best_cost"], "solver": res.get("best_solver"),
                        })
                    elif res.get("strict_impr"):
                        strict_imprs.append({
                            "h10": res["h10"], "hash": res["hash"], "family": res["family"],
                            "prior": res["prior_best"], "new": res["best_cost"], "bkc": res["bkc"],
                            "solver": res.get("best_solver"),
                        })

                    st = "SKIP_DEADLINE" if res.get("skipped_deadline") else (
                        "WIN" if res.get("newly_won") else (
                            "TIE" if res.get("tie") else (
                                "IMPR" if res.get("strict_impr") else (
                                    f"FEAS({res['best_cost']})" if res.get("best_cost") is not None else res["attempts"][-1]["status"]
                                )
                            )
                        )
                    )
                    if st in ("WIN", "TIE", "IMPR") or idx % 10 == 0 or idx == len(pool):
                        print(
                            f"[{ac.now_s()}] [1.3-{tier_name} {idx}/{len(pool)}] {res['h10']} ({res['family']}) -> {st} "
                            f"(wins={len(wins_new)}, ties={len(new_ties)}, imprs={len(strict_imprs)}, unfin={len(unfinished)})",
                            flush=True,
                        )

    completed_count = sum(1 for r in results if not r.get("skipped_deadline"))
    no_model_count = sum(1 for r in results if not r.get("skipped_deadline") and r.get("best_cost") is None)
    b13a_targets = list(unfinished) + [x["h10"] for x in strict_imprs]
    elapsed_s = round(time.time() - t0, 2)

    summary = {
        "branch": "J10 Branch 1.3 (Loandra 2.2 -preprocess/-no-preprocess fallback on S/M T3/T4)",
        "total_targets": total,
        "completed_count": completed_count,
        "unfinished_count": len(unfinished),
        "unfinished": unfinished,
        "no_model_count": no_model_count,
        "new_wins_count": len(wins_new),
        "new_wins": wins_new,
        "new_ties_count": len(new_ties),
        "new_ties": new_ties,
        "strict_improvements_count": len(strict_imprs),
        "strict_improvements": strict_imprs,
        "stemmed_1_3a": len(b13a_targets) > 0,
        "branch_1_3a_targets": b13a_targets,
        "elapsed_s": elapsed_s,
        "results": results,
    }
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)

    print(
        f"\n[{ac.now_s()}] BRANCH 1.3 DONE in {elapsed_s}s: completed={completed_count}/{total}, "
        f"wins={len(wins_new)}, ties={len(new_ties)}, imprs={len(strict_imprs)}, "
        f"unfin={len(unfinished)}, no_model={no_model_count}, stem_1_3a={len(b13a_targets)}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
