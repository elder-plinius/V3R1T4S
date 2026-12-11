"""
Junction-19 Overnight Phase 4 Bonus Stage 3 Finisher (`run_j19_s3_finish.py`, ~55 min, inside 7.0h cap):
Both INCR32 (+70 pts / +0.05%, last_imp=1447s/1500s) and LINE32 (+22 pts / +0.25%, last_imp=1369s/1500s)
were actively dropping at the buzzer! Runs 6x checkpoint continuation (1,500s + 240s CP-SAT) on each.
"""
import datetime
import json
import os
import sys
import time

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CHARLIE_DIR)
import ttp_io as tio  # noqa: E402
import run_j19_overnight as rjov  # noqa: E402

SAVED_OV = os.path.join(tio.WORK_DIR, "saved_j19_ov")
OUT_JSONL = os.path.join(tio.LOGS_DIR, "j19_overnight.jsonl")


def main():
    t0 = time.time()
    bmap = tio.load_board_map()
    tio.log_pid("start", stage="j19_s3_finish", targets=["INCR32", "LINE32"])
    wins = 0
    specs = [
        ("INCR32", os.path.join(SAVED_OV, "INCR32_142662.sched"), 891001),
        ("LINE32", os.path.join(SAVED_OV, "LINE32_8954.sched"),   892001),
    ]
    for nm, ck, sd in specs:
        rec = rjov.run_sh3_job(
            nm, bmap[nm], "p4_s3", sd, t0,
            ttsa_secs=1500.0, cp_secs=240.0,
            ckpt_path=ck, n_ckpt_workers=6,
            modes=[10, 11, 10, 11, 11, 11],
        )
        if rec["win"]:
            wins += 1
        with open(OUT_JSONL, "a") as jf:
            jf.write(json.dumps(rec) + "\n")
    el_m = (time.time() - t0) / 60.0
    tio.log_pid("done", stage="j19_s3_finish", wins=wins, count=2, elapsed_mins=round(el_m, 1))
    print(f"[{rjov.now_s()}] === STAGE 3 FINISHER COMPLETE ({el_m:.1f}m): {wins}/2 NEW WORLD RECORDS ===", flush=True)


if __name__ == "__main__":
    main()
