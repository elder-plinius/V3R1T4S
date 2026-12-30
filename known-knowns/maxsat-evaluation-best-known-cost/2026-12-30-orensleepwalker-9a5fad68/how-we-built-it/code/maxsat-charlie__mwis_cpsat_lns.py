#!/usr/bin/env python3
"""
Stage B Kernel-Subgraph CP-SAT LNS Polish for Branch 5.1 (railway-timetabling).
Reads <kprefix>.kgraph + <kprefix>.ksol produced by mwis_solver, performs exact
BFS-ball induced MWIS LNS moves via OR-Tools CP-SAT, and reconstructs/verifies
the full WCNF solution via mwis_solver --load-ksol + ac.verify_and_bank.
"""
from collections import deque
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
MWIS_BIN = os.path.join(CHARLIE_DIR, "mwis_solver")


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


def polish_kernel_lns(
    rec: dict,
    total_soft_w: int,
    kprefix: str,
    best_ksol_path: str,
    secs: int,
    threads: int,
    seed: int,
    work_dir: str,
    mem_mb: int = 5500,
) -> dict:
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    h, fam, bkc = rec["hash"], rec["family"], int(rec["best_known_cost"])
    kg_path = kprefix + ".kgraph"
    kn, fixed_w, cw, k_off, k_edges = load_kgraph(kg_path)
    in_is = load_ksol(best_ksol_path, kn)
    cur_kern_w = sum(cw[i] for i in range(kn) if in_is[i])
    start_cost = total_soft_w - (fixed_w + cur_kern_w)

    if kn == 0 or start_cost < bkc:
        # No remaining large kernel, or already won
        return {
            "hash": h, "family": fam, "solver": f"mwis_cpsat_lns_{secs}s",
            "bkc": bkc, "cost": start_cost, "margin": start_cost - bkc,
            "status": "WIN" if start_cost < bkc else "NO_KERNEL",
            "secs": 0.0, "improved": False, "banked": False,
        }

    avg_deg = (len(k_edges) / kn) if kn > 0 else 0.0
    ball_target = 450 if avg_deg > 40.0 else 750
    rng = random.Random(seed)
    t0 = time.time()
    deadline = t0 + secs

    is_list = [i for i in range(kn) if in_is[i]]
    improvements = 0
    iters = 0
    best_cost = start_cost
    seen_stamp = [0] * kn
    stamp = 0

    while time.time() < deadline - 1.5:
        iters += 1
        # Pick seed vertex (70% from IS so we directly open swap neighborhoods, 30% uniform)
        if is_list and rng.random() < 0.7:
            root = is_list[rng.randrange(len(is_list))]
        else:
            root = rng.randrange(kn)

        # Grow BFS ball up to ball_target
        stamp += 1
        st = stamp
        seen_stamp[root] = st
        q = deque([root])
        ball = [root]
        while q and len(ball) < ball_target:
            u = q.popleft()
            nbrs = k_edges[k_off[u]:k_off[u + 1]]
            if len(nbrs) > 32:
                nbrs = rng.sample(nbrs, 32)
            for v in nbrs:
                if seen_stamp[v] != st:
                    seen_stamp[v] = st
                    ball.append(v)
                    q.append(v)
                    if len(ball) >= ball_target:
                        break

        # Filter to free_B: zero neighbors OUTSIDE ball with in_is == 1
        free_b = []
        for v in ball:
            blocked_ext = False
            for e in range(k_off[v], k_off[v + 1]):
                u = k_edges[e]
                if seen_stamp[u] != st and in_is[u]:
                    blocked_ext = True
                    break
            if not blocked_ext:
                free_b.append(v)

        if len(free_b) < 2:
            continue

        free_idx = {v: i for i, v in enumerate(free_b)}
        old_sub_w = sum(cw[v] for v in free_b if in_is[v])

        model = cp_model.CpModel()
        xs = [model.NewBoolVar(f"x{i}") for i in range(len(free_b))]
        for i, v in enumerate(free_b):
            model.AddHint(xs[i], int(in_is[v]))
            for e in range(k_off[v], k_off[v + 1]):
                u = k_edges[e]
                j = free_idx.get(u)
                if j is not None and j > i:
                    model.AddBoolOr([xs[i].Not(), xs[j].Not()])
        model.Maximize(sum(cw[v] * xs[i] for i, v in enumerate(free_b)))

        solver = cp_model.CpSolver()
        rem = max(0.5, deadline - time.time())
        solver.parameters.max_time_in_seconds = min(8.0, rem)
        solver.parameters.num_search_workers = threads
        solver.parameters.random_seed = seed + iters
        status = solver.Solve(model)
        if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            continue

        new_vals = [solver.Value(xs[i]) for i in range(len(free_b))]
        new_sub_w = sum(cw[v] for i, v in enumerate(free_b) if new_vals[i])
        if new_sub_w > old_sub_w:
            for i, v in enumerate(free_b):
                in_is[v] = 1 if new_vals[i] else 0
            cur_kern_w += (new_sub_w - old_sub_w)
            is_list = [i for i in range(kn) if in_is[i]]
            improvements += 1
            best_cost = total_soft_w - (fixed_w + cur_kern_w)
            save_ksol(best_ksol_path, kn, in_is)
            print(
                f"[{ac.now_s()}] [5.1-LNS {h[:10]}] iter={iters} ball={len(free_b)} "
                f"+{new_sub_w - old_sub_w} -> cost={best_cost} (bkc={bkc}, gap={best_cost - bkc:+d})",
                flush=True,
            )
            if best_cost < bkc:
                break

    dt_lns = time.time() - t0
    tag = f"{h[:10]}_b51_lns_{os.getpid()}_{uuid.uuid4().hex[:6]}"
    out_sol = os.path.join(work_dir, f"{tag}.sol")
    try:
        cmd = f"ulimit -c 0 && xzcat '{rec['path']}' | '{MWIS_BIN}' --load-ksol '{best_ksol_path}' --out '{out_sol}'"
        subprocess.run(["bash", "-c", cmd], capture_output=True, text=True, check=True)
        ver = ac.verify_and_bank(rec, out_sol, f"mwis_cpsat_lns_{secs}s", dt_lns)
        if ver is None:
            return {
                "hash": h, "family": fam, "solver": f"mwis_cpsat_lns_{secs}s",
                "bkc": bkc, "cost": None, "status": "INVALID", "secs": round(dt_lns, 2),
                "iters": iters, "improvements": improvements, "banked": False,
            }
        ver["status"] = "WIN" if ver["cost"] < bkc else ("TIE" if ver["cost"] == bkc else "FEAS")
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
