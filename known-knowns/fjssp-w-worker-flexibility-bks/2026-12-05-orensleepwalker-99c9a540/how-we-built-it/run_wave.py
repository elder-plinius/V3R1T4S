"""Autonomous Wave Controller for the 9 Remaining FJSSP-W Instances.
Enforces:
- Hard deadline: 2026-11-16 08:35:00 local time (5 minutes before 08:40 AM cap).
- 4 GB memory limit (RLIMIT_AS) per solver process.
- Max 6 CPU cores concurrently (e.g. 2 parallel x 3 workers, or 1 parallel x 6 workers).
- Automatic verification with fjsspw.check and live updates to final_91_records.json.

Usage:
  python3 -I run_wave.py <wave_name> <secs_per_inst> <parallel> <workers> <seed> <mode> [cell1,cell2,...]
"""
import os, sys, json, time, datetime, subprocess, threading, resource

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

PR868_DIR = "WORKSPACE/scans/2026-11-15-pr868-filter"
DATA_INST = os.path.join(PR868_DIR, "data/inst")
RECORDS_PATH = "WORKSPACE/scans/final_91_records.json"
PY = "WORKSPACE/.venv-optiwindnet/bin/python"
ENGINE_PY = os.path.join(HERE, "hybrid_engine.py")

sys.path.insert(0, os.path.join(PR868_DIR, "attempts/common/code"))
import fjsspw


def get_deadline_epoch():
    now = datetime.datetime.now()
    target = now.replace(hour=8, minute=35, second=0, microsecond=0)
    if now.hour >= 9:
        target += datetime.timedelta(days=1)
    return target.timestamp()


DEADLINE = get_deadline_epoch()


def limit_memory():
    max_mem = 4 * 1024 * 1024 * 1024
    resource.setrlimit(resource.RLIMIT_AS, (max_mem, max_mem))


def main():
    wave_name = sys.argv[1]
    secs_per_inst = float(sys.argv[2])
    parallel = int(sys.argv[3])
    workers = int(sys.argv[4])
    seed = int(sys.argv[5])
    mode = sys.argv[6]
    filter_cells = set(sys.argv[7].split(",")) if len(sys.argv) > 7 and sys.argv[7] else None

    os.makedirs("out", exist_ok=True)
    open("run.pid", "w").write(
        f"pid {os.getpid()} pgid {os.getpgid(0)} wave {wave_name} started {time.strftime('%Y-%m-%d %H:%M:%S')}\n"
    )

    records = json.load(open(RECORDS_PATH))
    open_targets = [
        r for r in records
        if r["status"] in ("TIED", "TRAILING")
        and (filter_cells is None or r["cell"] in filter_cells)
    ]

    # Sort priority: TRAILING first, then smallest (pr868 - best_bound) gap
    open_targets.sort(key=lambda r: (0 if r["status"] == "TRAILING" else 1, r["pr868"] - (r["best_bound"] or 0)))

    queue = list(open_targets)
    lock = threading.Lock()
    wave_results = []
    breakthroughs = []

    def worker_fn():
        while True:
            rem_wall = DEADLINE - time.time()
            if rem_wall <= 15.0:
                return
            with lock:
                if not queue:
                    return
                item = queue.pop(0)

            cell = item["cell"]
            inst_file = item["instance"]
            pr868 = item["pr868"]
            inst_stem = inst_file.replace(".fjs", "")
            out_json = os.path.join(HERE, "out", f"{inst_stem}.json")
            wave_log = os.path.join(HERE, "out", f"{inst_stem}_{wave_name}.log")

            run_secs = min(secs_per_inst, max(10.0, rem_wall - 10.0))
            cmd = [
                PY, "-I", ENGINE_PY,
                cell,
                os.path.join(DATA_INST, inst_file),
                str(pr868),
                str(round(run_secs, 1)),
                str(workers),
                str(seed),
                out_json,
                mode,
            ]

            t0 = time.time()
            p = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                preexec_fn=limit_memory,
                env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"),
            )
            elapsed = round(time.time() - t0, 1)

            with open(wave_log, "w") as fh:
                fh.write(p.stdout + "\n--- stderr\n" + p.stderr[-3000:])

            if os.path.exists(out_json):
                d = json.load(open(out_json))
                chk = d.get("checker", {})
                valid = chk.get("valid", False)
                mk = chk.get("makespan")
                bd = d.get("bound", 0)
                algo = d.get("algo", mode)
                events = d.get("events", [])

                with lock:
                    # Update master final_91_records.json atomically
                    cur_recs = json.load(open(RECORDS_PATH))
                    for r in cur_recs:
                        if r["cell"] == cell:
                            old_mk = r["best_makespan"]
                            old_bd = r["best_bound"] or 0
                            updated = False
                            if valid and mk is not None and (old_mk is None or mk < old_mk):
                                r["best_makespan"] = mk
                                r["best_path"] = out_json
                                r["diff"] = mk - pr868
                                updated = True
                            if bd is not None and bd > old_bd:
                                r["best_bound"] = bd
                                updated = True
                            if r["best_makespan"] is not None and r["best_makespan"] < pr868:
                                r["status"] = "BEATS_PR868"
                                breakthroughs.append({
                                    "type": "BEATS_PR868",
                                    "cell": cell,
                                    "instance": inst_file,
                                    "pr868": pr868,
                                    "new_mk": r["best_makespan"],
                                    "diff": r["best_makespan"] - pr868,
                                    "bound": r["best_bound"],
                                    "valid": valid,
                                    "seconds": elapsed,
                                    "algo": algo,
                                    "events": events,
                                })
                            elif r["best_bound"] is not None and r["best_bound"] >= pr868:
                                r["status"] = "CLOSED"
                                r["diff"] = 0
                                breakthroughs.append({
                                    "type": "CLOSED_OPTIMAL",
                                    "cell": cell,
                                    "instance": inst_file,
                                    "pr868": pr868,
                                    "new_mk": r["best_makespan"],
                                    "diff": 0,
                                    "bound": r["best_bound"],
                                    "valid": valid,
                                    "seconds": elapsed,
                                    "algo": algo,
                                    "events": events,
                                })
                            elif r["best_makespan"] == pr868:
                                r["status"] = "TIED"
                                r["diff"] = 0
                            wave_results.append({
                                "cell": cell,
                                "pr868": pr868,
                                "old_mk": old_mk,
                                "new_mk": r["best_makespan"],
                                "old_bd": old_bd,
                                "new_bd": r["best_bound"],
                                "status": r["status"],
                                "valid": valid,
                                "seconds": elapsed,
                                "events": events,
                            })
                            break
                    tmp_rec = RECORDS_PATH + ".part"
                    json.dump(cur_recs, open(tmp_rec, "w"), indent=2)
                    os.replace(tmp_rec, RECORDS_PATH)

    threads = [threading.Thread(target=worker_fn) for _ in range(parallel)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    # Write wave summary report
    lines = [
        f"# Wave {wave_name} Results",
        "",
        f"Completed at {time.strftime('%Y-%m-%d %H:%M:%S')}. Mode: {mode}, {secs_per_inst}s/inst, {parallel}x{workers} cores, seed {seed}.",
        "",
        "| Cell | PR #868 | Old Makespan | New Makespan | Old Bound | New Bound | Status | Valid | Time (s) | Events |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in wave_results:
        ev_str = "; ".join(r["events"][-2:]) if r["events"] else "-"
        lines.append(
            f"| {r['cell']} | {r['pr868']} | {r['old_mk']} | **{r['new_mk']}** | {r['old_bd']} | **{r['new_bd']}** | **{r['status']}** | {r['valid']} | {r['seconds']}s | {ev_str} |"
        )
    if breakthroughs:
        lines.append("")
        lines.append("## BREAKTHROUGHS ACHIEVED")
        for b in breakthroughs:
            lines.append(f"- **{b['type']}**: `{b['cell']}` ({b['instance']}) -> Makespan: {b['new_mk']} (PR868: {b['pr868']}, diff: {b['diff']}), Bound: {b['bound']}, Valid: {b['valid']}, Time: {b['seconds']}s, Algo: {b['algo']}")

    report_text = "\n".join(lines) + "\n"
    open(f"WAVE_{wave_name}.md", "w").write(report_text)
    print(report_text, flush=True)


if __name__ == "__main__":
    main()
