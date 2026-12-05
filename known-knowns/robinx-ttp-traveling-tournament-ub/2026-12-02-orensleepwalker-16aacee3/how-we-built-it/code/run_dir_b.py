"""
Direction B Runner: Checkpointed TTP-v4 Doubling Ladder on `CIRC38`, `GAL32`, `GAL38`
(`scans/2026-11-28-ttp-charlie/run_dir_b.py`)
"""
import os
import shutil
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import run_overnight_tier1 as ov  # noqa: E402

OUT_JSONL = os.path.join(tio.LOGS_DIR, "dir_b.jsonl")


def main():
    t0 = time.time()
    max_hours = 2.5
    deadline = t0 + max_hours * 3600.0
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="dir_b", instances=["CIRC38", "GAL32", "GAL38"])

    state = {
        "started_at": ov.now_iso(),
        "t0": t0,
        "deadline": deadline,
        "max_hours": max_hours,
        "active_job": None,
        "new_wins": [],
        "tiers": {
            "circ38": {"status": "pending", "current_mult": 2, "won": {}, "alive": {}, "stalled": {}},
            "gal_spikes": {"status": "pending", "current_mult": 1, "won": {}, "alive": {}, "stalled": {}},
        },
        "finished": False,
    }
    seed_counter = [300]

    # 1. CIRC38: starts at 2x (where it hit +26 pts = +0.23%) and saves checkpoint for 4x -> 8x!
    ov.run_tier_loop(
        tier_name="circ38",
        instances=["CIRC38"],
        bmap=bmap,
        base_ttsa=175.0,
        base_cpsat=75.0,
        start_mult=2,
        profile="standard",
        first_pass_pct_cut=3.5,
        prior_bests={},
        state=state,
        out_jsonl=OUT_JSONL,
        seed_counter=seed_counter,
    )

    # 2. GAL32 + GAL38: 1x -> 2x -> 4x -> 8x with 2-opt 3D TSP ring + checkpoint continuation!
    ov.run_tier_loop(
        tier_name="gal_spikes",
        instances=["GAL32", "GAL38"],
        bmap=bmap,
        base_ttsa=175.0,
        base_cpsat=75.0,
        start_mult=1,
        profile="standard",
        first_pass_pct_cut=3.5,
        prior_bests={},
        state=state,
        out_jsonl=OUT_JSONL,
        seed_counter=seed_counter,
    )

    if os.path.exists(ov.CKPT_DIR):
        shutil.rmtree(ov.CKPT_DIR, ignore_errors=True)
    tio.log_pid("done", stage="dir_b", new_wins=len(state["new_wins"]))
    print(f"\n[{ov.now_iso()}] === DIRECTION B COMPLETE: {len(state['new_wins'])} new full wins ===", flush=True)


if __name__ == "__main__":
    main()
