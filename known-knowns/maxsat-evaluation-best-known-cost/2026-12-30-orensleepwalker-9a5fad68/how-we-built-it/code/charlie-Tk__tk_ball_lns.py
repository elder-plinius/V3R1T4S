#!/usr/bin/env python3
"""Stage 2: Exact Local-Ball CP-SAT MIS LNS (ortools ONLY) on 4c1825b8c1."""
import concurrent.futures
import os
import random
import resource
import struct
import sys
import time
from collections import deque

import numpy as np
from ortools.sat.python import cp_model

WS = "WORKSPACE"
BASE = f"{WS}/scans/2026-12-15-charlie-Tk"
RMW = f"{WS}/scans/2026-12-14-charlie-railway-mwds"
WORK = f"{BASE}/work"
LOG = f"{BASE}/logs/tk_ball_lns.log"

sys.path.insert(0, f"{RMW}/tools")
sys.path.insert(0, f"{BASE}/tools")
import rail_bank
import tk_bank

resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def log(msg):
    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")


def solve_ball_cpsat(args):
    ball_nodes, blocked_out, cliques_in, edges_in, init_vals, t_lim = args
    k = len(ball_nodes)
    cur_sz = sum(init_vals)
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in range(k)]
    for i in range(k):
        if blocked_out[i]:
            m.Add(x[i] == 0)
        m.AddHint(x[i], init_vals[i])
    for cq in cliques_in:
        m.AddAtMostOne([x[i] for i in cq])
    for i, j in edges_in:
        m.AddBoolOr([x[i].Not(), x[j].Not()])
    m.Maximize(sum(x))

    sv = cp_model.CpSolver()
    sv.parameters.num_search_workers = 1
    sv.parameters.max_time_in_seconds = t_lim
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = [int(sv.Value(x[i])) for i in range(k)]
        nsz = sum(sol)
        if nsz > cur_sz:
            return ball_nodes, sol, cur_sz, nsz, sv.StatusName(st)
    return None


def main():
    budget_secs = float(sys.argv[1]) if len(sys.argv) > 1 else 600.0
    t0 = time.time()
    prefix = f"{WORK}/rail_4c1825b8c1"
    best_is_p = f"{WORK}/4c_best.is"

    n_soft, n_vars, m_edges, offsets, adj = rail_bank.load_csr_edges(f"{prefix}.csr")
    with open(f"{prefix}_cliques.bin", "rb") as f:
        _, nc = struct.unpack("<IQ", f.read(12))
        v_to_cliques = [[] for _ in range(n_soft)]
        cliques = []
        for cid in range(nc):
            (k,) = struct.unpack("<I", f.read(4))
            cq = struct.unpack(f"<{k}I", f.read(4 * k))
            cliques.append(cq)
            for v in cq:
                v_to_cliques[v].append(cid)

    verts = rail_bank.read_is(best_is_p)
    in_I = bytearray(n_soft)
    for v in verts:
        in_I[v] = 1
    cur_sz = len(verts)
    log(f"=== TK BALL LNS start: n_soft={n_soft} |IS|={cur_sz} cost={n_soft-cur_sz} budget={budget_secs:.0f}s ===")

    def get_nbrs(u):
        return adj[offsets[u]:offsets[u + 1]]

    rng = random.Random(20261215)
    locked = bytearray(n_soft)
    sizes = [200, 320, 480]
    rnd = 0

    with concurrent.futures.ProcessPoolExecutor(max_workers=6) as ex:
        while time.time() - t0 < budget_secs - 6.0:
            rnd += 1
            target_sz = sizes[rnd % len(sizes)]
            t_lim = 2.0 if target_sz <= 320 else 4.0
            I_nodes = [v for v in range(n_soft) if in_I[v]]
            locked[:] = b"\x00" * n_soft
            tasks = []

            for _ in range(18):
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
                    nbrs = list(get_nbrs(u))
                    rng.shuffle(nbrs)
                    for w in nbrs:
                        if w not in seen and not locked[w]:
                            seen.add(w)
                            q.append(int(w))
                if len(ball) < 40:
                    continue

                # Lock ball and its neighbors so concurrent balls cannot create an edge conflict!
                conflict = False
                halo = set(ball)
                for u in ball:
                    for w in get_nbrs(u):
                        halo.add(int(w))
                if any(locked[h] for h in halo):
                    continue
                for h in halo:
                    locked[h] = 1

                b_idx = {u: i for i, u in enumerate(ball)}
                blocked_out = [0] * len(ball)
                init_vals = [1 if in_I[u] else 0 for u in ball]
                clq_ids = set()
                for u in ball:
                    for cid in v_to_cliques[u]:
                        clq_ids.add(cid)

                cliques_in = []
                covered_pairs = set()
                for cid in clq_ids:
                    proj = sorted(b_idx[v] for v in cliques[cid] if v in b_idx)
                    if len(proj) >= 2:
                        cliques_in.append(proj)
                        if len(proj) <= 12:
                            for a in range(len(proj)):
                                for b in range(a + 1, len(proj)):
                                    covered_pairs.add((proj[a], proj[b]))

                edges_in = []
                for i, u in enumerate(ball):
                    for w in get_nbrs(u):
                        if w in b_idx:
                            j = b_idx[w]
                            if i < j and (i, j) not in covered_pairs:
                                edges_in.append((i, j))
                        elif in_I[w]:
                            blocked_out[i] = 1

                tasks.append((ball, blocked_out, cliques_in, edges_in, init_vals, t_lim))

            if not tasks:
                continue

            results = list(ex.map(solve_ball_cpsat, tasks))
            rnd_gain = 0
            for res in results:
                if res is None:
                    continue
                b_nodes, sol, old_c, new_c, sname = res
                rnd_gain += (new_c - old_c)
                for u, val in zip(b_nodes, sol):
                    in_I[u] = val
                cur_sz += (new_c - old_c)

            if rnd_gain > 0:
                new_verts = [v for v in range(n_soft) if in_I[v]]
                with open(best_is_p, "w") as f:
                    f.write(f"{len(new_verts)}\n" + " ".join(map(str, new_verts)) + "\n")
                tk_bank.bank_is(best_is_p, prefix)
                log(f"  [BALL rnd={rnd} dt={time.time()-t0:.1f}s] +{rnd_gain} -> |IS|={cur_sz} cost={n_soft-cur_sz}")

    log(f"=== TK BALL LNS DONE: |IS|={cur_sz} cost={n_soft-cur_sz} won={tk_bank.is_won()} dt={time.time()-t0:.1f}s ===")


if __name__ == "__main__":
    main()
