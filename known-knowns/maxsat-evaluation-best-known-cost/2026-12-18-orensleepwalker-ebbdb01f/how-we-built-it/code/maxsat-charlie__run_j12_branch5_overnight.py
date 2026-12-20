#!/usr/bin/env python3
"""
J12 Overnight Branch 5 Runner:
  Phase A (Originals): 5.1 -> 5.2 -> 5.3
  Phase B (Breadth-First Stems): all 'a' stems (5.1a -> 5.2a -> 5.3a), then all 'b' stems, etc.,
                                 until all stem queues are empty or SOLVER_STOP_EPOCH (08:50 AM).

Solvers:
  - NuWLS (built from source in solvers/NuWLS/NuWLS-source-code/nuwls)
  - BandMaxSAT (built from source in solvers/BandMaxSAT/BandMaxSAT)
  - Conditional hinted 6w OR-Tools CP-SAT in stem waves (a/b/c+) on tight S/M improvers (<= +5 or <= 1.0%)

Constraints:
  - RLIMIT_CORE = (0, 0), RLIMIT_AS tiered (4200 MB S@3x, 6200 MB M@2x, 12200 MB L@1x + crash retries)
  - Verification: loandra_common.smart_verify_and_bank (mwds_check for MWDS, wcnf_check.py for all others)
  - Hard cutoff: stops launching before 2026-12-10 08:50:00+02:00 (user hard stop 09:05 AM, no flex)
  - No Telegram, no HTML boards, clean work/ on exit.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
import glob
import json
import os
import re
import resource
import shutil
import subprocess
import sys
import threading
import time
import uuid

import gbdc
import anytime_common as ac
import loandra_common as lc

CHARLIE_DIR = ac.CHARLIE_DIR
WORK_DIR = os.path.join(CHARLIE_DIR, "work")
INCUMBENTS_DIR = os.path.join(ac.LOGS_DIR, "incumbents")
NUWLS_BIN = os.path.join(CHARLIE_DIR, "solvers", "NuWLS", "NuWLS-source-code", "nuwls")
BAND_BIN = os.path.join(CHARLIE_DIR, "solvers", "BandMaxSAT", "BandMaxSAT")

JSONL_PATH = os.path.join(ac.LOGS_DIR, "j12_branch5_overnight.jsonl")
MASTER_SUMMARY_PATH = os.path.join(ac.LOGS_DIR, "j12_branch5_overnight_summary.json")

DEFAULT_STOP_ISO = "2026-12-10T08:50:00+02:00"
HARD_UNSAT_H10 = {"12c0a0daa3", "1aaaf7e279"}

_LOG_LOCK = threading.Lock()


def append_jsonl(rec: dict) -> None:
    line = json.dumps(rec, sort_keys=False)
    with _LOG_LOCK:
        with open(JSONL_PATH, "a") as fo:
            fo.write(line + "\n")
            fo.flush()


def classify_tier(rec: dict) -> str:
    nc = int(rec["h_clauses"]) + int(rec["s_clauses"])
    if nc <= 500_000:
        return "S"
    if nc <= 5_000_000:
        return "M"
    return "L"


def load_pools() -> dict[str, list[dict]]:
    """Reconstruct exact 5.1 / 5.2 / 5.3 open + NO_MODEL pools from disk."""
    with open(os.path.join(CHARLIE_DIR, "triage_open.json")) as fi:
        triage = json.load(fi)
    elig = {r["hash"]: r for r in triage["eligible_open"]}
    by_h10 = {h[:10]: h for h in elig}

    wins: set[str] = set()
    for p in glob.glob(os.path.join(ac.WINS_DIR, "WIN_*.sol")):
        m = re.search(r"_([0-9a-f]{10})_\d+\.sol$", os.path.basename(p))
        if m and m.group(1) in by_h10:
            wins.add(by_h10[m.group(1)])

    best_cost: dict[str, int] = {}

    def walk(obj):
        if isinstance(obj, list):
            for x in obj:
                walk(x)
        elif isinstance(obj, dict):
            h = obj.get("hash")
            if not h and obj.get("h10") in by_h10:
                h = by_h10[obj["h10"]]
            if not h and isinstance(obj.get("instance"), str) and obj["instance"][:10] in by_h10:
                h = by_h10[obj["instance"][:10]]
            if h in elig and obj.get("status") not in ("INVALID", "CRASH", "ERR"):
                for k in ("cost", "best_cost", "final_cost", "best", "best_orig", "orig_cost", "mwds_cost"):
                    v = obj.get(k)
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 0:
                        iv = int(v)
                        if h not in best_cost or iv < best_cost[h]:
                            best_cost[h] = iv
            for v in obj.values():
                if isinstance(v, (dict, list)):
                    walk(v)

    for fp in sorted(glob.glob(os.path.join(ac.LOGS_DIR, "*.json"))):
        if os.path.basename(fp).startswith("j12_branch5_"):
            continue
        try:
            with open(fp) as fi:
                walk(json.load(fi))
        except Exception:
            pass
    for fp in sorted(glob.glob(os.path.join(ac.LOGS_DIR, "*.jsonl"))):
        if os.path.basename(fp).startswith("j12_branch5_"):
            continue
        try:
            with open(fp) as fi:
                for ln in fi:
                    ln = ln.strip()
                    if ln:
                        try:
                            walk(json.loads(ln))
                        except Exception:
                            pass
        except Exception:
            pass

    cached = {
        os.path.basename(p).replace(".wcnf.xz", "")
        for p in glob.glob(os.path.join(CHARLIE_DIR, "inst", "*.wcnf.xz"))
    }
    hard_unsat = {by_h10[h10] for h10 in HARD_UNSAT_H10 if h10 in by_h10}

    p51, p52, p53 = [], [], []
    for h in sorted(cached & set(elig)):
        if h in wins or h in hard_unsat:
            continue
        r = dict(elig[h])
        bkc = int(r["best_known_cost"])
        bc = best_cost.get(h)
        if bc is not None and bc <= bkc:
            continue
        tier = classify_tier(r)
        inst_path = os.path.abspath(os.path.join(CHARLIE_DIR, "inst", f"{h}.wcnf.xz"))
        gap_pct = None if bc is None else ((bc - bkc) / max(1, bkc)) * 100.0
        item = {
            "hash": h,
            "h10": h[:10],
            "family": r["family"],
            "category": r.get("category"),
            "subcategory": r.get("subcategory"),
            "vars": int(r["vars"]),
            "h_clauses": int(r["h_clauses"]),
            "s_clauses": int(r["s_clauses"]),
            "nc": int(r["h_clauses"]) + int(r["s_clauses"]),
            "tier": tier,
            "best_known_cost": bkc,
            "prior_best": bc,
            "gap_pct": gap_pct,
            "path": inst_path,
            "size_bucket": r.get("size_bucket"),
            "incumbent_sol": find_best_existing_incumbent(h[:10]),
            "last_best_solver": None,
        }
        if gap_pct is not None and gap_pct < 0.1:
            p51.append(item)
        elif gap_pct is not None and gap_pct <= 5.0:
            p52.append(item)
        else:
            p53.append(item)

    p51.sort(key=lambda x: x["gap_pct"] if x["gap_pct"] is not None else 1e9)
    p52.sort(key=lambda x: x["gap_pct"] if x["gap_pct"] is not None else 1e9)
    p53.sort(key=lambda x: (0 if x["prior_best"] is None else 1, x["gap_pct"] if x["gap_pct"] is not None else 1e9))
    return {"5.1": p51, "5.2": p52, "5.3": p53}


def find_best_existing_incumbent(h10: str) -> str | None:
    """Return lowest-cost saved .sol in logs/incumbents for h10 if present."""
    if not os.path.isdir(INCUMBENTS_DIR):
        return None
    best = None
    best_p = None
    for fp in glob.glob(os.path.join(INCUMBENTS_DIR, f"*_{h10}_*.sol")):
        m = re.search(r"_(\d+)\.sol$", os.path.basename(fp))
        if m:
            c = int(m.group(1))
            if best is None or c < best:
                best = c
                best_p = fp
    return best_p


def run_sls_solver(
    engine: str,
    bin_path: str,
    rec: dict,
    secs: int,
    seed: int,
    mem_mb: int,
    keep_sol_path: str | None = None,
    solver_label: str | None = None,
) -> dict:
    h, h10, fam, bkc = rec["hash"], rec["h10"], rec["family"], int(rec["best_known_cost"])
    label = solver_label or f"{engine}_{secs}s_s{seed}"
    tag = f"{h10}_{engine}_{seed}_{os.getpid()}_{uuid.uuid4().hex[:6]}"
    plain = os.path.join(WORK_DIR, f"{tag}.wcnf")
    sol = os.path.join(WORK_DIR, f"{tag}.sol")
    t0 = time.time()
    proc = None
    try:
        info = ac.wcnf_xz_to_old_wcnf(rec["path"], plain)
        nv = info["nv"]
        cmd = [bin_path, plain, "-seed", str(seed), "-cutoff", str(secs)]
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            preexec_fn=ac._make_mem_preexec(mem_mb),
        )
        timed_out = False
        try:
            stdout, stderr = proc.communicate(timeout=secs + 25)
        except subprocess.TimeoutExpired:
            timed_out = True
            proc.terminate()
            try:
                stdout, stderr = proc.communicate(timeout=15)
            except subprocess.TimeoutExpired:
                proc.kill()
                stdout, stderr = proc.communicate()

        dt = round(time.time() - t0, 2)
        rc = proc.returncode
        rep = ac.parse_v_model_to_sol(stdout or "", nv, sol)
        if rep is None or not os.path.exists(sol):
            err_l = (stderr or "").lower()
            is_crash = (rc is not None and (rc < 0 or rc in (134, 137, 139))) or ("bad_alloc" in err_l) or ("segmentation" in err_l)
            status = "CRASH" if is_crash else "NO_MODEL"
            return {
                "hash": h, "h10": h10, "family": fam, "tier": rec["tier"], "solver": label,
                "engine": engine, "bkc": bkc, "cost": None, "margin": None, "status": status,
                "crash": is_crash, "rc": rc, "secs": dt, "mem_mb": mem_mb, "timed_out": timed_out,
            }

        ver = lc.smart_verify_and_bank(rec, sol, label, dt)
        if ver is None:
            return {
                "hash": h, "h10": h10, "family": fam, "tier": rec["tier"], "solver": label,
                "engine": engine, "bkc": bkc, "cost": None, "margin": None, "status": "INVALID",
                "crash": False, "rc": rc, "secs": dt, "mem_mb": mem_mb, "timed_out": timed_out,
            }

        ver["h10"] = h10
        ver["tier"] = rec["tier"]
        ver["engine"] = engine
        ver["mem_mb"] = mem_mb
        ver["rc"] = rc
        ver["timed_out"] = timed_out
        ver["crash"] = False
        ver["status"] = "WIN" if ver["cost"] < bkc else ("TIE" if ver["cost"] == bkc else "FEAS")

        if keep_sol_path and ver["cost"] >= bkc:
            os.makedirs(os.path.dirname(keep_sol_path), exist_ok=True)
            shutil.copyfile(sol, keep_sol_path)
            ver["kept_sol"] = keep_sol_path
        return ver

    except Exception as e:
        return {
            "hash": h, "h10": h10, "family": fam, "tier": rec["tier"], "solver": label,
            "engine": engine, "bkc": bkc, "cost": None, "margin": None, "status": f"ERR:{e}",
            "crash": False, "secs": round(time.time() - t0, 2), "mem_mb": mem_mb,
        }
    finally:
        if proc is not None and proc.poll() is None:
            proc.kill()
        for fp in (plain, sol):
            if os.path.exists(fp):
                try:
                    os.remove(fp)
                except OSError:
                    pass


def run_hinted_cpsat_serial(rec: dict, secs: int, hint_sol: str | None, branch_tag: str) -> dict:
    """Run hinted 6w OR-Tools CP-SAT at 12.2 GB RAM (for tight S/M stem targets)."""
    h10 = rec["h10"]
    bkc = int(rec["best_known_cost"])
    old_env = os.environ.get("MAXSAT_MEM_MB")
    os.environ["MAXSAT_MEM_MB"] = "12200"
    keep_tmp = os.path.join(WORK_DIR, f"{h10}_cpsat_{uuid.uuid4().hex[:6]}.sol")
    try:
        res = ac.run_cpsat(
            rec,
            secs=secs,
            threads=6,
            work_dir=WORK_DIR,
            hint_sol=hint_sol,
            solver_label=f"cpsat_6w_{secs}s_{branch_tag}",
        )
        # Note ac.run_cpsat doesn't save keep_sol_path; reuse lc.smart_verify_and_bank telemetry
        res["h10"] = h10
        res["tier"] = rec["tier"]
        res["engine"] = "cpsat_6w"
        res["crash"] = res.get("status") in ("CRASH",)
        return res
    finally:
        if old_env is None:
            os.environ.pop("MAXSAT_MEM_MB", None)
        else:
            os.environ["MAXSAT_MEM_MB"] = old_env
        if os.path.exists(keep_tmp):
            try:
                os.remove(keep_tmp)
            except OSError:
                pass


def wave_timeouts(branch_root: str, wave_level: int, tier: str) -> tuple[int, int, int]:
    """Return (nuwls_secs, band_secs, cpsat_secs) for a branch & wave level."""
    if wave_level == 0:
        if branch_root == "5.1":
            return 300, 300, 0
        if branch_root == "5.2":
            return {"S": (150, 120, 0), "M": (180, 120, 0), "L": (240, 180, 0)}[tier]
        return {"S": (120, 90, 0), "M": (150, 100, 0), "L": (210, 150, 0)}[tier]
    if wave_level == 1:
        return (480, 420, 0) if tier == "L" else (360, 300, 240)
    if wave_level == 2:
        return (660, 540, 0) if tier == "L" else (540, 420, 360)
    return (720, 0, 0) if tier == "L" else (720, 0, 480)


def attack_sls_target(
    rec: dict,
    branch_tag: str,
    branch_root: str,
    wave_level: int,
    mem_mb: int,
    stop_epoch: float,
) -> dict:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    h10, bkc, prior = rec["h10"], int(rec["best_known_cost"]), rec["prior_best"]
    nu_s, bm_s, _ = wave_timeouts(branch_root, wave_level, rec["tier"])
    attempts: list[dict] = []
    best_cost = prior
    best_solver = rec.get("last_best_solver")
    inc_sol = rec.get("incumbent_sol")
    won = False
    tie = False
    crashed = False
    unfinished = False
    t0 = time.time()

    def clamp_secs(planned: int) -> int:
        rem = int(stop_epoch - time.time() - 15)
        if rem < 20:
            return 0
        return min(planned, rem)

    # Engine selection for Wave 3+ picks last best SLS engine if available
    plan_runs: list[tuple[str, str, int, int]] = []
    if wave_level <= 2:
        seed_base = 50000 + wave_level * 10000 + abs(hash(h10)) % 5000
        if nu_s > 0:
            plan_runs.append(("nuwls", NUWLS_BIN, nu_s, seed_base + 1))
        if bm_s > 0:
            plan_runs.append(("bandmaxsat", BAND_BIN, bm_s, seed_base + 2))
    else:
        eng = rec.get("last_best_sls") or "nuwls"
        bp = BAND_BIN if eng == "bandmaxsat" else NUWLS_BIN
        seed_base = 50000 + wave_level * 10000 + abs(hash(h10)) % 5000
        plan_runs.append((eng, bp, nu_s, seed_base + 3))

    for eng, bp, p_secs, seed in plan_runs:
        if won or tie:
            break
        use_secs = clamp_secs(p_secs)
        if use_secs <= 0:
            unfinished = True
            break
        tmp_keep = os.path.join(WORK_DIR, f"{h10}_keep_{uuid.uuid4().hex[:6]}.sol")
        r = run_sls_solver(
            eng, bp, rec, secs=use_secs, seed=seed, mem_mb=mem_mb,
            keep_sol_path=tmp_keep, solver_label=f"{eng}_{branch_tag}_{use_secs}s_s{seed}",
        )
        attempts.append(r)
        append_jsonl({"event": "solver_attempt", "branch": branch_tag, "h10": h10, "res": r})

        if r.get("crash"):
            crashed = True

        rcost = r.get("cost")
        if rcost is not None:
            if best_cost is None or rcost < best_cost:
                best_cost = rcost
                best_solver = r["solver"]
                if rcost < bkc:
                    won = True
                elif rcost == bkc:
                    tie = True
                elif os.path.exists(tmp_keep):
                    os.makedirs(INCUMBENTS_DIR, exist_ok=True)
                    dest = os.path.join(INCUMBENTS_DIR, f"j12_b{branch_tag.replace('.', '_')}_{h10}_{rcost}.sol")
                    shutil.copyfile(tmp_keep, dest)
                    inc_sol = dest
        if os.path.exists(tmp_keep):
            try:
                os.remove(tmp_keep)
            except OSError:
                pass

    if (prior is None and best_cost is not None) or (prior is not None and best_cost is not None and best_cost < prior):
        strict_impr = (not won) and (not tie)
    else:
        strict_impr = False

    # Update best SLS engine preference
    sls_ok = [a for a in attempts if a.get("cost") is not None and a.get("engine") in ("nuwls", "bandmaxsat")]
    last_best_sls = min(sls_ok, key=lambda a: a["cost"])["engine"] if sls_ok else rec.get("last_best_sls")

    crash_retry_needed = crashed and (not won) and (not tie) and (mem_mb < 12000) and (best_cost is None or (prior is not None and best_cost >= prior))
    if unfinished and not won and not tie:
        pass

    return {
        "branch": branch_tag,
        "h10": h10,
        "hash": rec["hash"],
        "family": rec["family"],
        "tier": rec["tier"],
        "nc": rec["nc"],
        "bkc": bkc,
        "prior_best": prior,
        "best_cost": best_cost,
        "margin": (best_cost - bkc) if best_cost is not None else None,
        "won": won,
        "tie": tie,
        "strict_impr": strict_impr,
        "unfinished": unfinished,
        "crashed": crashed,
        "crash_retry_needed": crash_retry_needed,
        "fair_run": not crash_retry_needed,
        "best_solver": best_solver,
        "last_best_sls": last_best_sls,
        "incumbent_sol": inc_sol,
        "secs": round(time.time() - t0, 2),
        "attempts": attempts,
    }


def run_branch_wave(
    branch_tag: str,
    branch_root: str,
    wave_level: int,
    targets: list[dict],
    stop_epoch: float,
) -> tuple[dict, list[dict]]:
    """Run one sub-branch (e.g. 5.2 or 5.2a) across S@3x, M@2x, L@1x + crash retries + wave CP-SAT."""
    t0 = time.time()
    print(f"\n[{ac.now_s()}] === START BRANCH {branch_tag} ({len(targets)} targets, wave={wave_level}) ===", flush=True)
    append_jsonl({"event": "branch_start", "branch": branch_tag, "wave": wave_level, "count": len(targets)})

    results_by_h10: dict[str, dict] = {}
    crash_queue: list[dict] = []

    tier_cfg = [("S", 3, 4200), ("M", 2, 6200), ("L", 1, 12200)]
    for tier, workers, mem_mb in tier_cfg:
        sub = [t for t in targets if t["tier"] == tier]
        if not sub:
            continue
        if time.time() >= stop_epoch - 35:
            for t in sub:
                results_by_h10[t["h10"]] = {
                    "branch": branch_tag, "h10": t["h10"], "hash": t["hash"], "family": t["family"],
                    "tier": tier, "nc": t["nc"], "bkc": t["best_known_cost"], "prior_best": t["prior_best"],
                    "best_cost": t["prior_best"], "won": False, "tie": False, "strict_impr": False,
                    "unfinished": True, "crash_retry_needed": False, "fair_run": False,
                    "incumbent_sol": t.get("incumbent_sol"), "last_best_sls": t.get("last_best_sls"),
                    "attempts": [],
                }
            continue

        print(f"[{ac.now_s()}] [{branch_tag}] Running tier {tier}: {len(sub)} targets @ {workers}x ({mem_mb} MB)", flush=True)
        with ThreadPoolExecutor(max_workers=workers) as ex:
            futs = {
                ex.submit(attack_sls_target, t, branch_tag, branch_root, wave_level, mem_mb, stop_epoch): t
                for t in sub
            }
            for fut in as_completed(futs):
                t = futs[fut]
                r = fut.result()
                results_by_h10[t["h10"]] = r
                if r.get("crash_retry_needed"):
                    crash_queue.append(t)
                if r["won"] or r["tie"] or r["strict_impr"]:
                    tag_st = "WIN" if r["won"] else ("TIE" if r["tie"] else "IMPR")
                    print(
                        f"[{ac.now_s()}] [{branch_tag}] {r['h10']} ({r['family']} {tier}) -> "
                        f"{tag_st} {r['best_cost']} (bkc={r['bkc']}, prior={r['prior_best']}) [{r['best_solver']}]",
                        flush=True,
                    )

    # Zero unfair crashes: solo 12.2 GB retry for any S/M crash
    for t in crash_queue:
        if time.time() >= stop_epoch - 35:
            break
        print(f"[{ac.now_s()}] [{branch_tag}] Solo 12.2 GB crash retry for {t['h10']} ({t['family']})", flush=True)
        r_retry = attack_sls_target(t, branch_tag, branch_root, wave_level, 12200, stop_epoch)
        prev = results_by_h10[t["h10"]]
        prev["attempts"].extend(r_retry["attempts"])
        prev["fair_run"] = True
        prev["crash_retry_needed"] = False
        if r_retry["best_cost"] is not None and (prev["best_cost"] is None or r_retry["best_cost"] < prev["best_cost"]):
            prev.update({k: r_retry[k] for k in ("best_cost", "margin", "won", "tie", "strict_impr", "best_solver", "incumbent_sol", "last_best_sls")})

    # Conditional serial 6w CP-SAT polish in stem waves (wave >= 1) for tight S/M targets
    if wave_level >= 1:
        for t in targets:
            r = results_by_h10[t["h10"]]
            if r["won"] or r["tie"] or r["unfinished"] or t["tier"] not in ("S", "M"):
                continue
            bc = r["best_cost"]
            bkc = t["best_known_cost"]
            if bc is None:
                continue
            margin = bc - bkc
            gap_pct = (margin / max(1, bkc)) * 100.0
            if margin <= 5 or gap_pct <= 1.0:
                _, _, cp_planned = wave_timeouts(branch_root, wave_level, t["tier"])
                rem = int(stop_epoch - time.time() - 15)
                cp_secs = min(cp_planned, rem)
                if cp_secs < 30:
                    continue
                print(
                    f"[{ac.now_s()}] [{branch_tag}] Tight S/M {t['h10']} (best={bc}, bkc={bkc}, +{margin}) -> 6w CP-SAT {cp_secs}s",
                    flush=True,
                )
                rcp = run_hinted_cpsat_serial(t, secs=cp_secs, hint_sol=r.get("incumbent_sol"), branch_tag=branch_tag)
                r["attempts"].append(rcp)
                append_jsonl({"event": "solver_attempt", "branch": branch_tag, "h10": t["h10"], "res": rcp})
                cc = rcp.get("cost")
                if cc is not None and cc < bc:
                    r["best_cost"] = cc
                    r["margin"] = cc - bkc
                    r["best_solver"] = rcp["solver"]
                    if cc < bkc:
                        r["won"] = True
                    elif cc == bkc:
                        r["tie"] = True
                    elif t["prior_best"] is None or cc < t["prior_best"]:
                        r["strict_impr"] = True

    results = [results_by_h10[t["h10"]] for t in targets]
    # Build stem list for next letter (strict improvers or unfinished, excluding wins/ties)
    next_targets: list[dict] = []
    by_h10_orig = {t["h10"]: t for t in targets}
    for r in results:
        if r["won"] or r["tie"]:
            continue
        if r["strict_impr"] or r["unfinished"]:
            nxt = dict(by_h10_orig[r["h10"]])
            if r["best_cost"] is not None:
                nxt["prior_best"] = r["best_cost"]
                nxt["gap_pct"] = ((r["best_cost"] - nxt["best_known_cost"]) / max(1, nxt["best_known_cost"])) * 100.0
            if r.get("incumbent_sol"):
                nxt["incumbent_sol"] = r["incumbent_sol"]
            if r.get("last_best_sls"):
                nxt["last_best_sls"] = r["last_best_sls"]
            next_targets.append(nxt)

    summary = {
        "branch": branch_tag,
        "wave_level": wave_level,
        "elapsed_secs": round(time.time() - t0, 2),
        "targets_total": len(results),
        "wins_count": sum(1 for r in results if r["won"]),
        "ties_count": sum(1 for r in results if r["tie"]),
        "strict_imprs_count": sum(1 for r in results if r["strict_impr"]),
        "unfinished_count": sum(1 for r in results if r["unfinished"]),
        "next_stem_count": len(next_targets),
        "next_stem_h10": [x["h10"] for x in next_targets],
        "results": results,
    }
    sum_path = os.path.join(ac.LOGS_DIR, f"j12_branch{branch_tag.replace('.', '_')}_summary.json")
    with open(sum_path, "w") as fo:
        json.dump(summary, fo, indent=2)
    append_jsonl({"event": "branch_done", "branch": branch_tag, "summary_meta": {k: v for k, v in summary.items() if k != "results"}})

    print(
        f"[{ac.now_s()}] === BRANCH {branch_tag} DONE ({summary['elapsed_secs']:.1f}s) | "
        f"wins={summary['wins_count']} ties={summary['ties_count']} imprs={summary['strict_imprs_count']} "
        f"unfin={summary['unfinished_count']} -> next_stem={summary['next_stem_count']} ===",
        flush=True,
    )
    return summary, next_targets


def branch_tag_for(root: str, wave_level: int) -> str:
    if wave_level == 0:
        return root
    return root + chr(ord("a") + wave_level - 1)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Preflight check pools, binaries, and hashes")
    parser.add_argument("--stop-iso", default=DEFAULT_STOP_ISO, help="Solver cutoff ISO timestamp")
    args = parser.parse_args()

    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    os.makedirs(WORK_DIR, exist_ok=True)
    os.makedirs(ac.LOGS_DIR, exist_ok=True)
    os.makedirs(INCUMBENTS_DIR, exist_ok=True)

    stop_epoch = datetime.fromisoformat(args.stop_iso).timestamp()
    assert os.path.exists(NUWLS_BIN) and os.access(NUWLS_BIN, os.X_OK), f"Missing nuwls binary: {NUWLS_BIN}"
    assert os.path.exists(BAND_BIN) and os.access(BAND_BIN, os.X_OK), f"Missing BandMaxSAT binary: {BAND_BIN}"

    pools = load_pools()
    total = sum(len(v) for v in pools.values())
    print(
        f"[{ac.now_s()}] Branch 5 Overnight Preflight OK | stop_iso={args.stop_iso} "
        f"(rem={(stop_epoch - time.time())/3600:.2f}h) | total={total} cached targets:",
        flush=True,
    )
    for k in ("5.1", "5.2", "5.3"):
        t_counts = {tr: sum(1 for x in pools[k] if x["tier"] == tr) for tr in ("S", "M", "L")}
        print(f"  {k}: {len(pools[k])} targets ({t_counts['S']}S / {t_counts['M']}M / {t_counts['L']}L)", flush=True)

    if args.check:
        # Hash-verify first 2 targets per non-empty pool as quick sanity check
        for k in ("5.1", "5.2", "5.3"):
            for item in pools[k][:2]:
                assert gbdc.wcnfhash(item["path"]) == item["hash"], f"Hash mismatch {item['h10']}"
        print(f"[{ac.now_s()}] Sample wcnfhash verification OK.", flush=True)
        return 0

    if os.path.exists(JSONL_PATH):
        os.remove(JSONL_PATH)

    t_start = time.time()
    all_summaries: list[dict] = []
    # Breadth-first queue keyed by wave_level -> {root: targets}
    wave_queues: dict[int, dict[str, list[dict]]] = {
        0: {"5.1": pools["5.1"], "5.2": pools["5.2"], "5.3": pools["5.3"]}
    }

    wave_level = 0
    while wave_level in wave_queues and time.time() < stop_epoch - 35:
        level_map = wave_queues[wave_level]
        has_any = False
        for root in ("5.1", "5.2", "5.3"):
            tlist = level_map.get(root, [])
            if not tlist:
                continue
            has_any = True
            if time.time() >= stop_epoch - 35:
                break
            btag = branch_tag_for(root, wave_level)
            summ, next_t = run_branch_wave(btag, root, wave_level, tlist, stop_epoch)
            all_summaries.append({k: v for k, v in summ.items() if k != "results"})
            if next_t:
                wave_queues.setdefault(wave_level + 1, {})[root] = next_t
        if not has_any:
            break
        wave_level += 1

    master = {
        "elapsed_secs": round(time.time() - t_start, 2),
        "stop_iso": args.stop_iso,
        "total_wins": sum(s["wins_count"] for s in all_summaries),
        "total_ties": sum(s["ties_count"] for s in all_summaries),
        "branches_executed": all_summaries,
        "unstarted_waves": {
            wl: {r: len(lst) for r, lst in m.items()}
            for wl, m in wave_queues.items()
            if wl >= wave_level and any(m.values())
        },
    }
    with open(MASTER_SUMMARY_PATH, "w") as fo:
        json.dump(master, fo, indent=2)

    print(
        f"\n[{ac.now_s()}] === BRANCH 5 OVERNIGHT CASCADE COMPLETE ({master['elapsed_secs']/60:.1f}m) ===\n"
        f"  Total new wins={master['total_wins']} | ties={master['total_ties']} | unstarted={master['unstarted_waves']}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
