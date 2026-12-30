#!/usr/bin/env python3
"""Weighted MWIS halo-disjoint Local-Ball CP-SAT LNS (6 workers) for railway-timetabling.
Usage: mwis_ball_lns.py <inst.wcnf.xz> <seed_sol_plain> <budget_secs> <out_sol_plain>
"""
import concurrent.futures
import os
import random
import resource
import subprocess
import sys
import time
from collections import deque

from ortools.sat.python import cp_model

resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def solve_ball_cpsat(args):
    ball_nodes, blocked_out, ball_wt, edges_in, init_vals, t_lim = args
    k = len(ball_nodes)
    cur_w = sum(ball_wt[i] * init_vals[i] for i in range(k))
    m = cp_model.CpModel()
    x = [m.new_bool_var("") for _ in range(k)]
    for i in range(k):
        if blocked_out[i]:
            m.add(x[i] == 0)
        m.add_hint(x[i], init_vals[i])
    for i, j in edges_in:
        m.add_bool_or([~x[i], ~x[j]])
    m.maximize(cp_model.LinearExpr.weighted_sum(x, ball_wt))

    sv = cp_model.CpSolver()
    sv.parameters.num_workers = 1
    sv.parameters.max_time_in_seconds = t_lim
    st = sv.solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = [1 if sv.value(x[i]) else 0 for i in range(k)]
        nw = sum(ball_wt[i] * sol[i] for i in range(k))
        if nw > cur_w:
            return ball_nodes, sol, cur_w, nw, sv.status_name(st)
    return None


def load_graph(inst_xz):
    nv = 0
    old_top = 0
    is_old = False
    wt = [0]
    adj = [[]]
    px = subprocess.Popen(["xzcat", inst_xz], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    try:
        for ln in px.stdout:
            if not ln or ln[:1] in (b"c", b"\n", b"\r"):
                continue
            if ln[:1] == b"p":
                p = ln.split()
                if len(p) >= 5 and p[1] == b"wcnf":
                    is_old = True
                    old_top = int(p[4])
                    pnv = int(p[2])
                    if pnv > nv:
                        nv = pnv
                        wt.extend([0] * (nv + 1 - len(wt)))
                        adj.extend([[] for _ in range(nv + 1 - len(adj))])
                continue
            t = ln.split()
            if t[0] == b"h" or (is_old and old_top > 0 and int(t[0]) >= old_top):
                u = -int(t[1]); v = -int(t[2])
                if u != v:
                    adj[u].append(v)
                    adj[v].append(u)
            else:
                w = int(t[0]); u = int(t[1])
                wt[u] += w
    finally:
        if px.stdout:
            px.stdout.close()
        px.wait()
    # Deduplicate adjacency lists
    for u in range(1, nv + 1):
        if len(adj[u]) > 1:
            adj[u] = list(set(adj[u]))
    return nv, wt, adj


def write_sol_atomic(out_sol, in_I, nv):
    tmp = out_sol + ".tmp"
    with open(tmp, "w") as fo:
        fo.write(" ".join(str(v if in_I[v] else -v) for v in range(1, nv + 1)) + "\n")
    os.replace(tmp, out_sol)


def main():
    inst_xz, seed_sol = sys.argv[1], sys.argv[2]
    budget_secs = float(sys.argv[3])
    out_sol = sys.argv[4]
    t0 = time.time()

    nv, wt, adj = load_graph(inst_xz)
    sum_w = sum(wt)
    in_I = bytearray(nv + 1)
    with open(seed_sol) as f:
        for tok in f.read().split():
            lit = int(tok)
            if 1 <= abs(lit) <= nv:
                in_I[abs(lit)] = 1 if lit > 0 else 0
    cur_w = sum(wt[v] for v in range(1, nv + 1) if in_I[v])
    start_w = cur_w
    # Sanity check zero conflicts
    for u in range(1, nv + 1):
        if in_I[u]:
            for v in adj[u]:
                if in_I[v]:
                    print(f"ERROR conflict {u}-{v}", flush=True)
                    sys.exit(2)
    write_sol_atomic(out_sol, in_I, nv)
    print(f"LOADED nv={nv} sum_w={sum_w} start_w={cur_w} start_cost={sum_w - cur_w} budget={budget_secs:.0f}s load_dt={time.time() - t0:.1f}s", flush=True)

    rng = random.Random(20261222)
    locked = bytearray(nv + 1)
    sizes = [160, 260, 380]
    rnd = 0
    drops = 0

    with concurrent.futures.ProcessPoolExecutor(max_workers=6) as ex:
        while time.time() - t0 < budget_secs - 8.0:
            rnd += 1
            target_sz = sizes[rnd % len(sizes)]
            t_lim = 2.5 if target_sz <= 260 else 5.0
            I_nodes = [v for v in range(1, nv + 1) if in_I[v]]
            locked[:] = b"\x00" * (nv + 1)
            tasks = []

            for _ in range(24):
                if len(tasks) >= 6:
                    break
                seed_v = rng.choice(I_nodes)
                if locked[seed_v]:
                    continue
                q = deque([seed_v])
                seen = {seed_v}
                ball = []
                while q and len(ball) < target_sz:
                    u = q.popleft()
                    if locked[u]:
                        continue
                    ball.append(u)
                    nbrs = list(adj[u])
                    rng.shuffle(nbrs)
                    for w in nbrs:
                        if w not in seen and not locked[w]:
                            seen.add(w)
                            q.append(w)
                if len(ball) < 40:
                    continue

                b_set = set(ball)
                halo = set(ball)
                for u in ball:
                    for w in adj[u]:
                        halo.add(w)
                if any(locked[h] for h in halo):
                    continue
                for h in halo:
                    locked[h] = 1

                b_idx = {u: i for i, u in enumerate(ball)}
                blocked_out = [0] * len(ball)
                edges_in = []
                for i, u in enumerate(ball):
                    for w in adj[u]:
                        j = b_idx.get(w)
                        if j is not None:
                            if i < j:
                                edges_in.append((i, j))
                        elif in_I[w]:
                            blocked_out[i] = 1
                ball_wt = [wt[u] for u in ball]
                init_vals = [1 if in_I[u] else 0 for u in ball]
                tasks.append((ball, blocked_out, ball_wt, edges_in, init_vals, t_lim))

            if not tasks:
                continue

            results = list(ex.map(solve_ball_cpsat, tasks))
            rnd_gain = 0
            for res in results:
                if res is None:
                    continue
                ball_nodes, sol, old_bw, new_bw, st = res
                for u, val in zip(ball_nodes, sol):
                    in_I[u] = val
                cur_w += (new_bw - old_bw)
                rnd_gain += (new_bw - old_bw)
                drops += 1
            if rnd_gain > 0:
                write_sol_atomic(out_sol, in_I, nv)
                print(f"DROP rnd={rnd} sz={target_sz} gain={rnd_gain} cost={sum_w - cur_w} dt={time.time() - t0:.1f}s", flush=True)

    print(f"DONE drops={drops} best_cost={sum_w - cur_w} total_gain={cur_w - start_w} dt={time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
