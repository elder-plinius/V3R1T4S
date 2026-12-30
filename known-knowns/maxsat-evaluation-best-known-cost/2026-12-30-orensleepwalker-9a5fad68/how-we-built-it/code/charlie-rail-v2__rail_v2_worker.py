#!/usr/bin/env python3
"""3-Lever Railway MWIS Worker (isolated subprocess per row):
  Lever 1  (soft_vars <= 50k, i.e., f891f51339):
      Clique-compressed LP relaxation (HiGHS, 1t, 60s) -> LP lower bound + fractional hotspots
      Full clique-compressed HiGHS MILP (5t, 360s, warm-started from incumbent)
  Lever 3a (all rows):
      Load diverse existing basins (Dec 23 WIN_*, panel out_*_s*.sol*) + generate 4 perturbed
      diverse basins (15% corridor ruin + weight-jittered ±15% greedy repack + 45s rail_rev_ils polish).
      For each distinct basin B:
        (i)  Exact Bipartite Crossover on A Δ B via HiGHS LP (<0.5s, 100% integral!)
        (ii) Exact Hybrid Polish on (comp(A Δ B) U unblocked_adj(A ∩ B)) via clique-compressed CP-SAT
  Lever 2  (all rows):
      100%-Unblocked Selected-Cluster Corridor LNS (5 parallel halo-disjoint workers):
        Grow connected cluster S ⊂ I (K in [60, 220]) along low-tight_cnt (<=3) 2-hop bridges;
        free S plus ALL unselected C with cnt_in_S[v] == tight_cnt[v] (100% unblocked!).
        Solve clique-compressed CP-SAT on S U C (cap 900 nodes).
"""
import argparse
import concurrent.futures
import glob
import heapq
import json
import lzma
import os
import random
import resource
import shutil
import subprocess
import sys
import time
from collections import deque

import numpy as np
from ortools.sat.python import cp_model

WS = "WORKSPACE"
PY = f"{WS}/.venv-research/bin/python"
HIGHS_HELPER = f"{os.path.dirname(os.path.abspath(__file__))}/highs_helper.py"
sys.path.insert(0, f"{WS}/scans/2026-12-27-charlie-d1-rail3/tools")
import rail_graph as rg

REV_ILS = f"{WS}/scans/2026-12-23-charlie-p1-panelback/tools/rail_rev_ils"
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def make_preexec(mem_mb=3000):
    def _pre():
        try:
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
            lim = int(mem_mb) * 1024 * 1024
            resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
        except Exception:
            pass
    return _pre


def write_sol_atomic(out_sol, full_vals, nv):
    tmp = out_sol + ".tmp"
    with open(tmp, "w") as fo:
        fo.write(" ".join(str(v if full_vals[v] else -v) for v in range(1, nv + 1)) + "\n")
    os.replace(tmp, out_sol)


def write_v_sol(path, full_vals, nv):
    with open(path, "w") as fo:
        fo.write("v " + " ".join(str(v if full_vals[v] else -v) for v in range(1, nv + 1)) + "\n")


def load_soft_set(path, graph, soft_set):
    nv = graph["nv"]
    raw = bytearray(nv + 1)
    op = lzma.open if path.endswith(".xz") else open
    with op(path, "rt", errors="ignore") as fi:
        for tok in fi.read().split():
            if tok == "v":
                continue
            try:
                lit = int(tok)
            except ValueError:
                continue
            if 1 <= abs(lit) <= nv:
                raw[abs(lit)] = 1 if lit > 0 else 0
    in_I = bytearray(nv + 1)
    for v in soft_set:
        if raw[v]:
            in_I[v] = 1
    return in_I


def check_feasibility(in_I, graph):
    adj = graph["adj"]
    for u in graph["soft_vars"]:
        if in_I[u]:
            for v in adj[u]:
                if in_I[v]:
                    return False
    return True


def build_tight_arrays(in_I, graph):
    nv = graph["nv"]
    adj = graph["adj"]
    wt = graph["wt"]
    tight_cnt = [0] * (nv + 1)
    nbw = [0] * (nv + 1)
    for u in graph["soft_vars"]:
        if in_I[u]:
            wu = wt[u]
            for v in adj[u]:
                tight_cnt[v] += 1
                nbw[v] += wu
    return tight_cnt, nbw


def update_arrays_apply(in_I, sol_nodes, sol_vals, graph, tight_cnt, nbw):
    adj = graph["adj"]
    wt = graph["wt"]
    for u, nv_bit in zip(sol_nodes, sol_vals):
        old_bit = in_I[u]
        if old_bit != nv_bit:
            in_I[u] = nv_bit
            wu = wt[u]
            if nv_bit:
                for v in adj[u]:
                    tight_cnt[v] += 1
                    nbw[v] += wu
            else:
                for v in adj[u]:
                    tight_cnt[v] -= 1
                    nbw[v] -= wu


def save_incumbent(in_I, graph, out_sol):
    full = rg.reconstruct_full_assignment(in_I, graph)
    write_sol_atomic(out_sol, full, graph["nv"])


def build_csr(row_inds, col_inds, vals, n_rows):
    order = np.argsort(row_inds, kind="mergesort")
    r_arr = np.asarray(row_inds, dtype=np.int32)[order]
    c_arr = np.asarray(col_inds, dtype=np.int32)[order]
    v_arr = np.asarray(vals, dtype=np.float64)[order]
    starts = np.zeros(n_rows + 1, dtype=np.int32)
    counts = np.bincount(r_arr, minlength=n_rows)
    np.cumsum(counts, out=starts[1:])
    return starts[:-1], c_arr, v_arr


# ---------------- LEVER 1: Clique-Compressed LP + HiGHS MILP (isolated subprocess) ----------------
def run_lever1_highs(graph, in_I, total_w, workers, milp_secs, out_sol, highs_log, work_dir):
    t0 = time.time()
    soft_vars = graph["soft_vars"]
    wt = graph["wt"]
    adj = graph["adj"]
    k = len(soft_vars)
    id_of = {v: i for i, v in enumerate(soft_vars)}

    local_adj = [[] for _ in range(k)]
    for i, u in enumerate(soft_vars):
        for v in adj[u]:
            j = id_of.get(v)
            if j is not None:
                local_adj[i].append(j)
    cliques, pair_edges = rg.greedy_clique_cover(local_adj)
    n_orig_edges = sum(len(a) for a in local_adj) // 2
    print(f"L1_CLIQUE k={k} orig_edges={n_orig_edges:,} -> cliques={len(cliques):,} + pairs={len(pair_edges):,} dt={time.time()-t0:.1f}s", flush=True)

    c_obj = np.array([-float(wt[u]) for u in soft_vars], dtype=np.float64)
    row_inds, col_inds, vals = [], [], []
    r_idx = 0
    for cl in cliques:
        for i in cl:
            row_inds.append(r_idx); col_inds.append(i); vals.append(1.0)
        r_idx += 1
    for i, j in pair_edges:
        row_inds.append(r_idx); col_inds.append(i); vals.append(1.0)
        row_inds.append(r_idx); col_inds.append(j); vals.append(1.0)
        r_idx += 1
    init_bits = np.array([float(in_I[u]) for u in soft_vars], dtype=np.float64)

    in_npz = f"{work_dir}/l1_in.npz"
    out_json = f"{work_dir}/l1_out.json"
    out_bits = f"{work_dir}/l1_bits.npy"
    np.savez(
        in_npz,
        k=np.int64(k),
        total_w=np.int64(total_w),
        n_rows=np.int64(r_idx),
        c_obj=c_obj,
        row_inds=np.asarray(row_inds, dtype=np.int32),
        col_inds=np.asarray(col_inds, dtype=np.int32),
        vals=np.asarray(vals, dtype=np.float64),
        init_bits=init_bits,
    )
    try:
        pr = subprocess.run(
            [PY, "-u", HIGHS_HELPER, "lever1", in_npz, out_json, out_bits, str(workers), str(milp_secs), highs_log],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
            timeout=int(milp_secs) + 180, preexec_fn=make_preexec(7168),
        )
        if pr.stdout:
            print(pr.stdout.strip(), flush=True)
        if pr.returncode != 0:
            raise RuntimeError(f"highs_helper lever1 rc={pr.returncode}: {pr.stderr.strip()[:300]}")
        res = json.load(open(out_json))
        hotspots = {soft_vars[i] for i in res.pop("hot_idx", [])}
        cur_w = sum(wt[u] for u in soft_vars if in_I[u])
        drops = 0
        if res.get("wrote") and os.path.exists(out_bits):
            bits = np.load(out_bits)
            new_I = bytearray(graph["nv"] + 1)
            nw = 0
            for i, u in enumerate(soft_vars):
                if bits[i]:
                    new_I[u] = 1
                    nw += wt[u]
            if nw > cur_w and check_feasibility(new_I, graph):
                in_I[:] = new_I
                cur_w = nw
                save_incumbent(in_I, graph, out_sol)
                drops = 1
                print(f"L1_MILP_DROP cost={total_w - cur_w} (status={res['milp_status']})", flush=True)
        res["drops"] = drops
        return res, hotspots
    finally:
        for fp in (in_npz, out_json, out_bits):
            if os.path.exists(fp):
                os.remove(fp)


# ---------------- LEVER 3a: Exact Bipartite + Hybrid Corridor Crossover ----------------
def exact_bipartite_crossover(in_A, in_B, graph, work_dir):
    """Exact MWIS on A Δ B via isolated HiGHS LP subprocess (100% integral on bipartite graphs)."""
    adj = graph["adj"]
    wt = graph["wt"]
    soft_vars = graph["soft_vars"]
    A_minus_B = [u for u in soft_vars if in_A[u] and not in_B[u]]
    B_minus_A = [u for u in soft_vars if in_B[u] and not in_A[u]]
    if not A_minus_B or not B_minus_A:
        return 0, [], []
    diff = A_minus_B + B_minus_A
    k = len(diff)
    id_of = {u: i for i, u in enumerate(diff)}
    b_set = set(B_minus_A)
    row_inds, col_inds, vals = [], [], []
    r_idx = 0
    for u in A_minus_B:
        iu = id_of[u]
        for v in adj[u]:
            if v in b_set:
                row_inds.append(r_idx); col_inds.append(iu); vals.append(1.0)
                row_inds.append(r_idx); col_inds.append(id_of[v]); vals.append(1.0)
                r_idx += 1
    if r_idx == 0:
        return sum(wt[u] for u in B_minus_A), B_minus_A, [1] * len(B_minus_A)

    c_obj = np.array([-float(wt[u]) for u in diff], dtype=np.float64)
    in_npz = f"{work_dir}/bip_in.npz"
    out_json = f"{work_dir}/bip_out.json"
    out_bits = f"{work_dir}/bip_bits.npy"
    np.savez(
        in_npz,
        k=np.int64(k),
        n_rows=np.int64(r_idx),
        c_obj=c_obj,
        row_inds=np.asarray(row_inds, dtype=np.int32),
        col_inds=np.asarray(col_inds, dtype=np.int32),
        vals=np.asarray(vals, dtype=np.float64),
    )
    try:
        pr = subprocess.run(
            [PY, "-u", HIGHS_HELPER, "bipartite", in_npz, out_json, out_bits],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
            timeout=60, preexec_fn=make_preexec(3072),
        )
        if pr.returncode != 0 or not os.path.exists(out_json):
            return 0, [], []
        res = json.load(open(out_json))
        if not res.get("ok") or not os.path.exists(out_bits):
            return 0, [], []
        bits = np.load(out_bits)
        old_w = sum(wt[u] for u in A_minus_B)
        new_w = 0
        new_bits = [0] * k
        for i, u in enumerate(diff):
            if bits[i]:
                new_bits[i] = 1
                new_w += wt[u]
        if new_w <= old_w:
            return 0, [], []
        sel_diff = {diff[i] for i in range(k) if new_bits[i]}
        for u in A_minus_B:
            if u in sel_diff:
                for v in adj[u]:
                    if v in sel_diff:
                        return 0, [], []
        return new_w - old_w, diff, new_bits
    finally:
        for fp in (in_npz, out_json, out_bits):
            if os.path.exists(fp):
                os.remove(fp)


def hybrid_component_polish(in_A, in_B, graph, tight_cnt):
    """For each connected component of A Δ B, add up to 400 unblocked unselected neighbors and solve CP-SAT."""
    adj = graph["adj"]
    wt = graph["wt"]
    soft_vars = graph["soft_vars"]
    diff_set = {u for u in soft_vars if in_A[u] != in_B[u]}
    if not diff_set:
        return 0, []
    visited = set()
    comps = []
    for s in diff_set:
        if s in visited:
            continue
        comp = []
        q = deque([s]); visited.add(s)
        while q:
            u = q.popleft()
            comp.append(u)
            for v in adj[u]:
                if v in diff_set and v not in visited:
                    visited.add(v); q.append(v)
        comps.append(comp)

    total_gain = 0
    updates = []
    # Sort largest interesting components first, cap total time
    comps.sort(key=len, reverse=True)
    t_h = time.time()
    for comp in comps[:25]:
        if time.time() - t_h > 120.0:
            break
        if len(comp) < 2 or len(comp) > 1100:
            continue
        a_in_comp = {u for u in comp if in_A[u]}
        if not a_in_comp:
            continue
        # Find unselected candidates adjacent to comp whose ONLY selected neighbors are in a_in_comp
        extra = set()
        for u in a_in_comp:
            for v in adj[u]:
                if not in_A[v] and v not in diff_set and len(extra) < 400:
                    if all((w in a_in_comp) for w in adj[v] if in_A[w]):
                        extra.add(v)
        nodes = comp + list(extra)
        if len(nodes) > 1500:
            continue
        id_of = {u: i for i, u in enumerate(nodes)}
        k = len(nodes)
        local_adj = [[] for _ in range(k)]
        blocked = [False] * k
        for i, u in enumerate(nodes):
            for v in adj[u]:
                j = id_of.get(v)
                if j is not None:
                    local_adj[i].append(j)
                elif in_A[v]:
                    blocked[i] = True
        cliques, pair_edges = rg.greedy_clique_cover(local_adj)
        m = cp_model.CpModel()
        x = [m.new_bool_var("") for _ in range(k)]
        for i, u in enumerate(nodes):
            if blocked[i]:
                m.add(x[i] == 0)
            m.add_hint(x[i], int(in_A[u]))
        for cl in cliques:
            m.add_at_most_one([x[i] for i in cl])
        for i, j in pair_edges:
            m.add_bool_or([~x[i], ~x[j]])
        bwt = [wt[u] for u in nodes]
        cur_bw = sum(bwt[i] * int(in_A[nodes[i]]) for i in range(k))
        m.maximize(cp_model.LinearExpr.weighted_sum(x, bwt))
        sv = cp_model.CpSolver()
        sv.parameters.num_workers = 1
        sv.parameters.max_time_in_seconds = 12.0
        st = sv.solve(m)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            sol = [1 if sv.value(x[i]) else 0 for i in range(k)]
            nw = sum(bwt[i] * sol[i] for i in range(k))
            if nw > cur_bw:
                gain = nw - cur_bw
                total_gain += gain
                updates.append((nodes, sol, gain))
    return total_gain, updates


def make_perturbed_basin(in_I, graph, inst_xz, work_dir, p_idx, seed, soft_set):
    """Ruin 15% of selected vertices in 20 random corridors, greedily repack with ±15% weight jitter, polish 45s via rail_rev_ils."""
    rng = random.Random(seed + p_idx * 997)
    adj = graph["adj"]
    wt = graph["wt"]
    soft_vars = graph["soft_vars"]
    nv = graph["nv"]
    sel = [u for u in soft_vars if in_I[u]]
    if not sel:
        return None
    target_ruin = max(10, int(0.15 * len(sel)))
    ruined_S = set()
    for _ in range(40):
        if len(ruined_S) >= target_ruin:
            break
        s0 = rng.choice(sel)
        q = deque([s0])
        seen = {s0}
        cap = max(10, target_ruin // 15)
        cnt = 0
        while q and cnt < cap and len(ruined_S) < target_ruin:
            u = q.popleft()
            if in_I[u] and u not in ruined_S:
                ruined_S.add(u)
                cnt += 1
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    q.append(v)

    B = bytearray(in_I)
    for u in ruined_S:
        B[u] = 0
    # Compute blocked counts outside B
    blk = bytearray(nv + 1)
    for u in soft_vars:
        if B[u]:
            for v in adj[u]:
                blk[v] = 1
    cands = [u for u in soft_vars if not B[u] and not blk[u]]
    # Greedy repack with ±15% weight jitter
    cands.sort(key=lambda u: wt[u] * rng.uniform(0.85, 1.15), reverse=True)
    for u in cands:
        if not blk[u]:
            B[u] = 1
            for v in adj[u]:
                blk[v] = 1

    in_v = f"{work_dir}/pert_{p_idx}_in.sol"
    out_v = f"{work_dir}/pert_{p_idx}_out.sol"
    try:
        full = rg.reconstruct_full_assignment(B, graph)
        write_v_sol(in_v, full, nv)
        p = subprocess.run(
            [REV_ILS, inst_xz, in_v, "45", str(7700 + p_idx), out_v],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
            timeout=90, preexec_fn=make_preexec(3000),
        )
        if os.path.exists(out_v) and os.path.getsize(out_v) > 0:
            Bp = load_soft_set(out_v, graph, soft_set)
            if check_feasibility(Bp, graph):
                return Bp
    except Exception as e:
        print(f"PERT_{p_idx}_ERR {e}", flush=True)
    finally:
        for fp in (in_v, out_v):
            if os.path.exists(fp):
                os.remove(fp)
    return None


def run_lever3_crossover(h10, full_hash, inst_xz, graph, in_I, total_w, work_dir, out_sol, seed):
    soft_vars = graph["soft_vars"]
    soft_set = set(soft_vars)
    wt = graph["wt"]
    cur_w = sum(wt[u] for u in soft_vars if in_I[u])
    drops = 0

    basin_paths = []
    for pat in [
        f"{WS}/scans/2026-12-23-charlie-p1-panelback/wins/WIN_railway-timetabling_{h10}_*.sol.xz",
        f"{WS}/runs/2026-12-22-2006-maxsat-railway5/panel/work-novelty/out_{full_hash}_s*.sol",
        f"{WS}/runs/2026-12-22-2006-maxsat-railway5/panel/work-novelty/out_{full_hash}_s*.sol.xz",
    ]:
        for p in sorted(glob.glob(pat)):
            # Skip duplicate .sol when .sol.xz is already handled or vice versa
            if p.endswith(".sol.xz") and p[:-3] in basin_paths:
                continue
            basin_paths.append(p)

    basins = []
    for p in basin_paths:
        try:
            B = load_soft_set(p, graph, soft_set)
            if check_feasibility(B, graph):
                basins.append((os.path.basename(p), B))
        except Exception as e:
            print(f"BASIN_SKIP {p}: {e}", flush=True)

    # Generate 4 perturbed diverse basins sequentially (1 core each, fast 45s polish)
    for p_idx in range(4):
        Bp = make_perturbed_basin(in_I, graph, inst_xz, work_dir, p_idx, seed, soft_set)
        if Bp is not None:
            basins.append((f"perturbed_{p_idx}", Bp))

    print(f"L3_BASINS count={len(basins)}", flush=True)
    tight_cnt, nbw = build_tight_arrays(in_I, graph)
    for name, B in basins:
        hd = sum(1 for u in soft_vars if in_I[u] != B[u])
        bw = sum(wt[u] for u in soft_vars if B[u])
        bcost = total_w - bw
        if hd == 0:
            print(f"L3_BASIN {name}: cost={bcost} hamming=0 (same)", flush=True)
            continue
        gain, diff, new_bits = exact_bipartite_crossover(in_I, B, graph, work_dir)
        if gain > 0:
            update_arrays_apply(in_I, diff, new_bits, graph, tight_cnt, nbw)
            cur_w += gain
            drops += 1
            save_incumbent(in_I, graph, out_sol)
            print(f"L3_BIPARTITE_DROP basin={name} bcost={bcost} hamming={hd} gain={gain} new_cost={total_w - cur_w}", flush=True)
        else:
            print(f"L3_BASIN {name}: cost={bcost} hamming={hd} bip_gain=0", flush=True)
        # Exact hybrid component polish
        h_gain, updates = hybrid_component_polish(in_I, B, graph, tight_cnt)
        if h_gain > 0:
            for nodes, sol, g_c in updates:
                # Re-verify no conflicts with current in_I outside nodes
                ok = True
                nset = set(nodes)
                for i, u in enumerate(nodes):
                    if sol[i]:
                        for v in graph["adj"][u]:
                            if v not in nset and in_I[v]:
                                ok = False; break
                    if not ok: break
                if ok:
                    old_bw = sum(wt[u] for u in nodes if in_I[u])
                    new_bw = sum(wt[nodes[i]] for i in range(len(nodes)) if sol[i])
                    if new_bw > old_bw:
                        update_arrays_apply(in_I, nodes, sol, graph, tight_cnt, nbw)
                        cur_w += (new_bw - old_bw)
                        drops += 1
                        save_incumbent(in_I, graph, out_sol)
                        print(f"L3_HYBRID_DROP basin={name} gain={new_bw-old_bw} new_cost={total_w - cur_w}", flush=True)
    return {"n_basins": len(basins), "drops": drops, "cost": total_w - cur_w}


# ---------------- LEVER 2: 100%-Unblocked Selected-Cluster Corridor LNS ----------------
def solve_unblocked_cluster(args):
    nodes, ball_wt, local_adj, init_vals, t_lim = args
    k = len(nodes)
    cur_w = sum(ball_wt[i] * init_vals[i] for i in range(k))
    cliques, pair_edges = rg.greedy_clique_cover(local_adj)

    m = cp_model.CpModel()
    x = [m.new_bool_var("") for _ in range(k)]
    for i in range(k):
        m.add_hint(x[i], init_vals[i])
    for cl in cliques:
        m.add_at_most_one([x[i] for i in cl])
    for i, j in pair_edges:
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
            return nodes, sol, cur_w, nw, sv.status_name(st)
    return None


def grow_unblocked_cluster(s0, target_K, max_nodes, in_I, adj, tight_cnt, used_halo, rng):
    """Grow connected selected cluster S ⊂ I via low-tight_cnt (<=3) 2-hop bridges;
    collect C = {v not in I : cnt_in_S[v] == tight_cnt[v]} (100% unblocked!).
    """
    if not in_I[s0] or s0 in used_halo:
        return None, None
    S = {s0}
    cnt_in_S = {}
    C = set()
    for v in adj[s0]:
        if not in_I[v]:
            if v in used_halo:
                return None, None
            c = cnt_in_S.get(v, 0) + 1
            cnt_in_S[v] = c
            if c == tight_cnt[v]:
                C.add(v)

    # Priority queue of 2-hop selected candidates: (bridge_tight_cnt, tie_break, w)
    pq = []
    seen_w = {s0}

    def push_from(u):
        for v in adj[u]:
            if not in_I[v] and tight_cnt[v] <= 4:
                tv = tight_cnt[v]
                for w in adj[v]:
                    if in_I[w] and w not in seen_w and w not in used_halo:
                        seen_w.add(w)
                        heapq.heappush(pq, (tv, rng.random(), w))

    push_from(s0)
    while pq and len(S) < target_K and (len(S) + len(C)) < max_nodes:
        _, _, w = heapq.heappop(pq)
        if w in used_halo or w in S:
            continue
        # Tentatively inspect w's neighbors to verify halo safety & node cap
        bad = False
        new_C = []
        for v in adj[w]:
            if not in_I[v]:
                if v in used_halo:
                    bad = True; break
                nc = cnt_in_S.get(v, 0) + 1
                if nc == tight_cnt[v]:
                    new_C.append(v)
        if bad:
            continue
        if len(S) + 1 + len(C) + len(new_C) > max_nodes:
            continue
        S.add(w)
        for v in adj[w]:
            if not in_I[v]:
                c = cnt_in_S.get(v, 0) + 1
                cnt_in_S[v] = c
                if c == tight_cnt[v]:
                    C.add(v)
        push_from(w)

    if len(S) < 5 or len(C) < 5:
        return None, None
    return list(S), list(C)


def run_lever2_unblocked_lns(graph, in_I, total_w, budget, workers, out_sol, seed, hotspots=None):
    adj = graph["adj"]
    wt = graph["wt"]
    soft_vars = graph["soft_vars"]
    tight_cnt, nbw = build_tight_arrays(in_I, graph)
    cur_w = sum(wt[u] for u in soft_vars if in_I[u])
    rng = random.Random(seed + 4242)
    hot_list = [u for u in (hotspots or ()) if in_I[u]]

    t0 = time.time()
    batch = 0
    stagnant = 0
    drops = 0
    sum_S = sum_C = n_clusters = 0

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        while (time.time() - t0) < budget:
            sel_all = [u for u in soft_vars if in_I[u]]
            if not sel_all:
                break
            starts = []
            if hot_list and batch % 3 == 0:
                starts = rng.sample(hot_list, k=min(80, len(hot_list)))
            elif batch % 2 == 0:
                # Bias toward selected neighbors of near-profitable unselected vertices (nbw[v] - wt[v] small)
                sample = rng.sample(soft_vars, k=min(5000, len(soft_vars)))
                unsel = [v for v in sample if not in_I[v]]
                unsel.sort(key=lambda v: nbw[v] - wt[v])
                seen_s = set()
                for v in unsel[:150]:
                    for u in adj[v]:
                        if in_I[u] and u not in seen_s:
                            seen_s.add(u); starts.append(u)
                rng.shuffle(starts)
            else:
                starts = rng.sample(sel_all, k=min(120, len(sel_all)))

            target_K = min(220, 60 + stagnant * 15)
            max_nodes = min(900, 450 + stagnant * 40)
            used_halo = set()
            tasks = []

            for s0 in starts:
                if len(tasks) >= workers:
                    break
                if s0 in used_halo:
                    continue
                S, C = grow_unblocked_cluster(s0, target_K, max_nodes, in_I, adj, tight_cnt, used_halo, rng)
                if S is None:
                    continue
                nodes = S + C
                nset = set(nodes)
                # Strict halo-disjointness check across parallel workers
                conflict = False
                halo = set(nset)
                for u in nset:
                    for v in adj[u]:
                        if v in used_halo:
                            conflict = True; break
                        halo.add(v)
                    if conflict:
                        break
                if conflict:
                    continue
                used_halo.update(halo)

                id_of = {u: i for i, u in enumerate(nodes)}
                k = len(nodes)
                local_adj = [[] for _ in range(k)]
                ball_wt = [wt[u] for u in nodes]
                init_vals = [int(in_I[u]) for u in nodes]
                for i, u in enumerate(nodes):
                    for v in adj[u]:
                        j = id_of.get(v)
                        if j is not None:
                            local_adj[i].append(j)
                t_lim = min(18.0, max(5.0, budget - (time.time() - t0)))
                tasks.append((nodes, ball_wt, local_adj, init_vals, t_lim))
                sum_S += len(S)
                sum_C += len(C)
                n_clusters += 1

            if not tasks:
                stagnant += 1
                batch += 1
                continue

            b_drops = 0
            for res in ex.map(solve_unblocked_cluster, tasks):
                if res is None:
                    continue
                nodes, sol, old_bw, new_bw, st_name = res
                # Verify disjointness from any other update (already halo-disjoint!)
                update_arrays_apply(in_I, nodes, sol, graph, tight_cnt, nbw)
                cur_w += (new_bw - old_bw)
                drops += 1
                b_drops += 1
                save_incumbent(in_I, graph, out_sol)
                print(f"L2_DROP batch={batch} gain={new_bw-old_bw} new_cost={total_w-cur_w} k={len(nodes)} st={st_name} dt={time.time()-t0:.1f}s", flush=True)
            if b_drops:
                stagnant = 0
            else:
                stagnant += 1
            batch += 1
            if batch % 25 == 0:
                avg_s = sum_S / max(1, n_clusters)
                avg_c = sum_C / max(1, n_clusters)
                print(f"L2_PROG batch={batch} clusters={n_clusters} avg_|S|={avg_s:.1f} avg_|C|={avg_c:.1f} drops={drops} cost={total_w-cur_w} dt={time.time()-t0:.1f}s", flush=True)

    avg_s = sum_S / max(1, n_clusters)
    avg_c = sum_C / max(1, n_clusters)
    print(f"L2_DONE batches={batch} clusters={n_clusters} avg_|S|={avg_s:.1f} avg_|C|={avg_c:.1f} unblocked_pct=100.0 drops={drops} cost={total_w-cur_w} dt={time.time()-t0:.1f}s", flush=True)
    return {"batches": batch, "clusters": n_clusters, "avg_S": round(avg_s, 1), "avg_C": round(avg_c, 1), "drops": drops, "cost": total_w - cur_w}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("h10")
    ap.add_argument("full_hash")
    ap.add_argument("inst_xz")
    ap.add_argument("seed_sol")
    ap.add_argument("out_sol")
    ap.add_argument("work_dir")
    ap.add_argument("meta_json")
    ap.add_argument("--l2-budget", type=float, default=1000.0)
    ap.add_argument("--l1-milp-secs", type=float, default=360.0)
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--seed", type=int, default=20261227)
    ap.add_argument("--highs-log", default="")
    args = ap.parse_args()

    t0 = time.time()
    graph = rg.load_railway_mwis(args.inst_xz)
    soft_vars = graph["soft_vars"]
    soft_set = set(soft_vars)
    wt = graph["wt"]
    total_w = sum(wt[v] for v in range(1, graph["nv"] + 1) if wt[v] > 0)
    in_I = load_soft_set(args.seed_sol, graph, soft_set)
    assert check_feasibility(in_I, graph), "Seed infeasible in projected MWIS graph!"
    seed_cost = total_w - sum(wt[u] for u in soft_vars if in_I[u])
    print(f"LOAD h10={args.h10} nv={graph['nv']} soft={len(soft_vars)} has_imp={graph['has_imp']} total_w={total_w} seed_cost={seed_cost} dt={time.time()-t0:.1f}s", flush=True)

    meta = {"h10": args.h10, "seed_cost": seed_cost, "l1": None, "l3": None, "l2": None}
    hotspots = set()

    if len(soft_vars) <= 50_000 and args.l1_milp_secs > 0:
        hlog = args.highs_log or f"{args.work_dir}/{args.h10}_highs.log"
        l1_res, hotspots = run_lever1_highs(graph, in_I, total_w, args.workers, args.l1_milp_secs, args.out_sol, hlog, args.work_dir)
        meta["l1"] = l1_res
        if l1_res["milp_is_opt"]:
            meta["final_cost"] = total_w - sum(wt[u] for u in soft_vars if in_I[u])
            with open(args.meta_json, "w") as f:
                json.dump(meta, f, indent=2)
            print(f"DONE_OPT h10={args.h10} cost={meta['final_cost']} dt={time.time()-t0:.1f}s", flush=True)
            return

    meta["l3"] = run_lever3_crossover(args.h10, args.full_hash, args.inst_xz, graph, in_I, total_w, args.work_dir, args.out_sol, args.seed)
    meta["l2"] = run_lever2_unblocked_lns(graph, in_I, total_w, args.l2_budget, args.workers, args.out_sol, args.seed, hotspots=hotspots)
    meta["final_cost"] = total_w - sum(wt[u] for u in soft_vars if in_I[u])
    with open(args.meta_json, "w") as f:
        json.dump(meta, f, indent=2)
    print(f"DONE h10={args.h10} final_cost={meta['final_cost']} seed_cost={seed_cost} total_dt={time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
