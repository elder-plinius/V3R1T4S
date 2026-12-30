#!/usr/bin/env python3
"""5-core reclaim runner for 3 railway-timetabling rows from HANDOFF_CHARLIE_reclaim5b_2026-12-29.md:
  1. f980ce9d08 (bar=116340, old=116343)
  2. 8e1a344085 (bar=73898,  old=73901)
  3. f6b1ac2b4f (bar=185411, old=185422)

Strictly 5 cores (WORKERS=5), Telegram SILENT, RLIMIT_CORE=0.
"""
import concurrent.futures
import datetime
import glob
import json
import lzma
import os
import random
import re
import resource
import shutil
import struct
import subprocess
import time
from collections import deque
from pathlib import Path

import numpy as np
from ortools.sat.python import cp_model

WS = Path("WORKSPACE")
BASE = WS / "scans/2026-12-29-charlie-reclaim5b"
WORK = BASE / "work"
LOGS = BASE / "logs"
SOLS = BASE / "sols"
WINS = BASE / "wins"
LOG_PATH = LOGS / "rail3.log"
STATE_PATH = LOGS / "rail3_state.json"

EXPAND_PC = WS / "scans/2026-12-27-andy-joey/clip4/rail/expand_pc"
REV_ILS = WS / "scans/2026-12-23-charlie-p1-panelback/tools/rail_rev_ils"
CHK = WS / "scans/2026-12-22-andy-check-ilp-rail/code/chk.sh"

IN_RAIL = WS / "scans/2026-12-29-andy-reclaims/b/rail"
GP_DIR = WS / "scans/2026-12-27-andy-joey/clip4/rail"
OLD_DIR = WS / "runs/2026-12-28-2340-maxsat-railway8/claim/object"

ROWS = [
    {
        "h10": "f980ce9d08", "bar": 116340, "old": 116343,
        "inst": IN_RAIL / "f980ce9d0885185589a767b556970122.wcnf.xz",
        "gp": GP_DIR / "f980ce9d0885185589a767b556970122.g",
        "seed_a": IN_RAIL / "f980ce9d08_final_116340.sol",
        "seed_b": OLD_DIR / "f980ce9d0885185589a767b556970122.sol.xz",
    },
    {
        "h10": "8e1a344085", "bar": 73898, "old": 73901,
        "inst": IN_RAIL / "8e1a34408598a551034c64197df6cbba.wcnf.xz",
        "gp": GP_DIR / "8e1a34408598a551034c64197df6cbba.g",
        "seed_a": IN_RAIL / "8e1a344085_final_73898.sol",
        "seed_b": OLD_DIR / "8e1a34408598a551034c64197df6cbba.sol.xz",
    },
    {
        "h10": "f6b1ac2b4f", "bar": 185411, "old": 185422,
        "inst": IN_RAIL / "f6b1ac2b4f9e49f03a20f056eb5929fc.wcnf.xz",
        "gp": GP_DIR / "f6b1ac2b4f9e49f03a20f056eb5929fc.g",
        "seed_a": IN_RAIL / "f6b1ac2b4f_final_185411.sol",
        "seed_b": OLD_DIR / "f6b1ac2b4f9e49f03a20f056eb5929fc.sol.xz",
    },
]

WORKERS = 5
PHASE2_BUDGET_S = 720.0
EARLY_EXIT_MARGIN = 15
EARLY_EXIT_STALL_S = 240.0

os.environ["OMP_NUM_THREADS"] = str(WORKERS)
os.environ["OPENBLAS_NUM_THREADS"] = "1"
STATE = {}


def now_s():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log(msg):
    line = f"[{now_s()}] {msg}"
    print(line, flush=True)
    with open(LOG_PATH, "a") as f:
        f.write(line + "\n")


def save_state():
    tmp = Path(str(STATE_PATH) + ".tmp")
    tmp.write_text(json.dumps(STATE, indent=2))
    os.replace(tmp, STATE_PATH)


def cleanup(*paths):
    for p in paths:
        try:
            if p and Path(p).exists():
                Path(p).unlink()
        except OSError:
            pass


def make_preexec(mem_mb=4096):
    def _pre():
        try:
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
            lim = int(mem_mb) * 1024 * 1024
            resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
        except Exception:
            pass
    return _pre


def load_graph(gp):
    b = open(gp, "rb").read()
    n = struct.unpack("<i", b[:4])[0]
    m = struct.unpack("<q", b[4:12])[0]
    o = 12
    w = np.frombuffer(b, dtype=np.int64, count=n + 1, offset=o).copy()
    o += 8 * (n + 1)
    fl = np.frombuffer(b, dtype=np.uint8, count=n + 1, offset=o).copy()
    o += n + 1
    st = np.frombuffer(b, dtype=np.int64, count=n + 2, offset=o).copy()
    o += 8 * (n + 2)
    adj = np.frombuffer(b, dtype=np.int32, count=m, offset=o).copy()
    soft = (fl & 1) == 1
    bad = (fl & 2) == 2
    ok = soft & ~bad
    total_w = int(w[soft].sum())
    return n, m, w, soft, ok, st, adj, total_w


def load_sol(path, n, ok):
    op = (lambda p: lzma.open(p, "rt", errors="ignore")) if str(path).endswith(".xz") else (lambda p: open(p, "r", errors="ignore"))
    A = np.zeros(n + 1, dtype=bool)
    with op(path) as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            if s.startswith("v "):
                toks = s[2:].split()
            elif s.startswith("v"):
                toks = s[1:].split()
            else:
                toks = s.split()
            if not toks:
                continue
            for tok in toks:
                try:
                    x = int(tok)
                except ValueError:
                    continue
                if 0 < x <= n:
                    A[x] = True
    A &= ok
    return A


def check_viol(A, st, adj):
    sel = np.nonzero(A)[0]
    viol = 0
    for v in sel:
        if A[adj[st[v]:st[v + 1]]].any():
            viol += 1
    return viol


def build_tight_cnt(A, n, st, adj):
    tc = np.zeros(n + 1, dtype=np.int32)
    for v in np.nonzero(A)[0]:
        tc[adj[st[v]:st[v + 1]]] += 1
    return tc


def save_pos_atomic(path, A):
    tmp = str(path) + ".tmp"
    with open(tmp, "w") as f:
        f.write("v " + " ".join(str(int(v)) for v in np.nonzero(A)[0]) + "\n")
    os.replace(tmp, path)


def solve_mwis_clique_cpsat(free_list, A_ref, w, st, adj, time_lim, seed, tie_break=True):
    if not free_list:
        return [], 0, 0, "EMPTY"
    k = len(free_list)
    idx_of = {v: i for i, v in enumerate(free_list)}
    loc_adj = [set() for _ in range(k)]
    edge_cnt = 0
    for i, u in enumerate(free_list):
        s = loc_adj[i]
        for nb in adj[st[u]:st[u + 1]]:
            j = idx_of.get(int(nb))
            if j is not None and j != i:
                s.add(j)
                if j > i:
                    edge_cnt += 1

    old_w = sum(int(w[u]) for u in free_list if A_ref[u])
    if edge_cnt == 0:
        return list(free_list), old_w, sum(int(w[u]) for u in free_list), "TRIVIAL"

    uncovered = [set(s) for s in loc_adj]
    cliques = []
    pair_edges = []
    order = sorted(range(k), key=lambda i: len(loc_adj[i]), reverse=True)
    for u in order:
        while uncovered[u]:
            v = next(iter(uncovered[u]))
            common = loc_adj[u] & loc_adj[v]
            if not common:
                pair_edges.append((u, v))
                uncovered[u].discard(v)
                uncovered[v].discard(u)
                continue
            clq = [u, v]
            cand = list(common)
            cand.sort(key=lambda x: len(uncovered[x] & common), reverse=True)
            for c in cand:
                ok_c = True
                sc = loc_adj[c]
                for x in clq:
                    if x not in sc:
                        ok_c = False
                        break
                if ok_c:
                    clq.append(c)
            if len(clq) >= 3:
                cliques.append(clq)
                for a_i in range(len(clq)):
                    a = clq[a_i]
                    ua = uncovered[a]
                    for b_i in range(a_i + 1, len(clq)):
                        b = clq[b_i]
                        ua.discard(b)
                        uncovered[b].discard(a)
            else:
                pair_edges.append((u, v))
                uncovered[u].discard(v)
                uncovered[v].discard(u)

    mdl = cp_model.CpModel()
    X = [mdl.NewBoolVar("") for _ in range(k)]
    for clq in cliques:
        mdl.AddAtMostOne(X[i] for i in clq)
    for u, v in pair_edges:
        mdl.AddBoolOr([X[u].Not(), X[v].Not()])

    rng = random.Random(seed)
    if tie_break:
        mdl.Maximize(sum((int(w[free_list[i]]) * 1024 + rng.randint(0, 3)) * X[i] for i in range(k)))
    else:
        mdl.Maximize(sum(int(w[free_list[i]]) * X[i] for i in range(k)))

    for i, u in enumerate(free_list):
        mdl.AddHint(X[i], 1 if A_ref[u] else 0)

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(time_lim)
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = rng.randint(1, 10**6)
    status = solver.Solve(mdl)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None, old_w, old_w, solver.StatusName(status)

    sel_nodes = [free_list[i] for i in range(k) if solver.Value(X[i])]
    new_w = sum(int(w[u]) for u in sel_nodes)
    return sel_nodes, old_w, new_w, solver.StatusName(status)


def phase0_small_components(h10, A, n, w, ok, st, adj, total_w):
    t0 = time.monotonic()
    visited = np.zeros(n + 1, dtype=bool)
    ok_idx = np.nonzero(ok)[0]
    n_comp = 0
    n_opt = 0
    gain = 0
    for v in ok_idx:
        if visited[v]:
            continue
        stack = [int(v)]
        visited[v] = True
        comp = []
        while stack:
            u = stack.pop()
            comp.append(u)
            for nb in adj[st[u]:st[u + 1]]:
                inb = int(nb)
                if ok[inb] and not visited[inb]:
                    visited[inb] = True
                    stack.append(inb)
        n_comp += 1
        sz = len(comp)
        if sz == 1:
            u = comp[0]
            if not A[u]:
                A[u] = True
                gain += int(w[u])
                n_opt += 1
        elif sz <= 100:
            sel, old_w, new_w, _ = solve_mwis_clique_cpsat(comp, A, w, st, adj, 2.0, 100 + n_comp, tie_break=False)
            if sel is not None and new_w > old_w:
                for u in comp:
                    A[u] = False
                for u in sel:
                    A[u] = True
                gain += new_w - old_w
                n_opt += 1
    cost = total_w - int(w[A].sum())
    log(f"[{h10} P0] {time.monotonic()-t0:.2f}s comps={n_comp} improved_comps={n_opt} gain={gain} cost={cost}")
    return cost, gain


def phase1_crossover(h10, A, basins, n, w, ok, st, adj, total_w, best_pos):
    t0 = time.monotonic()
    cost = total_w - int(w[A].sum())
    tc = build_tight_cnt(A, n, st, adj)
    total_gain = 0

    for name, B in basins:
        if check_viol(B, st, adj) != 0:
            log(f"[{h10} P1] skip {name}: infeasible")
            continue
        bcost = total_w - int(w[B].sum())
        diff = A ^ B
        diff_nodes = np.nonzero(diff)[0]
        if len(diff_nodes) == 0:
            log(f"[{h10} P1] {name} (cost={bcost}): identical to incumbent")
            continue
        in_diff = diff
        seen = np.zeros(n + 1, dtype=bool)
        comps = []
        for v in diff_nodes:
            iv = int(v)
            if seen[iv]:
                continue
            q = [iv]
            seen[iv] = True
            comp = []
            while q:
                u = q.pop()
                comp.append(u)
                for nb in adj[st[u]:st[u + 1]]:
                    inb = int(nb)
                    if in_diff[inb] and not seen[inb]:
                        seen[inb] = True
                        q.append(inb)
            comps.append(comp)

        b_gain = 0
        for ci, comp in enumerate(comps):
            wA = sum(int(w[u]) for u in comp if A[u])
            wB = sum(int(w[u]) for u in comp if B[u])
            if len(comp) <= 2500:
                sel, old_w, new_w, _ = solve_mwis_clique_cpsat(comp, A, w, st, adj, 3.0, 2000 + ci, tie_break=False)
                if sel is not None and new_w > old_w:
                    for u in comp:
                        if A[u]:
                            A[u] = False
                            tc[adj[st[u]:st[u + 1]]] -= 1
                    for u in sel:
                        A[u] = True
                        tc[adj[st[u]:st[u + 1]]] += 1
                    b_gain += new_w - old_w
            elif wB > wA:
                for u in comp:
                    if A[u]:
                        A[u] = False
                        tc[adj[st[u]:st[u + 1]]] -= 1
                for u in comp:
                    if B[u]:
                        A[u] = True
                        tc[adj[st[u]:st[u + 1]]] += 1
                b_gain += wB - wA

        h_gain = 0
        for ci, comp in enumerate(comps):
            if len(comp) > 600:
                continue
            comp_set = set(comp)
            in_S = [u for u in comp if A[u]]
            cnt_in_S = {}
            for u in in_S:
                for nb in adj[st[u]:st[u + 1]]:
                    inb = int(nb)
                    if not A[inb]:
                        cnt_in_S[inb] = cnt_in_S.get(inb, 0) + 1
            free = list(comp_set)
            for v, c in cnt_in_S.items():
                if v not in comp_set and ok[v] and c == tc[v]:
                    free.append(v)
            if len(free) > 1500:
                free = list(comp_set)
            sel, old_w, new_w, _ = solve_mwis_clique_cpsat(free, A, w, st, adj, 3.0, 3000 + ci, tie_break=False)
            if sel is not None and new_w > old_w:
                for u in free:
                    if A[u]:
                        A[u] = False
                        tc[adj[st[u]:st[u + 1]]] -= 1
                for u in sel:
                    A[u] = True
                    tc[adj[st[u]:st[u + 1]]] += 1
                h_gain += new_w - old_w

        total_gain += b_gain + h_gain
        cost = total_w - int(w[A].sum())
        if b_gain + h_gain > 0:
            save_pos_atomic(best_pos, A)
        log(f"[{h10} P1] {name} (cost={bcost}): |diff|={len(diff_nodes)} comps={len(comps)} xover={b_gain} hybrid={h_gain} -> cost={cost}")

    log(f"[{h10} P1] done in {time.monotonic()-t0:.2f}s total_gain={total_gain} cost={cost}")
    return cost, total_gain, tc


def grow_corridor(s0, target_K, max_nodes, A, ok, st, adj, tc, used_halo):
    in_S = {s0}
    S = [s0]
    cnt_in_S = {}
    q = deque()

    def push_from(u):
        for nb in adj[st[u]:st[u + 1]]:
            inb = int(nb)
            if not A[inb]:
                c = cnt_in_S.get(inb, 0) + 1
                cnt_in_S[inb] = c
                if ok[inb] and 2 <= tc[inb] <= 3:
                    q.append(inb)

    if not A[s0] or s0 in used_halo:
        return None, None
    push_from(s0)

    while q and len(S) < target_K:
        bridge = q.popleft()
        for nb in adj[st[bridge]:st[bridge + 1]]:
            v = int(nb)
            if A[v] and v not in in_S and v not in used_halo:
                in_S.add(v)
                S.append(v)
                push_from(v)
                if len(S) >= target_K:
                    break
        if len(S) < target_K and not q and len(S) < target_K // 2:
            break

    free = list(S)
    halo = set(in_S)
    for v, c in cnt_in_S.items():
        if ok[v] and c == tc[v] and v not in used_halo:
            free.append(v)
            halo.add(v)
            if len(free) >= max_nodes:
                break
    if len(free) < 8:
        return None, None
    return free, halo


def grow_large_bfs(s0, target_K, A, ok, st, adj, used_halo, rng):
    if s0 in used_halo:
        return None, None
    R = [s0]
    inR = {s0}
    q = 0
    while q < len(R) and len(R) < target_K:
        u = R[q]
        q += 1
        nbs = adj[st[u]:st[u + 1]]
        ln = len(nbs)
        if ln == 0:
            continue
        start = rng.randrange(ln)
        for off in range(ln):
            v = int(nbs[(start + off) % ln])
            if ok[v] and v not in inR and v not in used_halo:
                inR.add(v)
                R.append(v)
                if len(R) >= target_K:
                    break
    free = []
    halo = set()
    for v in R:
        if A[v]:
            free.append(v)
            halo.add(v)
        else:
            blocked = False
            for nb in adj[st[v]:st[v + 1]]:
                inb = int(nb)
                if A[inb] and inb not in inR:
                    blocked = True
                    break
            if not blocked:
                free.append(v)
                halo.add(v)
    if len(free) < 12:
        return None, None
    return free, halo


def _worker_task(args):
    free, A_snap, w, st, adj, tlim, seed, mode = args
    sel, old_w, new_w, status = solve_mwis_clique_cpsat(free, A_snap, w, st, adj, tlim, seed, tie_break=True)
    return mode, free, sel, old_w, new_w, status


def phase2_parallel_lns(h10, bar, A, tc, n, w, ok, st, adj, total_w, budget_s, best_pos, seed=42, allow_early_exit=True):
    rng = random.Random(seed)
    ok_idx = np.nonzero(ok)[0]
    sel_idx = np.nonzero(A)[0]
    cost = total_w - int(w[A].sum())
    early_exit_cost = bar - EARLY_EXIT_MARGIN
    t0 = time.monotonic()
    last_imp_t = t0
    iters = 0
    imps = 0
    plateau_moves = 0
    total_gain = 0
    mode_imps = {"corridor": 0, "ball": 0}
    mode_iters = {"corridor": 0, "ball": 0}

    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as ex:
        while time.monotonic() - t0 < budget_s:
            if allow_early_exit and cost <= early_exit_cost and (time.monotonic() - last_imp_t) >= EARLY_EXIT_STALL_S:
                log(f"[{h10} P2] Early exit: cost={cost} <= {early_exit_cost} and stalled {EARLY_EXIT_STALL_S:.0f}s")
                break
            tasks = []
            used_halo = set()
            sel_len = len(sel_idx)
            ok_len = len(ok_idx)
            attempts = 0
            while len(tasks) < WORKERS and attempts < 80:
                attempts += 1
                is_corridor = (rng.random() < 0.60)
                if is_corridor:
                    s0 = int(sel_idx[rng.randrange(sel_len)])
                    K = rng.randint(80, 350)
                    free, _ = grow_corridor(s0, K, 1800, A, ok, st, adj, tc, used_halo)
                    mode = "corridor"
                else:
                    s0 = int(ok_idx[rng.randrange(ok_len)])
                    K = rng.randint(600, 1600)
                    free, _ = grow_large_bfs(s0, K, A, ok, st, adj, used_halo, rng)
                    mode = "ball"
                if free is None:
                    continue
                conflict = False
                ext = set(free)
                for u in free:
                    if u in used_halo:
                        conflict = True
                        break
                    for nb in adj[st[u]:st[u + 1]]:
                        inb = int(nb)
                        if inb in used_halo:
                            conflict = True
                            break
                        ext.add(inb)
                    if conflict:
                        break
                if conflict:
                    continue
                used_halo |= ext
                tasks.append((free, A, w, st, adj, 5.0, rng.randint(1, 10**9), mode))

            if not tasks:
                continue

            futs = [ex.submit(_worker_task, t) for t in tasks]
            changed = False
            for fut in futs:
                mode, free, sel, old_w, new_w, status = fut.result()
                iters += 1
                mode_iters[mode] += 1
                if sel is None:
                    continue
                if new_w >= old_w:
                    old_set = {u for u in free if A[u]}
                    new_set = set(sel)
                    if old_set == new_set:
                        continue
                    rem = old_set - new_set
                    add = new_set - old_set
                    for u in rem:
                        A[u] = False
                        tc[adj[st[u]:st[u + 1]]] -= 1
                    for u in add:
                        A[u] = True
                        tc[adj[st[u]:st[u + 1]]] += 1
                    if new_w > old_w:
                        delta = new_w - old_w
                        cost -= delta
                        total_gain += delta
                        imps += 1
                        mode_imps[mode] += 1
                        last_imp_t = time.monotonic()
                        changed = True
                        log(f"  [{h10} {time.monotonic()-t0:6.1f}s] it={iters:5d} {mode:8s} |free|={len(free):4d} +{delta} -> cost={cost} (vs {bar}: {cost-bar:+d}) [{status}]")
                    else:
                        plateau_moves += 1
            if changed:
                sel_idx = np.nonzero(A)[0]
                save_pos_atomic(best_pos, A)
            elif iters % 150 == 0:
                sel_idx = np.nonzero(A)[0]
                log(f"  [{h10} {time.monotonic()-t0:6.1f}s] it={iters:5d} cost={cost} imps={imps} plateau={plateau_moves} corr={mode_imps['corridor']}/{mode_iters['corridor']} ball={mode_imps['ball']}/{mode_iters['ball']}")

    log(f"[{h10} P2] done in {time.monotonic()-t0:.1f}s iters={iters} imps={imps} plateau={plateau_moves} gain={total_gain} cost={cost} mode_imps={mode_imps}")
    return cost, total_gain, iters, imps


def expand_and_check(h10, inst, pos_sol, full_sol):
    p = subprocess.run(
        [str(EXPAND_PC), str(inst), str(pos_sol), "1", "1", str(full_sol)],
        capture_output=True, text=True, timeout=300, preexec_fn=make_preexec(4096),
    )
    assert p.returncode == 0, f"expand_pc failed for {h10}: rc={p.returncode} err={p.stderr}"
    r = subprocess.run(
        ["bash", str(CHK), str(full_sol), str(inst), h10],
        cwd=str(WS), capture_output=True, text=True, timeout=300,
    )
    out = (r.stdout or "").strip()
    log(f"  [{h10} chk.sh] {out}")
    m = re.search(r"broken 0 .*cost (\d+) VALID.*hash True", out)
    assert m, f"chk.sh failed for {h10}: rc={r.returncode} out={out} err={r.stderr}"
    return int(m[1]), out


def ensure_v_prefix(path_in, path_out):
    txt = Path(path_in).read_text().strip()
    if not txt.startswith("v "):
        txt = "v " + txt
    Path(path_out).write_text(txt + "\n")


def run_row(row):
    h10, bar, old = row["h10"], row["bar"], row["old"]
    inst, gp, seed_a, seed_b = row["inst"], row["gp"], row["seed_a"], row["seed_b"]
    t_row = time.monotonic()
    log(f"\n=== START RAIL {h10} (bar={bar}, old={old}, workers={WORKERS}) ===")

    n, m, w, soft, ok, st, adj, total_w = load_graph(gp)
    A = load_sol(seed_a, n, ok)
    viol = check_viol(A, st, adj)
    start_cost = total_w - int(w[A].sum())
    log(f"[{h10}] loaded n={n:,} edges={m//2:,} total_w={total_w:,} seedA_cost={start_cost} viol={viol} bar={bar}")
    assert viol == 0 and start_cost == bar, f"{h10}: viol={viol} start_cost={start_cost} != bar={bar}"

    best_pos = WORK / f"{h10}_best_pos.sol"
    full_in = WORK / f"{h10}_full_in.sol"
    full_v_in = WORK / f"{h10}_full_v_in.sol"
    full_v_out = WORK / f"{h10}_full_v_out.sol"
    final_full = WORK / f"{h10}_final_full.sol"
    save_pos_atomic(best_pos, A)

    # Phase 0
    _, g0 = phase0_small_components(h10, A, n, w, ok, st, adj, total_w)
    if g0 > 0:
        save_pos_atomic(best_pos, A)

    # Phase 1 crossover with old railway8 answer
    basins = [(f"old_{old}", load_sol(seed_b, n, ok))]
    _, g1, tc = phase1_crossover(h10, A, basins, n, w, ok, st, adj, total_w, best_pos)

    # Phase 2 parallel clique-compressed Corridor + Large-Ball LNS (5 cores, 720s cap)
    c2, g2, it2, imp2 = phase2_parallel_lns(
        h10, bar, A, tc, n, w, ok, st, adj, total_w, PHASE2_BUDGET_S, best_pos,
        seed=20261229 + int(h10[:4], 16), allow_early_exit=True,
    )
    best_cost = c2
    g3 = 0

    # Phase 3: expand_pc + 180s rail_rev_ils polish (+ 60s Phase-2 if improved)
    log(f"[{h10} P3] Expanding best_pos (cost={best_cost}) for 180s rail_rev_ils polish ...")
    expand_and_check(h10, inst, best_pos, full_in)
    ensure_v_prefix(full_in, full_v_in)
    cleanup(full_v_out)
    p = subprocess.run(
        [str(REV_ILS), str(inst), str(full_v_in), "180", "9911", str(full_v_out)],
        capture_output=True, text=True, timeout=260, preexec_fn=make_preexec(4096),
    )
    log(f"  [{h10} rail_rev_ils] rc={p.returncode} tail={(p.stdout or '').strip()[-200:]}")
    if full_v_out.exists() and full_v_out.stat().st_size > 0:
        A_ils = load_sol(full_v_out, n, ok)
        if check_viol(A_ils, st, adj) == 0:
            c_ils = total_w - int(w[A_ils].sum())
            log(f"  [{h10} rail_rev_ils] cost={c_ils} (vs {best_cost})")
            if c_ils < best_cost:
                g3 = best_cost - c_ils
                best_cost = c_ils
                A = A_ils
                tc = build_tight_cnt(A, n, st, adj)
                save_pos_atomic(best_pos, A)
                log(f"  [{h10} P3] Improved by {g3}! Running final 60s Phase-2 pass ...")
                best_cost, g2b, _, _ = phase2_parallel_lns(
                    h10, bar, A, tc, n, w, ok, st, adj, total_w, 60.0, best_pos,
                    seed=1337 + int(h10[:4], 16), allow_early_exit=False,
                )
                g3 += g2b

    # Final expand + chk.sh verification + bank
    final_viol = check_viol(A, st, adj)
    final_cost = total_w - int(w[A].sum())
    assert final_viol == 0 and final_cost == best_cost
    chk_cost, chk_out = expand_and_check(h10, inst, best_pos, final_full)
    assert chk_cost == final_cost, f"{h10}: chk_cost {chk_cost} != final_cost {final_cost}"

    sol_p = SOLS / f"{h10}_{chk_cost}.sol"
    ensure_v_prefix(final_full, sol_p)
    for old_s in glob.glob(str(SOLS / f"{h10}_*.sol")):
        if os.path.abspath(old_s) != os.path.abspath(str(sol_p)):
            os.remove(old_s)

    won = chk_cost < bar
    best_path = str(sol_p)
    if won:
        win_p = WINS / f"WIN_railway-timetabling_{h10}_{chk_cost}.sol"
        shutil.copy2(sol_p, win_p)
        for old_w in glob.glob(str(WINS / f"WIN_railway-timetabling_{h10}_*.sol")):
            if os.path.abspath(old_w) != os.path.abspath(str(win_p)):
                os.remove(old_w)
        best_path = str(win_p)

    cleanup(best_pos, full_in, full_v_in, full_v_out, final_full,
            f"{best_pos}.tmp", f"{full_in}.tmp", f"{final_full}.tmp")

    st_obj = {
        "h10": h10, "family": "railway-timetabling", "bar": bar, "old": old,
        "best_cost": chk_cost, "delta_vs_bar": chk_cost - bar,
        "won": won, "verdict": "WON" if won else "HELD",
        "phase0_gain": g0, "phase1_gain": g1, "phase2_gain": g2,
        "phase2_iters": it2, "phase2_imps": imp2, "phase3_gain": g3,
        "best_sol": best_path, "chk_out": chk_out,
        "elapsed_s": round(time.monotonic() - t_row, 1),
    }
    STATE[h10] = st_obj
    save_state()
    log(f"=== RAIL {h10} DONE in {st_obj['elapsed_s']/60:.1f}m: {st_obj['verdict']} cost={chk_cost} (bar={bar}, delta={chk_cost-bar:+d}) ===")


def main():
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    cap = 8 * 1024 * 1024 * 1024
    resource.setrlimit(resource.RLIMIT_AS, (cap, cap))
    for d in (WORK, LOGS, SOLS, WINS):
        d.mkdir(parents=True, exist_ok=True)
    log("=== START RECLAIM5B RAIL 3 ROWS (5 cores, exact order) ===")
    for row in ROWS:
        try:
            run_row(row)
        except Exception as e:
            log(f"[ERROR in {row['h10']}] {type(e).__name__}: {e}")
            STATE.setdefault(row["h10"], {})["error"] = f"{type(e).__name__}: {e}"
            save_state()
    log("=== RECLAIM5B RAIL 3 COMPLETE ===")


if __name__ == "__main__":
    main()
