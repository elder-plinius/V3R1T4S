#!/usr/bin/env python3
"""Stage 0: Extract railway MIS graph, verify baseline 25426, and apply lossless MIS kernelization."""
import glob
import lzma
import os
import resource
import struct
import subprocess
import sys
import time
from collections import deque

import numpy as np
from ortools.sat.python import cp_model

WS = "WORKSPACE"
BASE = f"{WS}/scans/2026-12-15-charlie-Tk"
RMW = f"{WS}/scans/2026-12-14-charlie-railway-mwds"
OV = f"{WS}/scans/2026-12-15-charlie-overnight"
CH = f"{WS}/scans/2026-12-03-maxsat-charlie"
WORK = f"{BASE}/work"
RAIL_EXTRACT = f"{RMW}/tools/rail_extract"
WARM_XZ = f"{OV}/wins/WIN_railway-timetabling_4c1825b8c1_25426.sol.xz"

sys.path.insert(0, f"{RMW}/tools")
sys.path.insert(0, f"{BASE}/tools")
import rail_bank
import tk_bank

resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def solve_small_mis_cpsat(comp_nodes, adj):
    k = len(comp_nodes)
    idx_of = {u: i for i, u in enumerate(comp_nodes)}
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in range(k)]
    for i, u in enumerate(comp_nodes):
        for w in adj[u]:
            j = idx_of.get(w)
            if j is not None and i < j:
                m.AddBoolOr([x[i].Not(), x[j].Not()])
    m.Maximize(sum(x))
    sv = cp_model.CpSolver()
    sv.parameters.num_search_workers = 1
    sv.parameters.max_time_in_seconds = 30.0
    st = sv.Solve(m)
    assert st == cp_model.OPTIMAL, f"Small comp size={k} not OPTIMAL: {sv.StatusName(st)}"
    return [comp_nodes[i] for i in range(k) if sv.Value(x[i]) == 1]


def main():
    t0 = time.time()
    h10 = "4c1825b8c1"
    prefix = f"{WORK}/rail_{h10}"
    inst = glob.glob(f"{CH}/inst/{h10}*.wcnf.xz")[0]

    subprocess.run(["bash", "-c", 'xzcat "$1" | "$2" "$3"', "x", inst, RAIL_EXTRACT, prefix], check=True)
    n_soft, n_vars, m_edges, offsets, adj_flat = rail_bank.load_csr_edges(f"{prefix}.csr")
    print(f"Extracted CSR: n_soft={n_soft}, n_vars={n_vars}, m_edges={m_edges} ({time.time()-t0:.1f}s)", flush=True)

    # Decode warm start (|IS| = 5203, cost = 25426)
    warm_verts = []
    for tok in lzma.open(WARM_XZ, "rt").read().split():
        x = int(tok)
        if 1 <= x <= n_soft:
            warm_verts.append(x - 1)
    warm_verts.sort()
    best_is_p = f"{WORK}/4c_best.is"
    with open(best_is_p, "w") as f:
        f.write(f"{len(warm_verts)}\n" + " ".join(map(str, warm_verts)) + "\n")
    cost0 = tk_bank.bank_is(best_is_p, prefix, h10)
    assert cost0 == 25426 and len(warm_verts) == 5203

    # Build mutable adjacency sets for exact lossless MIS kernelization
    adj = [set() for _ in range(n_soft)]
    for u in range(n_soft):
        for p in range(offsets[u], offsets[u + 1]):
            adj[u].add(int(adj_flat[p]))

    alive = bytearray([1]) * n_soft
    in_I = bytearray(n_soft)
    for v in warm_verts:
        in_I[v] = 1
    forced_IS = []

    def delete_vertex(v):
        alive[v] = 0
        for w in list(adj[v]):
            adj[w].discard(v)
        adj[v].clear()

    def is_clique(nodes):
        lst = list(nodes)
        for i in range(len(lst)):
            ai = adj[lst[i]]
            for j in range(i + 1, len(lst)):
                if lst[j] not in ai:
                    return False
        return True

    # Iterative lossless reductions: isolated, simplicial (deg <= 12), dominance (N[u] subseteq N[v])
    rnd = 0
    simp_del = 0
    dom_del = 0
    while True:
        rnd += 1
        changed = False

        # 1. Simplicial vertices (deg 0, deg 1, or 2 <= deg <= 12 clique neighborhood)
        for v in range(n_soft):
            if not alive[v]:
                continue
            d = len(adj[v])
            if d == 0:
                forced_IS.append(v)
                in_I[v] = 1
                delete_vertex(v)
                simp_del += 1
                changed = True
            elif d == 1 or (d <= 12 and is_clique(adj[v])):
                nbrs = list(adj[v])
                # Update in_I: clear any member in N[v], add v
                for w in nbrs:
                    in_I[w] = 0
                in_I[v] = 1
                forced_IS.append(v)
                for w in nbrs:
                    delete_vertex(w)
                    simp_del += 1
                delete_vertex(v)
                simp_del += 1
                changed = True

        # 2. Vertex dominance: for edge (u, v) with deg(u) <= deg(v), if N[u] subseteq N[v], delete v!
        for u in range(n_soft):
            if not alive[u] or not adj[u]:
                continue
            nu_closed = adj[u] | {u}
            du = len(adj[u])
            for v in list(adj[u]):
                if not alive[v]:
                    continue
                if du <= len(adj[v]):
                    # Check nu_closed subseteq adj[v] U {v}
                    nv_closed = adj[v] | {v}
                    if nu_closed.issubset(nv_closed):
                        if in_I[v]:
                            in_I[v] = 0
                            in_I[u] = 1
                        delete_vertex(v)
                        dom_del += 1
                        changed = True

        if not changed:
            break

    rem_nodes = [v for v in range(n_soft) if alive[v]]
    print(f"Kernelization ({rnd} rounds): simp_removed={simp_del} (forced={len(forced_IS)}), dom_removed={dom_del}, remaining={len(rem_nodes)}", flush=True)

    # Connected components on remaining kernelized graph
    vis = bytearray(n_soft)
    comps = []
    for u in rem_nodes:
        if not vis[u]:
            q = deque([u])
            vis[u] = 1
            comp = []
            while q:
                x = q.popleft()
                comp.append(x)
                for w in adj[x]:
                    if alive[w] and not vis[w]:
                        vis[w] = 1
                        q.append(w)
            comps.append(comp)
    comps.sort(key=len, reverse=True)
    small_comps = [c for c in comps if len(c) <= 250]
    large_comps = [c for c in comps if len(c) > 250]
    print(f"Kernel components: total={len(comps)}, large={[(len(c)) for c in large_comps]}, small={len(small_comps)} (verts={sum(len(c) for c in small_comps)})", flush=True)

    # Solve all small components to proven optimality
    small_warm = sum(in_I[v] for c in small_comps for v in c)
    small_opt = 0
    for c in small_comps:
        opt_c = solve_small_mis_cpsat(c, adj)
        small_opt += len(opt_c)
        forced_IS.extend(opt_c)
        for v in c:
            in_I[v] = 0
            delete_vertex(v)

    kernel_nodes = sorted(v for v in range(n_soft) if alive[v])
    warm_in_kernel = [v for v in kernel_nodes if in_I[v]]
    full_I = sorted(set(forced_IS) | set(warm_in_kernel))
    rail_bank.verify_is_on_csr(f"{prefix}.csr", full_I)

    print(f"After small comps ({small_warm} -> {small_opt}): forced_IS={len(forced_IS)}, kernel_nodes={len(kernel_nodes)}, warm_kernel={len(warm_in_kernel)}, total_IS={len(full_I)} (cost={n_soft - len(full_I)})", flush=True)
    if len(full_I) > 5203:
        with open(best_is_p, "w") as f:
            f.write(f"{len(full_I)}\n" + " ".join(map(str, full_I)) + "\n")
        tk_bank.bank_is(best_is_p, prefix, h10)

    # Filter & re-index cliques for kernel_nodes
    k_idx = {v: i for i, v in enumerate(kernel_nodes)}
    with open(f"{prefix}_cliques.bin", "rb") as f:
        _, nc = struct.unpack("<IQ", f.read(12))
        k_cliques = []
        seen_c = set()
        for _ in range(nc):
            (k,) = struct.unpack("<I", f.read(4))
            cq = struct.unpack(f"<{k}I", f.read(4 * k))
            proj = tuple(sorted(k_idx[v] for v in cq if v in k_idx))
            if len(proj) >= 2 and proj not in seen_c:
                seen_c.add(proj)
                k_cliques.append(proj)

    # Build kernel CSR edges & cliques flat arrays
    kn = len(kernel_nodes)
    k_off = np.zeros(kn + 1, dtype=np.int32)
    k_adj = []
    for i, u in enumerate(kernel_nodes):
        nbrs = sorted(k_idx[w] for w in adj[u])
        k_adj.extend(nbrs)
        k_off[i + 1] = len(k_adj)

    cq_off = np.zeros(len(k_cliques) + 1, dtype=np.int32)
    cq_flat = []
    for i, cq in enumerate(k_cliques):
        cq_flat.extend(cq)
        cq_off[i + 1] = len(cq_flat)

    np.savez(
        f"{WORK}/4c_kernel.npz",
        n_soft=np.int32(n_soft),
        kernel_nodes=np.array(kernel_nodes, dtype=np.int32),
        forced_IS=np.array(sorted(forced_IS), dtype=np.int32),
        warm_kernel_idx=np.array([k_idx[v] for v in warm_in_kernel], dtype=np.int32),
        k_off=k_off,
        k_adj=np.array(k_adj, dtype=np.int32),
        cq_off=cq_off,
        cq_flat=np.array(cq_flat, dtype=np.int32),
    )
    print(f"Saved kernel graph: kn={kn}, edges={len(k_adj)//2}, cliques={len(k_cliques)} -> 4c_kernel.npz ({time.time()-t0:.1f}s)", flush=True)


if __name__ == "__main__":
    main()
