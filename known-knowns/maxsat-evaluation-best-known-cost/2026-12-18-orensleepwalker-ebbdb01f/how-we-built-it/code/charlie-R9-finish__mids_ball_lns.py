#!/usr/bin/env python3
"""Step 1.3: Exact Local-Ball MIDS LNS (CP-SAT) on the DBLP reduced giant component."""
import concurrent.futures
import ctypes
import os
import random
import resource
import sys
import time
from collections import deque

import numpy as np
from ortools.sat.python import cp_model

WS = "WORKSPACE"
BASE = f"{WS}/scans/2026-12-15-charlie-R9-finish"
WORK = f"{BASE}/work"
LOG = f"{BASE}/logs/mids_ball_lns.log"

sys.path.insert(0, f"{BASE}/tools")
import mids_reconstruct

try:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    ctypes.CDLL(None).prctl(4, 0, 0, 0, 0)
except Exception:
    pass


def log(msg):
    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")


def solve_ball_cpsat(args):
    ball_nodes, out_fixed_zero, dom_reqs, edges_in, init_vals, t_lim = args
    k = len(ball_nodes)
    cur_cost = sum(init_vals)
    if cur_cost == 0:
        return None
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(k)]
    for i in range(k):
        if out_fixed_zero[i]:
            m.Add(x[i] == 0)
    for req in dom_reqs:
        m.AddBoolOr([x[i] for i in req])
    for i, j in edges_in:
        m.AddBoolOr([x[i].Not(), x[j].Not()])
    for i in range(k):
        m.AddHint(x[i], init_vals[i])
    m.Minimize(sum(x))

    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = t_lim
    sv.parameters.num_workers = 1
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = [int(sv.Value(x[i])) for i in range(k)]
        new_cost = sum(sol)
        if new_cost < cur_cost:
            return ball_nodes, sol, cur_cost, new_cost, sv.StatusName(st)
    return None


def main():
    budget_secs = float(sys.argv[1]) if len(sys.argv) > 1 else 360.0
    t0 = time.time()
    d = np.load(f"{WORK}/dblp_map.npz")
    ng = int(d["ng"])
    small_opt_cost = int(d["small_opt_cost"])
    offsets = d["offsets"]
    flat_adj = d["flat_adj"]

    best_txt = f"{WORK}/dblp_giant_best.txt"
    vals = [int(x) for x in open(best_txt).read().split()]
    assert vals[0] == small_opt_cost
    in_S = bytearray(ng)
    for gi in vals[1:]:
        in_S[gi] = 1
    dom_cnt = np.zeros(ng, dtype=np.int32)
    for u in range(ng):
        if in_S[u]:
            dom_cnt[u] += 1
            for w in flat_adj[offsets[u]:offsets[u + 1]]:
                dom_cnt[w] += 1

    s_size = sum(in_S)
    log(f"=== MIDS BALL LNS start: ng={ng} total={s_size + small_opt_cost} (giant={s_size}), budget={budget_secs:.0f}s ===")

    def get_nbrs(u):
        return flat_adj[offsets[u]:offsets[u + 1]]

    rng = random.Random(20261215)
    locked = bytearray(ng)
    ball_sizes = [120, 200, 320]
    rnd = 0
    total_saved = 0

    with concurrent.futures.ProcessPoolExecutor(max_workers=6) as ex:
        while time.time() - t0 < budget_secs - 5.0:
            rnd += 1
            target_sz = ball_sizes[rnd % len(ball_sizes)]
            t_lim = 2.0 if target_sz <= 200 else 3.5

            # Pick 6 disjoint balls centered on dom_cnt >= 2 or S nodes
            dom2_nodes = [v for v in range(ng) if not in_S[v] and dom_cnt[v] >= 2]
            S_nodes = [v for v in range(ng) if in_S[v]]
            locked[:] = b"\x00" * ng
            tasks = []

            for b_i in range(18):  # up to 18 attempts to find 6 disjoint balls
                if len(tasks) >= 6:
                    break
                if dom2_nodes and (b_i % 2 == 0):
                    seed_v = rng.choice(dom2_nodes)
                else:
                    seed_v = rng.choice(S_nodes)
                if locked[seed_v]:
                    continue

                # Grow BFS ball up to target_sz skipping locked
                q = deque([seed_v])
                seen = {seed_v}
                ball = []
                while q and len(ball) < target_sz:
                    u = q.popleft()
                    if locked[u]:
                        continue
                    ball.append(u)
                    nbrs = list(get_nbrs(u))
                    rng.shuffle(nbrs)
                    for w in nbrs:
                        if w not in seen and not locked[w]:
                            seen.add(w)
                            q.append(int(w))
                if len(ball) < 25:
                    continue

                ball_set = set(ball)
                # Lock B U N(B) U N(N(B))? Wait: locking closed neighborhood N[B] + boundary dominated nodes ensures disjointness!
                # Even simpler & 100% safe: lock B and N(B) and all vertices adjacent to N(B) boundary!
                halo = set(ball)
                for u in ball:
                    for w in get_nbrs(u):
                        halo.add(int(w))
                conflict = False
                for h in halo:
                    if locked[h]:
                        conflict = True
                        break
                if conflict:
                    continue
                for h in halo:
                    locked[h] = 1
                    for z in get_nbrs(h):
                        locked[int(z)] = 1

                # Build CP-SAT subproblem args
                b_idx = {u: i for i, u in enumerate(ball)}
                out_fixed_zero = [0] * len(ball)
                dom_reqs = []
                edges_in = []
                init_vals = [1 if in_S[u] else 0 for u in ball]
                boundary = set()

                for i, u in enumerate(ball):
                    ext_dom = False
                    in_nbrs = []
                    for w in get_nbrs(u):
                        w = int(w)
                        if w in b_idx:
                            j = b_idx[w]
                            in_nbrs.append(j)
                            if i < j:
                                edges_in.append((i, j))
                        else:
                            boundary.add(w)
                            if in_S[w]:
                                ext_dom = True
                    if ext_dom:
                        out_fixed_zero[i] = 1
                    else:
                        dom_reqs.append([i] + in_nbrs)

                # Boundary vertices w not in B that are NOT in S and have no neighbor in S \ B
                for w in boundary:
                    if in_S[w]:
                        continue
                    has_out_dom = False
                    in_req = []
                    for z in get_nbrs(w):
                        z = int(z)
                        if z in b_idx:
                            in_req.append(b_idx[z])
                        elif in_S[z]:
                            has_out_dom = True
                            break
                    if not has_out_dom:
                        dom_reqs.append(in_req)

                tasks.append((ball, out_fixed_zero, dom_reqs, edges_in, init_vals, t_lim))

            if not tasks:
                continue

            results = list(ex.map(solve_ball_cpsat, tasks))
            rnd_saved = 0
            for res in results:
                if res is None:
                    continue
                b_nodes, sol, old_c, new_c, sname = res
                rnd_saved += old_c - new_c
                # Apply update incrementally
                for u, val in zip(b_nodes, sol):
                    old_v = in_S[u]
                    if old_v == val:
                        continue
                    if val == 0:
                        in_S[u] = 0
                        dom_cnt[u] -= 1
                        for w in get_nbrs(u):
                            dom_cnt[int(w)] -= 1
                    else:
                        in_S[u] = 1
                        dom_cnt[u] += 1
                        for w in get_nbrs(u):
                            dom_cnt[int(w)] += 1
                s_size -= (old_c - new_c)

            if rnd_saved > 0:
                total_saved += rnd_saved
                # Flush dblp_giant_best.txt
                tmp = best_txt + ".tmp"
                with open(tmp, "w") as f:
                    f.write(f"{small_opt_cost}\n")
                    for u in range(ng):
                        if in_S[u]:
                            f.write(f"{u}\n")
                os.rename(tmp, best_txt)
                log(f"  [BALL rnd={rnd} dt={time.time()-t0:.1f}s] -{rnd_saved} -> total={s_size + small_opt_cost} (cum_lns=-{total_saved})")

    log(f"=== MIDS BALL LNS DONE: total={s_size + small_opt_cost} (lns_saved=-{total_saved}, dt={time.time()-t0:.1f}s) ===")
    mids_reconstruct.reconstruct_and_bank()


if __name__ == "__main__":
    main()
