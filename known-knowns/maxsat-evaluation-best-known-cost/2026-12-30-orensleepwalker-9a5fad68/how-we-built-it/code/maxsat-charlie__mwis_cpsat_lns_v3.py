#!/usr/bin/env python3
"""
Branch 5.1b Kernel-Subgraph CP-SAT LNS v3:
  - Unclipped free-interior frontier on Pass 1+ (ball_sizes = [120, 200, 280, 360], max_non_is = 1400)
  - Optional 5% localized destroy-and-repair perturbation before LNS for diversified basins
  - Separate in_ksol_path / out_ksol_path so parallel trajectories never race
  - Greedy Maximal Clique Cover -> AddAtMostOne, verified via mwis_solver_v2 --load-ksol
"""
from collections import defaultdict, deque
import math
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
    tmp = ks_path + f".tmp.{os.getpid()}"
    with open(tmp, "wb") as f:
        f.write(struct.pack("<i", kn))
        if kn > 0:
            f.write(bytes(in_is))
    os.replace(tmp, ks_path)


def polish_kernel_lns_v3(
    rec: dict,
    total_soft_w: int,
    kprefix: str,
    in_ksol_path: str,
    out_ksol_path: str,
    secs: int,
    threads: int,
    seed: int,
    work_dir: str,
    perturb_pct: float = 0.0,
) -> dict:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    h, fam, bkc = rec["hash"], rec["family"], int(rec["best_known_cost"])
    kg_path = kprefix + ".kgraph"
    kn, fixed_w, cw, k_off, k_edges = load_kgraph(kg_path)
    in_is = load_ksol(in_ksol_path, kn)

    tight = [0] * kn
    is_list = []
    is_pos = [-1] * kn
    cur_kern_w = 0
    for u in range(kn):
        if in_is[u]:
            cur_kern_w += cw[u]
            is_pos[u] = len(is_list)
            is_list.append(u)
            for e in range(k_off[u], k_off[u + 1]):
                tight[k_edges[e]] += 1

    start_cost = total_soft_w - (fixed_w + cur_kern_w)
    if kn == 0 or start_cost < bkc:
        save_ksol(out_ksol_path, kn, in_is)
        return {
            "hash": h, "family": fam, "solver": f"mwis_lns_v3_{secs}s_s{seed}",
            "bkc": bkc, "cost": start_cost, "margin": start_cost - bkc,
            "status": "WIN" if start_cost < bkc else "NO_KERNEL",
            "secs": 0.0, "passes": 0, "iters": 0, "improvements": 0, "banked": False,
        }

    rng = random.Random(seed)
    t0 = time.time()
    deadline = t0 + secs

    def add_v(v: int) -> None:
        nonlocal cur_kern_w
        assert in_is[v] == 0 and tight[v] == 0
        in_is[v] = 1
        cur_kern_w += cw[v]
        is_pos[v] = len(is_list)
        is_list.append(v)
        for e in range(k_off[v], k_off[v + 1]):
            tight[k_edges[e]] += 1

    def rem_v(v: int, freed: set[int] | None = None) -> None:
        nonlocal cur_kern_w
        assert in_is[v] == 1
        in_is[v] = 0
        cur_kern_w -= cw[v]
        p_idx = is_pos[v]
        bk = is_list[-1]
        is_list[p_idx] = bk
        is_pos[bk] = p_idx
        is_list.pop()
        is_pos[v] = -1
        for e in range(k_off[v], k_off[v + 1]):
            nb = k_edges[e]
            tight[nb] -= 1
            if freed is not None and tight[nb] == 0 and in_is[nb] == 0:
                freed.add(nb)

    if perturb_pct > 0.0:
        n_clusters = max(1, math.ceil(perturb_pct * len(is_list) / 10.0))
        freed_cands = set()
        for _ in range(n_clusters):
            # Pick random non-IS anchor
            anchor = -1
            for _t in range(20):
                c = rng.randrange(kn)
                if in_is[c] == 0:
                    anchor = c
                    break
            if anchor < 0:
                continue
            evict = [k_edges[e] for e in range(k_off[anchor], k_off[anchor + 1]) if in_is[k_edges[e]]]
            d2 = []
            for u in evict:
                for e2 in range(k_off[u], k_off[u + 1]):
                    z = k_edges[e2]
                    if z != anchor and in_is[z] == 0:
                        d2.append(z)
                rem_v(u, freed_cands)
            if in_is[anchor] == 0 and tight[anchor] == 0:
                add_v(anchor)
            extra = rng.randint(0, 2)
            if extra > 0 and d2:
                rng.shuffle(d2)
                added = 0
                anchor_nbs = {k_edges[e] for e in range(k_off[anchor], k_off[anchor + 1])}
                for z in d2:
                    if added >= extra:
                        break
                    if in_is[z] or z in anchor_nbs:
                        continue
                    ev2 = [k_edges[e] for e in range(k_off[z], k_off[z + 1]) if in_is[k_edges[e]]]
                    for u in ev2:
                        rem_v(u, freed_cands)
                    if in_is[z] == 0 and tight[z] == 0:
                        add_v(z)
                        added += 1
        # Greedy maximal refill of freed vertices
        if freed_cands:
            cands = sorted(freed_cands, key=lambda v: (-cw[v], k_off[v + 1] - k_off[v]))
            for v in cands:
                if in_is[v] == 0 and tight[v] == 0:
                    add_v(v)
        for u in is_list:
            assert tight[u] == 0, f"post-perturb tight violation on {u}: {tight[u]}"

    best_kern_w = cur_kern_w
    best_cost = total_soft_w - (fixed_w + best_kern_w)
    save_ksol(out_ksol_path, kn, in_is)

    ball_sizes = [120, 200, 280, 360]
    pass_idx = 0
    shuf_is = list(is_list)
    rng.shuffle(shuf_is)
    dirty_q = deque(shuf_is)
    in_dirty = bytearray(kn)
    for u in shuf_is:
        in_dirty[u] = 1

    improvements = 0
    iters = 0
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
                f"[{ac.now_s()}] [5.1b-LNS {h[:10]} s{seed}] pass={pass_idx} "
                f"(target_in={ball_sizes[min(pass_idx, len(ball_sizes) - 1)]}, cost={best_cost}, bkc={bkc})",
                flush=True,
            )

        root = dirty_q.popleft()
        in_dirty[root] = 0
        if not in_is[root]:
            continue

        iters += 1
        target_in = ball_sizes[min(pass_idx, len(ball_sizes) - 1)]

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

        hits = defaultdict(int)
        for u in s_in:
            for e in range(k_off[u], k_off[u + 1]):
                x = k_edges[e]
                if not in_is[x]:
                    hits[x] += 1

        free_non_is = [x for x, hcnt in hits.items() if hcnt == tight[x]]
        if not free_non_is:
            continue

        # Unclip large Pass 1+ free boundaries up to 1400
        cap_non_is = 650 - len(s_in) if pass_idx == 0 else 1400
        cap_non_is = max(50, cap_non_is)
        if len(free_non_is) > cap_non_is:
            free_non_is.sort(key=lambda x: (-hits[x], k_off[x + 1] - k_off[x]))
            free_non_is = free_non_is[:cap_non_is]

        free_b = s_in + free_non_is
        m = len(free_b)
        free_idx = {v: i for i, v in enumerate(free_b)}
        old_sub_w = sum(cw[v] for v in free_b if in_is[v])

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

        model.Maximize(cp_model.LinearExpr.WeightedSum(xs, [cw[v] for v in free_b]))

        solver = cp_model.CpSolver()
        rem = max(0.5, deadline - time.time())
        solver.parameters.max_time_in_seconds = min(12.0, rem)
        solver.parameters.num_search_workers = threads
        solver.parameters.random_seed = seed + iters
        status = solver.Solve(model)
        if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            continue

        new_vals = [solver.Value(xs[i]) for i in range(m)]
        new_sub_w = sum(cw[v] for i, v in enumerate(free_b) if new_vals[i])
        if new_sub_w > old_sub_w:
            flipped = []
            # Remove leaving IS vertices BEFORE adding entering IS vertices so add_v tight==0 holds
            leaving = [v for i, v in enumerate(free_b) if in_is[v] == 1 and not new_vals[i]]
            entering = [v for i, v in enumerate(free_b) if in_is[v] == 0 and new_vals[i]]
            for v in leaving:
                rem_v(v)
                flipped.append(v)
            for v in entering:
                add_v(v)
                flipped.append(v)

            for v in entering:
                assert tight[v] == 0, f"tight violation on {v}: {tight[v]}"

            improvements += 1
            if cur_kern_w > best_kern_w:
                best_kern_w = cur_kern_w
                best_cost = total_soft_w - (fixed_w + best_kern_w)
                save_ksol(out_ksol_path, kn, in_is)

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
                f"[{ac.now_s()}] [5.1b-LNS {h[:10]} s{seed}] pass={pass_idx} iter={iters} "
                f"free={m}(Sin={len(s_in)}) +{new_sub_w - old_sub_w} -> cost={best_cost} (bkc={bkc}, gap={best_cost - bkc:+d})",
                flush=True,
            )
            if best_cost < bkc:
                break

    dt_lns = time.time() - t0
    tag = f"{h[:10]}_b51b_lns_{os.getpid()}_{uuid.uuid4().hex[:6]}"
    out_sol = os.path.join(work_dir, f"{tag}.sol")
    solver_lbl = f"mwis_lns_v3_{secs}s_p{int(perturb_pct*100)}_s{seed}"
    try:
        cmd = f"ulimit -c 0 && xzcat '{rec['path']}' | '{MWIS_V2_BIN}' --load-ksol '{out_ksol_path}' --out '{out_sol}'"
        subprocess.run(["bash", "-c", cmd], capture_output=True, text=True, check=True)
        ver = ac.verify_and_bank(rec, out_sol, solver_lbl, dt_lns)
        if ver is None:
            return {
                "hash": h, "family": fam, "solver": solver_lbl,
                "bkc": bkc, "cost": None, "status": "INVALID", "secs": round(dt_lns, 2),
                "passes": pass_idx, "iters": iters, "improvements": improvements, "banked": False,
            }
        ver["status"] = "WIN" if ver["cost"] < bkc else ("TIE" if ver["cost"] == bkc else "FEAS")
        ver["passes"] = pass_idx
        ver["iters"] = iters
        ver["improvements"] = improvements
        ver["start_cost"] = start_cost
        ver["ksol_path"] = out_ksol_path
        return ver
    finally:
        if os.path.exists(out_sol):
            try:
                os.remove(out_sol)
            except OSError:
                pass
