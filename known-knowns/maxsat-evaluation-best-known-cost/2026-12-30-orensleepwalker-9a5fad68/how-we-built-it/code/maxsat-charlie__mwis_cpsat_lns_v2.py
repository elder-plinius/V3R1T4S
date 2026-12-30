#!/usr/bin/env python3
"""
Upgraded Kernel-Subgraph CP-SAT LNS Polish (v2) for Branch 5.1a.
Features:
  - IS-grown Free-Interior balls (grow S_in in IS, pull non-IS vertices with hits==tight)
  - Greedy Maximal Clique Cover -> AddAtMostOne LP strengthening
  - Incremental dirty-region sweep with escalating ball sizes (100 -> 160 -> 220 -> 280)
  - Reconstructs full WCNF .sol via mwis_solver_v2 --load-ksol + ac.verify_and_bank
"""
from collections import defaultdict, deque
import os
import random
import resource
import struct
import subprocess
import time
import uuid

from ortools.sat.python import cp_model

import anytime_common as ac

CHARLIE_DIR = ac.CHARLIE_DIR
MWIS_V2_BIN = os.path.join(CHARLIE_DIR, "mwis_solver_v2")


def load_kgraph(kg_path: str):
    with open(kg_path, "rb") as f:
        kn, fixed_w = struct.unpack("<qq", f.read(16))
        if kn == 0:
            return 0, fixed_w, [], [0], []
        cw = list(struct.unpack(f"<{kn}q", f.read(8 * kn)))
        k_off = list(struct.unpack(f"<{kn + 1}i", f.read(4 * (kn + 1))))
        ne = k_off[kn]
        k_edges = list(struct.unpack(f"<{ne}i", f.read(4 * ne))) if ne > 0 else []
    return kn, fixed_w, cw, k_off, k_edges


def load_ksol(ks_path: str, kn: int) -> bytearray:
    with open(ks_path, "rb") as f:
        (f_kn,) = struct.unpack("<i", f.read(4))
        assert f_kn == kn, f"ksol kn mismatch: {f_kn} != {kn}"
        data = bytearray(f.read(kn)) if kn > 0 else bytearray()
        assert len(data) == kn
        return data


def save_ksol(ks_path: str, kn: int, in_is: bytearray) -> None:
    tmp = ks_path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(struct.pack("<i", kn))
        if kn > 0:
            f.write(bytes(in_is))
    os.replace(tmp, ks_path)


def polish_kernel_lns_v2(
    rec: dict,
    total_soft_w: int,
    kprefix: str,
    best_ksol_path: str,
    secs: int,
    threads: int,
    seed: int,
    work_dir: str,
) -> dict:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    h, fam, bkc = rec["hash"], rec["family"], int(rec["best_known_cost"])
    kg_path = kprefix + ".kgraph"
    kn, fixed_w, cw, k_off, k_edges = load_kgraph(kg_path)
    in_is = load_ksol(best_ksol_path, kn)
    cur_kern_w = sum(cw[i] for i in range(kn) if in_is[i])
    start_cost = total_soft_w - (fixed_w + cur_kern_w)

    if kn == 0 or start_cost < bkc:
        return {
            "hash": h, "family": fam, "solver": f"mwis_lns_v2_{secs}s",
            "bkc": bkc, "cost": start_cost, "margin": start_cost - bkc,
            "status": "WIN" if start_cost < bkc else "NO_KERNEL",
            "secs": 0.0, "passes": 0, "improvements": 0, "banked": False,
        }

    # Precompute tight[v] = |N(v) \cap IS|
    tight = [0] * kn
    is_list = []
    is_pos = [-1] * kn
    for u in range(kn):
        if in_is[u]:
            is_pos[u] = len(is_list)
            is_list.append(u)
            for e in range(k_off[u], k_off[u + 1]):
                tight[k_edges[e]] += 1

    rng = random.Random(seed)
    t0 = time.time()
    deadline = t0 + secs

    ball_sizes = [100, 160, 220, 280]
    pass_idx = 0
    shuf_is = list(is_list)
    rng.shuffle(shuf_is)
    dirty_q = deque(shuf_is)
    in_dirty = bytearray(kn)
    for u in shuf_is:
        in_dirty[u] = 1

    improvements = 0
    iters = 0
    best_cost = start_cost
    visited_stamp = [0] * kn
    stamp = 0

    while time.time() < deadline - 1.5:
        if not dirty_q:
            pass_idx += 1
            shuf_is = list(is_list)
            rng.shuffle(shuf_is)
            dirty_q.extend(shuf_is)
            for u in shuf_is:
                in_dirty[u] = 1
            print(
                f"[{ac.now_s()}] [5.1a-LNS {h[:10]}] Advancing to pass={pass_idx} "
                f"(target_in={ball_sizes[min(pass_idx, len(ball_sizes) - 1)]}, cost={best_cost}, bkc={bkc})",
                flush=True,
            )

        root = dirty_q.popleft()
        in_dirty[root] = 0
        if not in_is[root]:
            continue

        iters += 1
        target_in = ball_sizes[min(pass_idx, len(ball_sizes) - 1)]

        # Grow S_in \subseteq IS via 2-hop bridges (prefer low-tight intermediate vertices)
        stamp += 1
        st = stamp
        visited_stamp[root] = st
        s_in = [root]
        bfs_q = deque([root])

        while bfs_q and len(s_in) < target_in:
            u = bfs_q.popleft()
            bridges = []
            for e in range(k_off[u], k_off[u + 1]):
                x = k_edges[e]
                if not in_is[x] and tight[x] <= 3:
                    bridges.append((tight[x], x))
            if len(bridges) > 24:
                rng.shuffle(bridges)
                bridges.sort(key=lambda z: z[0])
                bridges = bridges[:24]
            else:
                bridges.sort(key=lambda z: z[0])
            for _, x in bridges:
                for e2 in range(k_off[x], k_off[x + 1]):
                    w = k_edges[e2]
                    if in_is[w] and visited_stamp[w] != st:
                        visited_stamp[w] = st
                        s_in.append(w)
                        bfs_q.append(w)
                        if len(s_in) >= target_in:
                            break
                if len(s_in) >= target_in:
                    break

        # Pull in every non-IS neighbor whose ALL IS blockers lie inside S_in (hits == tight)
        hits = defaultdict(int)
        for u in s_in:
            for e in range(k_off[u], k_off[u + 1]):
                x = k_edges[e]
                if not in_is[x]:
                    hits[x] += 1

        free_non_is = [x for x, hcnt in hits.items() if hcnt == tight[x]]
        if not free_non_is:
            continue

        max_non_is = max(50, 650 - len(s_in))
        if len(free_non_is) > max_non_is:
            free_non_is.sort(key=lambda x: (-hits[x], k_off[x + 1] - k_off[x]))
            free_non_is = free_non_is[:max_non_is]

        free_b = s_in + free_non_is
        m = len(free_b)
        free_idx = {v: i for i, v in enumerate(free_b)}
        old_sub_w = sum(cw[v] for v in free_b if in_is[v])

        # Build induced adjacency & greedy maximal clique cover for AddAtMostOne
        adj_f = [set() for _ in range(m)]
        for i, v in enumerate(free_b):
            for e in range(k_off[v], k_off[v + 1]):
                j = free_idx.get(k_edges[e])
                if j is not None and j != i:
                    adj_f[i].add(j)

        uncov = [set(s) for s in adj_f]
        model = cp_model.CpModel()
        xs = [model.NewBoolVar(f"x{i}") for i in range(m)]
        for i, v in enumerate(free_b):
            model.AddHint(xs[i], int(in_is[v]))

        active_deg_nodes = [i for i in range(m) if uncov[i]]
        while active_deg_nodes:
            # Pick vertex with max uncovered degree
            i = max(active_deg_nodes, key=lambda idx: len(uncov[idx]))
            if not uncov[i]:
                break
            ui = uncov[i]
            j = max(ui, key=lambda idx: len(adj_f[idx] & ui))
            clique = [i, j]
            cands = adj_f[i] & adj_f[j]
            while cands:
                if len(cands) <= 12:
                    k = max(cands, key=lambda idx: len(adj_f[idx] & cands))
                else:
                    k = next(iter(cands))
                clique.append(k)
                cands &= adj_f[k]

            if len(clique) >= 3:
                model.AddAtMostOne([xs[k] for k in clique])
                for p in range(len(clique)):
                    ca = clique[p]
                    for q_idx in range(p + 1, len(clique)):
                        cb = clique[q_idx]
                        uncov[ca].discard(cb)
                        uncov[cb].discard(ca)
            else:
                ca, cb = clique[0], clique[1]
                model.AddBoolOr([xs[ca].Not(), xs[cb].Not()])
                uncov[ca].discard(cb)
                uncov[cb].discard(ca)
            active_deg_nodes = [idx for idx in active_deg_nodes if uncov[idx]]

        model.Maximize(sum(cw[v] * xs[i] for i, v in enumerate(free_b)))

        solver = cp_model.CpSolver()
        rem = max(0.5, deadline - time.time())
        solver.parameters.max_time_in_seconds = min(10.0, rem)
        solver.parameters.num_search_workers = threads
        solver.parameters.random_seed = seed + iters
        status = solver.Solve(model)
        if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            continue

        new_vals = [solver.Value(xs[i]) for i in range(m)]
        new_sub_w = sum(cw[v] for i, v in enumerate(free_b) if new_vals[i])
        if new_sub_w > old_sub_w:
            flipped = []
            for i, v in enumerate(free_b):
                nv = 1 if new_vals[i] else 0
                ov = 1 if in_is[v] else 0
                if nv == ov:
                    continue
                flipped.append(v)
                if ov == 1 and nv == 0:
                    in_is[v] = 0
                    p_idx = is_pos[v]
                    bk = is_list[-1]
                    is_list[p_idx] = bk
                    is_pos[bk] = p_idx
                    is_list.pop()
                    is_pos[v] = -1
                    for e in range(k_off[v], k_off[v + 1]):
                        tight[k_edges[e]] -= 1
                else:
                    in_is[v] = 1
                    is_pos[v] = len(is_list)
                    is_list.append(v)
                    for e in range(k_off[v], k_off[v + 1]):
                        tight[k_edges[e]] += 1

            # Verify tight invariant on newly added IS vertices
            for v in free_b:
                if in_is[v]:
                    assert tight[v] == 0, f"tight violation on {v}: {tight[v]}"

            cur_kern_w += (new_sub_w - old_sub_w)
            improvements += 1
            best_cost = total_soft_w - (fixed_w + cur_kern_w)
            save_ksol(best_ksol_path, kn, in_is)

            # Mark all IS vertices within 2 hops of flipped vertices dirty
            for v in flipped:
                if in_is[v] and not in_dirty[v]:
                    in_dirty[v] = 1
                    dirty_q.append(v)
                for e in range(k_off[v], k_off[v + 1]):
                    nb = k_edges[e]
                    for e2 in range(k_off[nb], k_off[nb + 1]):
                        w2 = k_edges[e2]
                        if in_is[w2] and not in_dirty[w2]:
                            in_dirty[w2] = 1
                            dirty_q.append(w2)

            print(
                f"[{ac.now_s()}] [5.1a-LNS {h[:10]}] pass={pass_idx} iter={iters} free={m}(Sin={len(s_in)}) "
                f"+{new_sub_w - old_sub_w} -> cost={best_cost} (bkc={bkc}, gap={best_cost - bkc:+d})",
                flush=True,
            )
            if best_cost < bkc:
                break

    dt_lns = time.time() - t0
    tag = f"{h[:10]}_b51a_lns_{os.getpid()}_{uuid.uuid4().hex[:6]}"
    out_sol = os.path.join(work_dir, f"{tag}.sol")
    try:
        cmd = f"ulimit -c 0 && xzcat '{rec['path']}' | '{MWIS_V2_BIN}' --load-ksol '{best_ksol_path}' --out '{out_sol}'"
        subprocess.run(["bash", "-c", cmd], capture_output=True, text=True, check=True)
        ver = ac.verify_and_bank(rec, out_sol, f"mwis_lns_v2_{secs}s", dt_lns)
        if ver is None:
            return {
                "hash": h, "family": fam, "solver": f"mwis_lns_v2_{secs}s",
                "bkc": bkc, "cost": None, "status": "INVALID", "secs": round(dt_lns, 2),
                "passes": pass_idx, "iters": iters, "improvements": improvements, "banked": False,
            }
        ver["status"] = "WIN" if ver["cost"] < bkc else ("TIE" if ver["cost"] == bkc else "FEAS")
        ver["passes"] = pass_idx
        ver["iters"] = iters
        ver["improvements"] = improvements
        ver["start_cost"] = start_cost
        return ver
    finally:
        if os.path.exists(out_sol):
            try:
                os.remove(out_sol)
            except OSError:
                pass
