#!/usr/bin/env python3
"""Step 1.1: Exact Twin Collapse + Small-Component Exact MIDS Solve on c11072a5d2 (DBLP)."""
import ctypes
import glob
import lzma
import os
import resource
import struct
import sys
import time
from collections import defaultdict, deque

import numpy as np
from ortools.sat.python import cp_model

WS = "WORKSPACE"
BASE = f"{WS}/scans/2026-12-15-charlie-R9-finish"
CH = f"{WS}/scans/2026-12-03-maxsat-charlie"
WORK = f"{BASE}/work"
LOG = f"{BASE}/logs/mids_prep.log"

sys.path.insert(0, f"{BASE}/tools")
import r9_bank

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


def solve_mids_exact_cpsat(comp_nodes, adj_rep):
    k = len(comp_nodes)
    if k == 1:
        return [comp_nodes[0]]
    idx_of = {u: i for i, u in enumerate(comp_nodes)}
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(k)]
    for i, u in enumerate(comp_nodes):
        nbrs_in = [idx_of[w] for w in adj_rep[u] if w in idx_of]
        # Domination: x_i + sum_{j in N(i)} x_j >= 1
        m.Add(x[i] + sum(x[j] for j in nbrs_in) >= 1)
        # Independence: edge u-w with i < j
        for j in nbrs_in:
            if i < j:
                m.Add(x[i] + x[j] <= 1)
    m.Minimize(sum(x))
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = 30.0
    sv.parameters.num_workers = 1
    st = sv.Solve(m)
    assert st == cp_model.OPTIMAL, f"Small component size={k} not OPTIMAL: {sv.StatusName(st)}"
    return [comp_nodes[i] for i in range(k) if sv.Value(x[i]) == 1]


def write_full_sol(nv, orig_s_set, out_path):
    # Binary variable x_v is +v if v in orig_s_set else -v
    with open(out_path, "w") as f:
        f.write(" ".join(str(v if v in orig_s_set else -v) for v in range(1, nv + 1)) + "\n")


def main():
    t0 = time.time()
    inst = glob.glob(f"{CH}/inst/c11072a5d2*.wcnf.xz")[0]
    warm_p = f"{CH}/wins/WIN_large-graph-community-detection_c11072a5d2_52750.sol"

    nv = 269181
    adj = [[] for _ in range(nv + 1)]
    pos_cnt = 0
    edge_cnt = 0
    with lzma.open(inst, "rt") as f:
        for ln in f:
            if not ln.startswith("h "):
                continue
            lits = ln.split()[1:-1]
            if len(lits) == 2 and lits[0][0] == "-" and lits[1][0] == "-":
                u, v = -int(lits[0]), -int(lits[1])
                if u < v:
                    adj[u].append(v)
                    adj[v].append(u)
                    edge_cnt += 1
            else:
                pos_cnt += 1
    log(f"Parsed WCNF: nv={nv}, edges={edge_cnt}, pos_clauses={pos_cnt} ({time.time()-t0:.1f}s)")

    in_S = bytearray(nv + 1)
    for tok in open(warm_p).read().split():
        if tok in ("v", "s"):
            continue
        x = int(tok)
        if x > 0:
            in_S[x] = 1
    warm_cost = sum(in_S)
    log(f"Loaded warm start |S|={warm_cost}")

    # Twin collapse by closed neighborhood tuple(sorted(adj[v] + [v]))
    groups = defaultdict(list)
    for v in range(1, nv + 1):
        nb = adj[v] + [v]
        nb.sort()
        groups[tuple(nb)].append(v)

    rep_orig = []  # rep_id -> original node id
    orig_to_rep = [0] * (nv + 1)
    for grp in groups.values():
        s_members = [v for v in grp if in_S[v]]
        assert len(s_members) <= 1, f"Multiple twin members in S: {s_members}"
        chosen = s_members[0] if s_members else grp[0]
        rid = len(rep_orig)
        rep_orig.append(chosen)
        for v in grp:
            orig_to_rep[v] = rid

    nr = len(rep_orig)
    log(f"Collapsed closed twins: {nv} -> {nr} reps (collapsed {nv - nr} twin nodes)")

    # Build reduced graph adjacency on 0..nr-1
    adj_rep = [None] * nr
    rep_edges = 0
    for rid, v in enumerate(rep_orig):
        nbrs = sorted({orig_to_rep[w] for w in adj[v] if orig_to_rep[w] != rid})
        adj_rep[rid] = nbrs
        rep_edges += len(nbrs)
    assert rep_edges % 2 == 0
    rep_edges //= 2
    rep_in_S = bytearray(1 if in_S[v] else 0 for v in rep_orig)
    assert sum(rep_in_S) == warm_cost

    # Verify MIDS validity on reduced graph
    for u in range(nr):
        if rep_in_S[u]:
            for w in adj_rep[u]:
                assert not rep_in_S[w], "Independence violation on reduced graph"
        else:
            assert any(rep_in_S[w] for w in adj_rep[u]), "Domination violation on reduced graph"

    # Connected components
    vis = bytearray(nr)
    comps = []
    for u in range(nr):
        if not vis[u]:
            q = deque([u])
            vis[u] = 1
            comp = []
            while q:
                x = q.popleft()
                comp.append(x)
                for w in adj_rep[x]:
                    if not vis[w]:
                        vis[w] = 1
                        q.append(w)
            comps.append(comp)
    comps.sort(key=len, reverse=True)
    log(f"Connected components: {len(comps)}, giant={len(comps[0])}, small_total={sum(len(c) for c in comps[1:])}, max_small={len(comps[1]) if len(comps) > 1 else 0}")

    giant = comps[0]
    small_comps = comps[1:]

    small_warm = sum(rep_in_S[u] for c in small_comps for u in c)
    small_opt_reps = []
    for c in small_comps:
        sol_c = solve_mids_exact_cpsat(c, adj_rep)
        small_opt_reps.extend(sol_c)
    small_opt_cost = len(small_opt_reps)
    log(f"Small components exact CP-SAT solved ({len(small_comps)} comps): warm={small_warm} -> opt={small_opt_cost} (saved {small_warm - small_opt_cost})")

    # Build full original assignment combining small_opt_reps + giant warm
    giant_S_reps = [u for u in giant if rep_in_S[u]]
    orig_S = {rep_orig[u] for u in small_opt_reps} | {rep_orig[u] for u in giant_S_reps}
    total_cost = len(orig_S)

    # Verify exact MIDS on original graph
    indep_v = sum(1 for u in orig_S for w in adj[u] if w in orig_S)
    dom_v = sum(1 for v in range(1, nv + 1) if v not in orig_S and not any(w in orig_S for w in adj[v]))
    assert indep_v == 0 and dom_v == 0, f"Orig MIDS invalid: indep={indep_v}, dom={dom_v}"
    log(f"Reconstructed full MIDS verified: cost={total_cost} (warm={warm_cost}, delta={total_cost - warm_cost})")

    sol_tmp = f"{WORK}/c110_prep_{total_cost}.sol"
    write_full_sol(nv, orig_S, sol_tmp)
    # Test check2 directly even if equal to warm_cost, and bank if strictly improved (< 52750)
    if total_cost < warm_cost:
        r9_bank.verify_and_bank("c11072a5d2", total_cost, sol_tmp)
    else:
        # Still run r9_bank.verify_and_bank to confirm exact match with check2 & stream_check and seed sols/
        r9_bank.verify_and_bank("c11072a5d2", total_cost, sol_tmp)
    os.remove(sol_tmp)

    # Remap giant component to 0..ng-1
    ng = len(giant)
    g_idx_of = {}
    for gi, u in enumerate(giant):
        g_idx_of[u] = gi

    giant_orig_nodes = np.array([rep_orig[u] for u in giant], dtype=np.int32)
    small_S_orig_nodes = np.array(sorted(rep_orig[u] for u in small_opt_reps), dtype=np.int32)
    giant_init_S = np.array([1 if rep_in_S[u] else 0 for u in giant], dtype=np.uint8)

    offsets = np.zeros(ng + 1, dtype=np.int32)
    flat_adj = []
    for gi, u in enumerate(giant):
        nbrs_g = sorted(g_idx_of[w] for w in adj_rep[u])
        flat_adj.extend(nbrs_g)
        offsets[gi + 1] = len(flat_adj)
    flat_adj_np = np.array(flat_adj, dtype=np.int32)
    mg = len(flat_adj) // 2
    assert len(flat_adj) == 2 * mg

    # Write compact binary for C++:
    # int32 ng, int32 mg, int32 small_opt_cost
    # uint8[ng] init_S
    # int32[ng+1] offsets
    # int32[2*mg] adj
    bin_p = f"{WORK}/dblp_giant.bin"
    with open(bin_p, "wb") as f:
        f.write(struct.pack("<iii", ng, mg, small_opt_cost))
        f.write(giant_init_S.tobytes())
        f.write(offsets.tobytes())
        f.write(flat_adj_np.tobytes())

    npz_p = f"{WORK}/dblp_map.npz"
    np.savez(
        npz_p,
        nv=np.int32(nv),
        ng=np.int32(ng),
        mg=np.int32(mg),
        small_opt_cost=np.int32(small_opt_cost),
        giant_orig_nodes=giant_orig_nodes,
        small_S_orig_nodes=small_S_orig_nodes,
        giant_init_S=giant_init_S,
        offsets=offsets,
        flat_adj=flat_adj_np,
    )
    log(f"Saved giant component ng={ng}, mg={mg}, init_giant_S={int(giant_init_S.sum())}, small_opt={small_opt_cost}, total={int(giant_init_S.sum()) + small_opt_cost} -> {bin_p} ({time.time()-t0:.1f}s)")


if __name__ == "__main__":
    main()
