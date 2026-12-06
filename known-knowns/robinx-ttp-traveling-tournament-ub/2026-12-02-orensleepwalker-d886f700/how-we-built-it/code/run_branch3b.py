"""
Junction-13 Branch 3b (`scans/2026-11-28-ttp-charlie/run_branch3b.py`, ~22 min):
Final Branch 3 Tier 2 `n = 6m + 4` target: `NFL28` (`UB 592,321`, `top_t0 = +3.28%`)
using our Branch 3a Optimal-Apex `Staggered P_3` winning recipe!
"""
import json
import os
import sys

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import run_branch3a as r3a  # noqa: E402

OUT_JSONL = os.path.join(tio.LOGS_DIR, "branch3b.jsonl")


def main():
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="branch3b", targets=["NFL28"])
    rec = r3a.run_3a_one("NFL28", bmap["NFL28"], base_seed=371001, ttsa_secs=1100.0, cp_secs=150.0)
    rec["tag"] = "branch3b"
    with open(OUT_JSONL, "a") as jf:
        jf.write(json.dumps(rec) + "\n")
    tio.log_pid("done", stage="branch3b", wins=(1 if rec["win"] else 0), count=1)


if __name__ == "__main__":
    main()
