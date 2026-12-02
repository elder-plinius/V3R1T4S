"""
Shared TTP I/O, Dual Validator (`ttp_check.py` + `RobinX`), Novelty Auditor, & PID Logger
(`scans/2026-11-28-ttp-charlie/ttp_io.py`)
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

CHARLIE_DIR = os.path.dirname(os.path.abspath(__file__))
SCANS_DIR = os.path.dirname(CHARLIE_DIR)
SCOUT_DIR = os.path.join(SCANS_DIR, "2026-11-28-ttp-scout")
ROBINX_BIN = os.path.join(SCANS_DIR, "2026-11-26-robinx-build", "src", "RobinX")
WINS_DIR = os.path.join(CHARLIE_DIR, "wins")
LOGS_DIR = os.path.join(CHARLIE_DIR, "logs")
WORK_DIR = os.path.join(CHARLIE_DIR, "work")

sys.path.insert(0, os.path.join(SCOUT_DIR, "code"))
import ttp_check as TC  # noqa: E402


def load_board_map():
    rows = json.load(open(os.path.join(CHARLIE_DIR, "triage_87.json")))
    return {r["name"]: r for r in rows}


def inst_xml_path(name: str) -> str:
    return os.path.join(SCOUT_DIR, "raw", "inst", f"{name}.xml")


def posted_sol_xml_path(name: str) -> str:
    return os.path.join(SCOUT_DIR, "raw", "sol", f"{name}.xml")


def write_dist_file(name: str, out_txt: str) -> int:
    I = TC.load(inst_xml_path(name))
    T = I["teams"]
    n = len(T)
    assert T == list(range(n))
    os.makedirs(os.path.dirname(os.path.abspath(out_txt)), exist_ok=True)
    with open(out_txt, "w") as f:
        f.write(f"{n}\n")
        for i in range(n):
            f.write(" ".join(str(I["D"][(i, j)]) for j in range(n)) + "\n")
    return n


def read_sched_file(sched_path: str):
    return [list(map(int, line.split())) for line in open(sched_path) if line.strip()]


def write_sched_file(rows, sched_path: str):
    os.makedirs(os.path.dirname(os.path.abspath(sched_path)), exist_ok=True)
    with open(sched_path, "w") as f:
        for row in rows:
            f.write(" ".join(map(str, row)) + "\n")


def sched_to_robinx_xml(name: str, rows, out_xml: str, contributor: str = "V3R1T4S"):
    ip = inst_xml_path(name)
    r = ET.parse(ip).getroot()
    sol = ET.Element("Solution")
    md = ET.SubElement(sol, "MetaData")
    ET.SubElement(md, "InstanceName").text = r.find("MetaData/InstanceName").text
    ET.SubElement(md, "Contributor").text = contributor
    ET.SubElement(md, "Date").text = time.strftime("%Y-%m-%d")
    gs = ET.SubElement(sol, "Games")
    for t, row in enumerate(rows):
        for s, v in enumerate(row):
            if v > 0:
                ET.SubElement(gs, "ScheduledMatch", home=str(t), away=str(v - 1), slot=str(s))
    ET.indent(sol)
    os.makedirs(os.path.dirname(os.path.abspath(out_xml)), exist_ok=True)
    ET.ElementTree(sol).write(out_xml, encoding="UTF-8", xml_declaration=True)


def verify_solution_xml(name: str, sol_xml: str):
    """Run BOTH independent `ttp_check.py` AND source-built `RobinX`, plus count games differing from posted XML."""
    ip = inst_xml_path(name)
    I = TC.load(ip)
    games = TC.games_of(sol_xml)
    bad, tr_chk = TC.check(I, games)
    if bad:
        raise ValueError(f"[{name}] ttp_check INVALID ({tr_chk}): {bad[:3]}")

    proc = subprocess.run([ROBINX_BIN, "-i", ip, "-s", sol_xml], capture_output=True, text=True)
    out = (proc.stdout or "") + "\n" + (proc.stderr or "")
    m = re.search(r"Objective:\s+(\d+)\s+(\d+)", out)
    if not m:
        raise ValueError(f"[{name}] RobinX parse failed: {out[-300:]}")
    rx_infeas, rx_obj = int(m.group(1)), int(m.group(2))
    if rx_infeas != 0 or rx_obj != tr_chk:
        raise ValueError(f"[{name}] RobinX mismatch: Objective {rx_infeas} {rx_obj} vs ttp_check {tr_chk}")

    # Read-only novelty check against posted solution XML (`(home, away, slot)` triples)
    posted_games = set(TC.games_of(posted_sol_xml_path(name)))
    our_games = set(games)
    total_games = len(our_games)
    diff_games = len(our_games - posted_games)
    # Also check slot-reversed symmetry just in case!
    R = len(I["slots"])
    rev_games = {(h, a, R - 1 - s) for (h, a, s) in our_games}
    diff_games_rev = len(rev_games - posted_games)
    eff_diff = min(diff_games, diff_games_rev)

    sha = hashlib.sha256(open(sol_xml, "rb").read()).hexdigest()
    return {
        "valid": True,
        "travel": tr_chk,
        "ttp_check": f"valid {tr_chk}",
        "robinx": f"Objective: {rx_infeas} {rx_obj}",
        "total_games": total_games,
        "diff_games": eff_diff,
        "diff_pct": round(100.0 * eff_diff / max(1, total_games), 1),
        "sha256": sha,
    }


def log_pid(event: str, **kwargs):
    os.makedirs(LOGS_DIR, exist_ok=True)
    rec = {"event": event, "pid": os.getpid(), "pgid": os.getpgrp(), "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    rec.update(kwargs)
    with open(os.path.join(LOGS_DIR, "active_pids.jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")
