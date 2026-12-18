#!/usr/bin/env python3
"""Two-stage portfolio runner for the two older DNA wins (52abf84a0c first, then 259e7a54b9)."""
import os
import resource
import shutil
import signal
import subprocess
import sys
import time

BASE = "WORKSPACE/scans/2026-12-14-charlie-dna-older"
SOLVER = f"{BASE}/tools/dna_phylo_v4"
LOG_PATH = f"{BASE}/logs/run_older_dna.log"

sys.path.insert(0, f"{BASE}/tools")
import dna_bank_older


def log(msg):
    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG_PATH, "a") as lf:
        lf.write(line + "\n")


def set_limits():
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def read_cost(tree_path):
    if not os.path.exists(tree_path):
        return None
    try:
        with open(tree_path) as f:
            first = f.readline().strip()
        return int(first) if first else None
    except Exception:
        return None


def read_parent_sig(tree_path):
    with open(tree_path) as f:
        lines = f.read().splitlines()
    return (int(lines[0].strip()), lines[1].strip())


def run_stage(h10, stage_name, dur_secs, configs, deadline):
    rem = deadline - time.time()
    eff_secs = min(dur_secs, int(rem) - 90)
    if eff_secs < 15:
        log(f"[{h10}] {stage_name}: skipped (only {rem:.1f}s remaining before deadline)")
        return []

    prob = f"{BASE}/tools/dna_{h10}.txt"
    procs = []
    log(f"[{h10}] {stage_name}: launching {len(configs)} workers for {eff_secs}s")
    for idx, (mode, seed, init_tree) in enumerate(configs):
        out_txt = f"{BASE}/work/{h10}_{stage_name}_w{idx}.txt"
        err_log = f"{BASE}/logs/{h10}_{stage_name}_w{idx}.err"
        cmd = [SOLVER, prob, out_txt, str(eff_secs), str(seed), str(mode)]
        if init_tree:
            cmd.append(init_tree)
        ef = open(err_log, "w")
        p = subprocess.Popen(
            cmd,
            stdout=ef,
            stderr=subprocess.STDOUT,
            preexec_fn=set_limits,
        )
        procs.append((idx, mode, seed, out_txt, p, ef))
        log(f"  worker w{idx} pid={p.pid} mode={mode} seed={seed} init={os.path.basename(init_tree) if init_tree else 'default'}")

    hard_wait_until = time.time() + eff_secs + 45
    results = []
    for idx, mode, seed, out_txt, p, ef in procs:
        left = max(1.0, hard_wait_until - time.time())
        try:
            rc = p.wait(timeout=left)
        except subprocess.TimeoutExpired:
            log(f"  [WARN] worker w{idx} pid={p.pid} exceeded timeout, terminating by exact PID")
            try:
                os.kill(p.pid, signal.SIGTERM)
                p.wait(timeout=10)
            except Exception:
                try:
                    os.kill(p.pid, signal.SIGKILL)
                    p.wait(timeout=5)
                except Exception:
                    pass
            rc = p.returncode
        ef.close()
        cost = read_cost(out_txt)
        log(f"  done w{idx} pid={p.pid} rc={rc} mode={mode} cost={cost}")
        if cost is not None:
            results.append((cost, out_txt, idx, mode))

    results.sort(key=lambda x: x[0])
    return results


def top_distinct_trees(results, prefix, max_k=3):
    picked = []
    seen = set()
    for cost, path, idx, mode in results:
        sig = read_parent_sig(path)
        if sig in seen:
            continue
        seen.add(sig)
        dst = f"{BASE}/work/{prefix}_seed{len(picked)}.txt"
        shutil.copy(path, dst)
        picked.append((cost, dst))
        if len(picked) >= max_k:
            break
    if not picked and results:
        dst = f"{BASE}/work/{prefix}_seed0.txt"
        shutil.copy(results[0][1], dst)
        picked.append((results[0][0], dst))
    return picked


def run_row(h10, s1_secs, s2_secs, deadline):
    row_t0 = time.time()
    best_banked = None

    # Stage 1: 3 warm-start (modes 0, 2, 3) + 3 cold-start (mode 1)
    s1_configs = [
        (0, 1001 if h10 == "52abf84a0c" else 3001, None),
        (2, 1002 if h10 == "52abf84a0c" else 3002, None),
        (3, 1003 if h10 == "52abf84a0c" else 3003, None),
        (1, 1004 if h10 == "52abf84a0c" else 3004, None),
        (1, 1005 if h10 == "52abf84a0c" else 3005, None),
        (1, 1006 if h10 == "52abf84a0c" else 3006, None),
    ]
    s1_res = run_stage(h10, "s1", s1_secs, s1_configs, deadline)
    if s1_res:
        best_c, best_path, widx, wmode = s1_res[0]
        log(f"[{h10}] Stage 1 best: w{widx} mode={wmode} cost={best_c} -> banking...")
        best_banked = dna_bank_older.bank_one(h10, best_path)

    # Stage 2: seed all 6 workers from top 1..3 distinct Stage 1 trees
    if s1_res and (deadline - time.time()) > 120:
        seeds_s1 = top_distinct_trees(s1_res, f"{h10}_s1", max_k=3)
        log(f"[{h10}] Stage 2 seeding from {len(seeds_s1)} distinct Stage 1 tree(s): {[c for c, _ in seeds_s1]}")
        s2_modes = [0, 2, 2, 3, 0, 3]
        base_seed = 2001 if h10 == "52abf84a0c" else 4001
        s2_configs = [
            (s2_modes[i], base_seed + i, seeds_s1[i % len(seeds_s1)][1])
            for i in range(6)
        ]
        s2_res = run_stage(h10, "s2", s2_secs, s2_configs, deadline)
        if s2_res:
            best2_c, best2_path, widx2, wmode2 = s2_res[0]
            log(f"[{h10}] Stage 2 best: w{widx2} mode={wmode2} cost={best2_c} (prev_banked={best_banked})")
            if best_banked is None or best2_c < best_banked:
                best_banked = dna_bank_older.bank_one(h10, best2_path)
            else:
                log(f"[{h10}] Stage 2 did not beat Stage 1 best {best_banked}; keeping Stage 1 bank.")

    elapsed = time.time() - row_t0
    log(f"[{h10}] ROW COMPLETE elapsed={elapsed:.1f}s final_best={best_banked}")
    return best_banked, elapsed


def main():
    set_limits()
    t_start = time.time()
    deadline = t_start + 55 * 60
    log(f"Campaign start. Total budget cap: 55m (deadline epoch={int(deadline)})")
    b1, el1 = run_row("52abf84a0c", 900, 900, deadline)
    b2, el2 = run_row("259e7a54b9", 540, 540, deadline)
    tot = time.time() - t_start
    log(f"ALL DONE total_elapsed={tot:.1f}s | 52abf84a0c={b1} ({el1:.1f}s) | 259e7a54b9={b2} ({el2:.1f}s)")


if __name__ == "__main__":
    main()
