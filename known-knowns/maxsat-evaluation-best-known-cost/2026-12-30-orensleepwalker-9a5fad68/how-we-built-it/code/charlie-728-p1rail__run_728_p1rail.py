#!/usr/bin/env python3
"""Ordered 3-row strike: 728e104ddd (P2 ILP-MDL XL) -> 7e0aa11845 (P1 railway) -> 6ad341a037 (P1 railway).
Telegram SILENT. RLIMIT_CORE=0 everywhere.
"""
import collections
import datetime
import lzma
import os
import random
import re
import resource
import shutil
import subprocess
import sys
import threading
import time

WS = "WORKSPACE"
SCANS = f"{WS}/scans"
BASE = f"{SCANS}/2026-12-22-charlie-728-p1rail"
TOOLS = f"{BASE}/tools"
WORK = f"{BASE}/work"
PY = f"{WS}/.venv-research/bin/python"

REDUCER_BIN = f"{SCANS}/2026-12-22-charlie-ilp-xl/tools/wcnf_bcp_reduce"
CPSAT_WORKER = f"{SCANS}/2026-12-22-charlie-ilp-xl/tools/reduced_cpsat_worker.py"
MWIS_WLS_BIN = f"{TOOLS}/mwis_wls"
MWIS_BALL_PY = f"{TOOLS}/mwis_ball_lns.py"

sys.path.insert(0, TOOLS)
import bank as ob

resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def now_s():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M:%SZ")


def cleanup_files(*paths):
    for fp in paths:
        if fp and os.path.exists(fp):
            try:
                os.remove(fp)
            except OSError:
                pass


def to_plain_sol(src, dst_plain):
    if src.endswith(".xz"):
        with lzma.open(src, "rb") as f, open(dst_plain, "wb") as g:
            shutil.copyfileobj(f, g)
    else:
        shutil.copy2(src, dst_plain)


def make_preexec(mem_mb):
    def _pre():
        try:
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
            lim = int(mem_mb) * 1024 * 1024
            resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
        except Exception:
            pass
    return _pre


def is_resolved(h10):
    return ob.load_summary()[h10]["verdict"] == "WON"


def run_streaming_subproc(cmd, hard_kill_secs, mem_mb, prefix):
    proc = subprocess.Popen(
        cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
        preexec_fn=make_preexec(mem_mb),
    )

    def _pump(stream, suf):
        for ln in stream:
            print(f"[{now_s()}] [{prefix}{suf}] {ln.rstrip()}", flush=True)

    t1 = threading.Thread(target=_pump, args=(proc.stdout, ""), daemon=True)
    t2 = threading.Thread(target=_pump, args=(proc.stderr, " stderr"), daemon=True)
    t1.start(); t2.start()
    timed_out = False
    try:
        rc = proc.wait(timeout=hard_kill_secs)
    except subprocess.TimeoutExpired:
        timed_out = True
        print(f"[{now_s()}] [{prefix}] HARD TIMEOUT at {hard_kill_secs}s; terminating...", flush=True)
        proc.terminate()
        try:
            rc = proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
            rc = proc.wait(timeout=10)
    t1.join(timeout=5); t2.join(timeout=5)
    return rc, timed_out


# ==============================================================================
# ROW 1: 728e104ddd (100% Mode-0 Biased Rule-Pool BCP-LNS)
# ==============================================================================
def run_728():
    h10 = "728e104ddd"
    ob.mark_started(h10)
    m = ob.ROW_META[h10]
    inst, bar = m["inst"], m["bar"]
    start_xz = ob.best_saved_path(h10)
    cur_best = ob.load_summary()[h10]["best"]
    print(f"[{now_s()}] ====== [1/3] P2/ILP {h10} (XL, nc={m['nc']:,}, bar={bar}, old={cur_best}, delta=+{cur_best - bar}) ======", flush=True)

    tag = f"{h10}_bcp"
    inc_sol = f"{WORK}/{tag}_inc.sol"
    free_file = f"{WORK}/{tag}_free.txt"
    red_wcnf = f"{WORK}/{tag}_red.wcnf"
    red_meta = f"{WORK}/{tag}_red.meta"
    out_sol = f"{WORK}/{tag}_out.sol"
    tmp_files = [inc_sol, free_file, red_wcnf, red_meta, out_sol, f"{out_sol}.tmp"]

    to_plain_sol(start_xz, inc_sol)

    # Index unit softs + long clauses (ex_to_rules)
    soft_info = []
    ex_vars = []
    ex_set = set()
    rule_set = set()
    long_clauses = []
    nv = 0
    px = subprocess.Popen(["xzcat", inst], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    try:
        for ln in px.stdout:
            if not ln or ln[:1] in (b"c", b"\n", b"\r"):
                continue
            if ln[:1] == b"h" and ln[1:2] in (b" ", b"\t"):
                lits = [int(x) for x in ln.split()[1:-1]]
                for l in lits:
                    if abs(l) > nv:
                        nv = abs(l)
                if len(lits) >= 3:
                    long_clauses.append([abs(l) for l in lits])
            else:
                t = ln.split()
                w = int(t[0])
                l = int(t[1])
                v = abs(l)
                if v > nv:
                    nv = v
                soft_info.append((v, l, w))
                if w == 1:
                    ex_vars.append(v); ex_set.add(v)
                else:
                    rule_set.add(v)
    finally:
        if px.stdout:
            px.stdout.close()
        px.wait()

    ex_to_rules = collections.defaultdict(set)
    for cl_vs in long_clauses:
        cl_ex = [v for v in cl_vs if v in ex_set]
        cl_ru = [v for v in cl_vs if v in rule_set]
        if cl_ex and cl_ru:
            for ev in cl_ex:
                ex_to_rules[ev].update(cl_ru)
    print(f"[{now_s()}] [{h10}] indexed ex={len(ex_vars)} rules={len(rule_set)} long_cl={len(long_clauses)} ex_with_rules={len(ex_to_rules)}", flush=True)

    red_proc = subprocess.Popen(
        [REDUCER_BIN, inst],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
        preexec_fn=make_preexec(4096),
    )

    try:
        ready_line = red_proc.stdout.readline().strip()
        print(f"[{now_s()}] [{h10} reducer] {ready_line}", flush=True)
        if not ready_line.startswith("READY "):
            raise RuntimeError(f"wcnf_bcp_reduce failed: {ready_line}")

        rng = random.Random(2026122277)
        budget_secs = 1200.0
        rule_fracs = [0.06, 0.10, 0.14, 0.18]
        max_rem_hard = 1_100_000
        rf_idx = 0
        no_impr = 0
        drops = 0
        it = 0
        t0 = time.time()

        while (budget_secs - (time.time() - t0)) >= 30:
            if is_resolved(h10):
                break
            vals = bytearray(nv + 1)
            with open(inc_sol) as f:
                for tok in f.read().split():
                    lit = int(tok)
                    if 1 <= abs(lit) <= nv:
                        vals[abs(lit)] = 1 if lit > 0 else 0

            bad_ex = [v for v, l, w in soft_info if w == 1 and (vals[v] if l > 0 else 1 - vals[v]) == 0]
            act_rules = [v for v, l, w in soft_info if w > 1 and (vals[v] if l > 0 else 1 - vals[v]) == 0]
            inact_rules = [v for v, l, w in soft_info if w > 1 and (vals[v] if l > 0 else 1 - vals[v]) == 1]
            inact_set = set(inact_rules)

            biased_pool = set()
            for ev in bad_ex:
                for rv in ex_to_rules.get(ev, ()):
                    if rv in inact_set:
                        biased_pool.add(rv)
            biased_list = list(biased_pool)

            f_cur = rule_fracs[rf_idx]
            biased_mode = (it % 2 == 0 and bool(biased_list))
            rem_vars = rem_hard = rem_soft = fixed_cost = -1
            ok_red = False

            for _ in range(6):
                free = set(ex_vars) | set(act_rules)
                k_total = max(100, int(len(inact_rules) * f_cur))
                if biased_mode:
                    k_b = min(k_total // 2, len(biased_list))
                    picked_b = set(rng.sample(biased_list, k=k_b))
                    free.update(picked_b)
                    rem_pool = [rv for rv in inact_rules if rv not in picked_b]
                    k_u = min(k_total - k_b, len(rem_pool))
                    if k_u > 0:
                        free.update(rng.sample(rem_pool, k=k_u))
                else:
                    free.update(rng.sample(inact_rules, k=min(k_total, len(inact_rules))))

                with open(free_file, "w") as ff:
                    ff.write(" ".join(map(str, sorted(free))) + "\n")
                red_proc.stdin.write(f"REDUCE {inc_sol} {free_file} {red_wcnf} {red_meta}\n")
                red_proc.stdin.flush()
                rline = red_proc.stdout.readline().strip()
                if rline.startswith("REDUCED ok=1 "):
                    rem_vars = int(re.search(r"rem_vars=(\d+)", rline)[1])
                    rem_hard = int(re.search(r"rem_hard=(\d+)", rline)[1])
                    rem_soft = int(re.search(r"rem_soft=(\d+)", rline)[1])
                    fixed_cost = int(re.search(r"fixed_cost=(\d+)", rline)[1])
                    if rem_hard <= max_rem_hard:
                        ok_red = True
                        break
                    f_cur *= 0.65
                else:
                    print(f"[{now_s()}] [{h10} it={it}] reduce err: {rline}", flush=True)
                    break

            if not ok_red or rem_vars == 0 or rem_soft == 0:
                rf_idx = (rf_idx + 1) % len(rule_fracs)
                it += 1
                continue

            iter_secs = min(70.0 if rf_idx >= 2 else 45.0, max(10.0, budget_secs - (time.time() - t0) - 10.0))
            hard_kill = iter_secs + 45.0
            cleanup_files(out_sol, f"{out_sol}.tmp")
            t_it = time.time()
            cp_proc = subprocess.Popen(
                [PY, "-u", CPSAT_WORKER, red_wcnf, red_meta, inc_sol, str(bar), str(cur_best), str(iter_secs), "6", str(7700 + it), out_sol],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                preexec_fn=make_preexec(8192),
            )
            try:
                out, err = cp_proc.communicate(timeout=hard_kill)
                rc = cp_proc.returncode
            except subprocess.TimeoutExpired:
                cp_proc.terminate()
                try:
                    out, err = cp_proc.communicate(timeout=10)
                except subprocess.TimeoutExpired:
                    cp_proc.kill()
                    out, err = cp_proc.communicate(timeout=10)
                rc = -999
            dt_it = time.time() - t_it
            last_ln = (out or "").strip().splitlines()[-1] if (out or "").strip() else ""
            tag_m = "bias" if biased_mode else "unif"
            print(f"[{now_s()}] [{h10} it={it}] {tag_m} f={f_cur:.3f} rv={rem_vars} rh={rem_hard:,} fc={fixed_cost} bpool={len(biased_list)} rc={rc} dt={dt_it:.1f}s | {last_ln}", flush=True)

            if os.path.exists(out_sol):
                ncost, _ = ob.verify_and_bank(h10, out_sol, solver_label=f"bcp_{tag_m}_it{it}")
                if ncost < cur_best:
                    cur_best = ncost
                    drops += 1
                    no_impr = 0
                    shutil.copy2(out_sol, inc_sol)
                    if ncost < bar:
                        break
                else:
                    no_impr += 1
            else:
                no_impr += 1

            if no_impr > 0 and no_impr % 4 == 0:
                rf_idx = (rf_idx + 1) % len(rule_fracs)
            it += 1

        dt = time.time() - t0
        print(f"[{now_s()}] [{h10}] BCP-LNS DONE it={it} drops={drops} best={cur_best} dt={dt:.1f}s", flush=True)
        ob.append_note(h10, f"bcp_bias: it={it} drops={drops} best={cur_best} ({dt:.1f}s)")
    finally:
        try:
            if red_proc.poll() is None:
                red_proc.stdin.write("QUIT\n"); red_proc.stdin.flush(); red_proc.wait(timeout=5)
        except Exception:
            try:
                red_proc.kill()
            except Exception:
                pass
        cleanup_files(*tmp_files)

    r = ob.load_summary()[h10]
    print(f"[{now_s()}] [{h10}] ROW_END verdict={r['verdict']} best={r['best']} (bar={bar}, delta={r['best'] - bar:+d})", flush=True)


# ==============================================================================
# ROWS 2 & 3: RAILWAY P1 (MWIS C++ ILS 5m + Weighted Ball-LNS 5m, NO early stop)
# ==============================================================================
def run_railway(idx, h10):
    ob.mark_started(h10)
    m = ob.ROW_META[h10]
    inst, bar = m["inst"], m["bar"]
    cur_best = ob.load_summary()[h10]["best"]
    print(f"\n[{now_s()}] ====== [{idx}/3] P1/RAIL {h10} ({m['size']}, nc={m['nc']:,}, bar={bar}, old={cur_best}, delta=+{cur_best - bar}) ======", flush=True)

    seed_plain = f"{WORK}/{h10}_seed.sol"
    wls_out = f"{WORK}/{h10}_wls.sol"
    ball_out = f"{WORK}/{h10}_ball.sol"
    tmp_files = [seed_plain, wls_out, f"{wls_out}.tmp", ball_out, f"{ball_out}.tmp"]

    try:
        to_plain_sol(ob.best_saved_path(h10), seed_plain)

        # Stage 1: 6-thread C++ weighted MWIS ILS (300s, hard kill 360s)
        print(f"[{now_s()}] --- {h10} Stage 1: mwis_wls (300s, 6t, seed={os.path.basename(ob.best_saved_path(h10))}) ---", flush=True)
        t1 = time.time()
        rc1, to1 = run_streaming_subproc(
            [MWIS_WLS_BIN, inst, seed_plain, "300", "6", wls_out],
            hard_kill_secs=360, mem_mb=4096, prefix=f"{h10} wls",
        )
        print(f"[{now_s()}] [{h10} wls] EXIT rc={rc1} timed_out={to1} dt={time.time() - t1:.1f}s", flush=True)
        if os.path.exists(wls_out):
            c1, _ = ob.verify_and_bank(h10, wls_out, solver_label="mwis_wls_6t")
            ob.append_note(h10, f"mwis_wls: cost={c1} ({time.time() - t1:.1f}s)")
            print(f"[{now_s()}] [{h10} wls] VERIFIED cost={c1} (bar={bar}, delta={c1 - bar:+d})", flush=True)

        # Stage 2: 6-worker CP-SAT Weighted Ball-LNS (300s, hard kill 390s)
        to_plain_sol(ob.best_saved_path(h10), seed_plain)
        print(f"[{now_s()}] --- {h10} Stage 2: mwis_ball_lns (300s, 6w, seed={os.path.basename(ob.best_saved_path(h10))}) ---", flush=True)
        t2 = time.time()
        rc2, to2 = run_streaming_subproc(
            [PY, "-u", MWIS_BALL_PY, inst, seed_plain, "300", ball_out],
            hard_kill_secs=390, mem_mb=8192, prefix=f"{h10} ball",
        )
        print(f"[{now_s()}] [{h10} ball] EXIT rc={rc2} timed_out={to2} dt={time.time() - t2:.1f}s", flush=True)
        if os.path.exists(ball_out):
            c2, _ = ob.verify_and_bank(h10, ball_out, solver_label="mwis_ball_lns_6w")
            ob.append_note(h10, f"mwis_ball_lns: cost={c2} ({time.time() - t2:.1f}s)")
            print(f"[{now_s()}] [{h10} ball] VERIFIED cost={c2} (bar={bar}, delta={c2 - bar:+d})", flush=True)
    finally:
        cleanup_files(*tmp_files)

    r = ob.load_summary()[h10]
    print(f"[{now_s()}] [{h10}] ROW_END verdict={r['verdict']} best={r['best']} (old={m['old_ours']}, bar={bar}, delta={r['best'] - bar:+d})", flush=True)


def main():
    t_start = time.time()
    ob.ensure_summary()
    print(f"[{now_s()}] === START 728e104ddd (P2 ILP) + P1 RAILWAY (7e0aa11845 -> 6ad341a037) STRIKE ===", flush=True)

    run_728()
    run_railway(2, "7e0aa11845")
    run_railway(3, "6ad341a037")

    data = ob.load_summary()
    dt = time.time() - t_start
    print(f"\n[{now_s()}] === ALL DONE in {dt:.1f}s ({dt/60:.1f}m) ===", flush=True)
    for h10 in ob.ROW_ORDER:
        r = data[h10]
        print(f"  {r['bin']:2s} {h10} {r['verdict']:10s} old={r['old_ours']} best={r['best']} bar={r['bar']} delta={r['best'] - r['bar']:+d} solver={r['best_solver']}", flush=True)


if __name__ == "__main__":
    main()
