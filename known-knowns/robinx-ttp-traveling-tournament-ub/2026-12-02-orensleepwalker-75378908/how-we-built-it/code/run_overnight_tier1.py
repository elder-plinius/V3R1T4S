"""
8-Hour Depth-First Overnight Tier 1 Orchestrator (`1A -> 1B -> 1C`)
(`scans/2026-11-28-ttp-charlie/run_overnight_tier1.py`)

Rules:
  - 100% fresh starts & self-checkpoint continuation (`work/ckpts/best_<NAME>.sched`, NEVER reads `raw/sol/`).
  - Depth-first priority: squeeze each tier completely (keep 2x-ing every non-won, non-stalled survivor
    until all are won or stalled) before advancing to the next tier (`1A -> 1B -> 1C`).
  - Hard wall-clock cap: `max_hours` (default 8.0h). Stops cleanly before starting any pass that would overrun.
  - Zero Telegram notifications (strictly silent; writes live status to `logs/overnight_status.json`).
"""
import argparse
import datetime
import json
import os
import shutil
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import run_ttp_stage as rts  # noqa: E402

CKPT_DIR = os.path.join(tio.WORK_DIR, "ckpts")
STATUS_JSON = os.path.join(tio.LOGS_DIR, "overnight_status.json")

# Live Tier 1A survivors after Stage 1 (1x) + Branch A (2x):
# (INCR10 & LINE26 already won; CIRC24 stalled in 2x at 25s/350s; 9 others stalled at +4.3%..+9.4%)
TIER1A_SEED_STATE = {
    "INCR20": 23034,  # +40 (+0.17%)
    "CIRC38": 11196,  # +26 (+0.23%)
    "INCR26": 64316,  # +780 (+1.23%)
    "CIRC26": 3930,   # +48 (+1.24%)
}


def now_iso():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def write_status(state: dict):
    state["updated_at"] = now_iso()
    state["elapsed_mins"] = round((time.time() - state["t0"]) / 60.0, 1)
    state["remaining_mins"] = round(max(0.0, state["deadline"] - time.time()) / 60.0, 1)
    tmp = STATUS_JSON + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=2)
    os.replace(tmp, STATUS_JSON)


def is_alive_after_doubling(rec: dict, prev_best: int, target_ub: int, ttsa_secs: float, cold_1a_grace: bool = False):
    """Strict stall gate: returns (alive: bool, reason: str)."""
    new_tr = rec["cpsat_best"]
    if new_tr < target_ub:
        return False, "WON"
    prev_gap = max(1, prev_best - target_ub)
    new_gap = new_tr - target_ub
    best_tr = min(prev_best, new_tr)
    best_gap_pct = 100.0 * (best_tr - target_ub) / target_ub
    closed_frac = (prev_gap - new_gap) / prev_gap if new_gap < prev_gap else 0.0
    late_active = (rec["last_imp_sec"] >= 0.75 * ttsa_secs) or (rec["cpsat_gain"] > 0)

    if closed_frac >= 0.25:
        return True, f"closed {closed_frac * 100:.1f}% of gap ({prev_gap}->{new_gap})"
    if (new_gap < prev_gap) and late_active and (best_gap_pct <= 1.5):
        return True, f"improved + late active ({rec['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s, gap {best_gap_pct:.2f}%)"
    if cold_1a_grace and late_active and (best_gap_pct <= 0.6) and (100.0 * new_gap / target_ub <= 1.2):
        return True, f"cold-4x grace: late active within {best_gap_pct:.2f}% best / {100.0 * new_gap / target_ub:.2f}% run"
    return False, f"stalled (closed {closed_frac * 100:.1f}%, gap {best_gap_pct:.2f}%, last_imp {rec['last_imp_sec']:.0f}s/{ttsa_secs:.0f}s)"


def run_tier_loop(
    tier_name: str,
    instances: list,
    bmap: dict,
    base_ttsa: float,
    base_cpsat: float,
    start_mult: int,
    profile: str,
    first_pass_pct_cut: float,
    prior_bests: dict,
    state: dict,
    out_jsonl: str,
    seed_counter: list,
):
    """Run depth-first geometric doubling on `instances` until all are won, stalled, or deadline hit."""
    os.makedirs(CKPT_DIR, exist_ok=True)
    tier_st = state["tiers"][tier_name]
    alive = list(instances)
    mult = start_mult
    first_round = True

    while alive:
        ttsa_s = base_ttsa * mult
        cpsat_s = base_cpsat * mult
        est_one = ttsa_s + cpsat_s + 50.0
        rem = state["deadline"] - time.time()
        if rem < est_one:
            print(
                f"[{now_iso()}] [{tier_name} {mult}x] Stopping before round: need ~{est_one/60:.1f}m, only {rem/60:.1f}m left in cap.",
                flush=True,
            )
            tier_st["status"] = f"time_capped_at_{mult}x"
            write_status(state)
            return False

        print(
            f"\n[{now_iso()}] === Starting {tier_name} {mult}x ({len(alive)} rows: {alive}) | "
            f"ttsa={ttsa_s:.0f}s cpsat={cpsat_s:.0f}s profile={profile} | rem={rem/60:.1f}m ===",
            flush=True,
        )
        tier_st["status"] = f"running_{mult}x"
        tier_st["current_mult"] = mult
        write_status(state)

        next_alive = []
        for name in alive:
            rem = state["deadline"] - time.time()
            if rem < est_one:
                print(
                    f"[{now_iso()}] [{tier_name} {mult}x {name}] Time cap reached ({rem/60:.1f}m < {est_one/60:.1f}m). Exiting cleanly.",
                    flush=True,
                )
                tier_st["status"] = f"time_capped_during_{mult}x"
                write_status(state)
                return False

            binfo = bmap[name]
            target_ub = binfo["target_ub"]
            ckpt_path = os.path.join(CKPT_DIR, f"best_{name}.sched")
            had_ckpt = os.path.exists(ckpt_path)

            state["active_job"] = f"{tier_name} {mult}x {name} (started {now_iso()})"
            write_status(state)

            seed_counter[0] += 1
            base_seed = 9000001 + seed_counter[0] * 100003
            tag = f"{tier_name}_{mult}x"
            rec = rts.solve_instance(
                name,
                binfo,
                ttsa_secs=ttsa_s,
                cpsat_secs=cpsat_s,
                base_seed=base_seed,
                tag=tag,
                profile=profile,
                ckpt_in=ckpt_path if had_ckpt else None,
                ckpt_out=ckpt_path,
            )
            with open(out_jsonl, "a") as jf:
                jf.write(json.dumps(rec) + "\n")

            prev_best = prior_bests.get(name)
            cur_tr = rec["cpsat_best"]
            best_tr = min(prev_best, cur_tr) if prev_best is not None else cur_tr
            prior_bests[name] = best_tr

            if rec["win"]:
                tier_st["won"][name] = {
                    "travel": cur_tr,
                    "target_ub": target_ub,
                    "delta": cur_tr - target_ub,
                    "round": f"{mult}x",
                    "win_xml": rec["win_xml"],
                    "sha256": rec["sha256"],
                    "diff_pct": rec["diff_pct"],
                }
                state["new_wins"].append({
                    "tier": tier_name,
                    "name": name,
                    "travel": cur_tr,
                    "target_ub": target_ub,
                    "delta": cur_tr - target_ub,
                    "round": f"{mult}x",
                    "win_xml": rec["win_xml"],
                })
                # Remove checkpoint for won instance to keep work/ tiny
                if os.path.exists(ckpt_path):
                    os.remove(ckpt_path)
                print(f"[{now_iso()}] >>> {tier_name} {mult}x {name}: FULL WIN {cur_tr} vs {target_ub} ({cur_tr - target_ub:+d})!", flush=True)
            else:
                if first_round and prev_best is None:
                    # First 1x pass on an untouched tier (`1B` or `1C`)
                    gap_pct = 100.0 * (cur_tr - target_ub) / target_ub
                    late_act = (rec["last_imp_sec"] >= 0.70 * ttsa_s) or (rec["cpsat_gain"] > 0)
                    keep = (gap_pct <= first_pass_pct_cut) or (profile == "small1b" and late_act and gap_pct <= 7.0)
                    reason = f"1x gap={gap_pct:.2f}% (cut={first_pass_pct_cut:.1f}%)"
                else:
                    cold_grace = (tier_name == "tier1a" and mult == 4 and not had_ckpt)
                    keep, reason = is_alive_after_doubling(rec, prev_best, target_ub, ttsa_s, cold_1a_grace=cold_grace)

                entry = {
                    "best": best_tr,
                    "last": cur_tr,
                    "target_ub": target_ub,
                    "gap": best_tr - target_ub,
                    "gap_pct": round(100.0 * (best_tr - target_ub) / target_ub, 2),
                    "round": f"{mult}x",
                    "reason": reason,
                }
                if keep:
                    next_alive.append(name)
                    tier_st["alive"][name] = entry
                    tier_st["stalled"].pop(name, None)
                    print(f"[{now_iso()}] -> {tier_name} {mult}x {name}: SURVIVOR ({reason})", flush=True)
                else:
                    tier_st["stalled"][name] = entry
                    tier_st["alive"].pop(name, None)
                    if os.path.exists(ckpt_path):
                        os.remove(ckpt_path)
                    print(f"[{now_iso()}] -> {tier_name} {mult}x {name}: STALLED ({reason})", flush=True)

            state["active_job"] = None
            write_status(state)

        alive = next_alive
        first_round = False
        mult *= 2

    tier_st["status"] = "completed"
    write_status(state)
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-hours", type=float, default=8.0)
    parser.add_argument("--out-jsonl", type=str, default=os.path.join(tio.LOGS_DIR, "overnight_tier1.jsonl"))
    args = parser.parse_args()

    t0 = time.time()
    deadline = t0 + args.max_hours * 3600.0
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="overnight_tier1", max_hours=args.max_hours)

    state = {
        "started_at": now_iso(),
        "t0": t0,
        "deadline": deadline,
        "max_hours": args.max_hours,
        "active_job": None,
        "new_wins": [],
        "tiers": {
            "tier1a": {"status": "pending", "current_mult": 4, "won": {}, "alive": {}, "stalled": {}},
            "tier1b": {"status": "pending", "current_mult": 1, "won": {}, "alive": {}, "stalled": {}},
            "tier1c": {"status": "pending", "current_mult": 1, "won": {}, "alive": {}, "stalled": {}},
        },
        "finished": False,
    }
    write_status(state)

    seed_counter = [0]
    prior_1a = dict(TIER1A_SEED_STATE)
    ok = run_tier_loop(
        tier_name="tier1a",
        instances=list(TIER1A_SEED_STATE.keys()),
        bmap=bmap,
        base_ttsa=175.0,
        base_cpsat=75.0,
        start_mult=4,
        profile="standard",
        first_pass_pct_cut=3.5,
        prior_bests=prior_1a,
        state=state,
        out_jsonl=args.out_jsonl,
        seed_counter=seed_counter,
    )

    if ok:
        ok = run_tier_loop(
            tier_name="tier1b",
            instances=list(rts.TIER_1B),
            bmap=bmap,
            base_ttsa=120.0,
            base_cpsat=120.0,
            start_mult=1,
            profile="small1b",
            first_pass_pct_cut=5.0,
            prior_bests={},
            state=state,
            out_jsonl=args.out_jsonl,
            seed_counter=seed_counter,
        )

    if ok:
        run_tier_loop(
            tier_name="tier1c",
            instances=list(rts.TIER_1C),
            bmap=bmap,
            base_ttsa=175.0,
            base_cpsat=75.0,
            start_mult=1,
            profile="standard",
            first_pass_pct_cut=3.5,
            prior_bests={},
            state=state,
            out_jsonl=args.out_jsonl,
            seed_counter=seed_counter,
        )

    # Clean up checkpoints directory on exit
    if os.path.exists(CKPT_DIR):
        shutil.rmtree(CKPT_DIR, ignore_errors=True)

    state["finished"] = True
    state["active_job"] = None
    write_status(state)
    tio.log_pid("done", stage="overnight_tier1", new_wins=len(state["new_wins"]))
    print(f"\n[{now_iso()}] === OVERNIGHT TIER 1 COMPLETE: {len(state['new_wins'])} new full wins ===", flush=True)


if __name__ == "__main__":
    main()
