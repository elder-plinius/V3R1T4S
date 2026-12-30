#!/usr/bin/env python3
"""Master 4-core overnight runner (hard deadline 2026-12-30T07:10:00Z = 09:10 AM Israel).
Strictly 4 cores (WORKERS=4), leaving 2 cores free for Andy. Telegram SILENT.
Never imports highspy and ortools in the same Python process.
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
import sys
import time
from collections import defaultdict, deque
from pathlib import Path

import numpy as np

WS = "WORKSPACE"
SCANS = f"{WS}/scans"
BASE = f"{SCANS}/2026-12-30-charlie-overnight-4core"
PY = f"{WS}/.venv-research/bin/python"

WORK = f"{BASE}/work"
LOGS = f"{BASE}/logs"
SOLS = f"{BASE}/sols"
WINS = f"{BASE}/wins"
LOG_PATH = f"{LOGS}/overnight.log"
STATE_PATH = f"{LOGS}/state.json"

REDUCER_BIN = f"{SCANS}/2026-12-22-charlie-ilp-xl/tools/wcnf_bcp_reduce"
CPSAT_WORKER_1M2 = f"{SCANS}/2026-12-22-charlie-ilp-xl/tools/reduced_cpsat_worker.py"
CPSAT_WORKER_2M2 = f"{SCANS}/2026-12-29-charlie-rbac3-shot2/tools/reduced_cpsat_worker_2m2.py"
PRBAC_REV_ILS = f"{SCANS}/2026-12-23-charlie-p1-panelback/tools/prbac_rev_ils"
RAIL_REV_ILS = f"{SCANS}/2026-12-23-charlie-p1-panelback/tools/rail_rev_ils"
EXPAND_PC_CLIP5 = f"{SCANS}/2026-12-27-andy-joey/clip5/rail/expand_pc"
CHK_SH = f"{SCANS}/2026-12-22-andy-check-ilp-rail/code/chk.sh"
ZENODO = f"{SCANS}/2026-12-17-andy-z296-zenodo/inst"

WORKERS = 4
MEM_MB = 7168
DEADLINE_EPOCH = datetime.datetime(2026, 12, 30, 7, 10, 0, tzinfo=datetime.timezone.utc).timestamp()

resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
os.environ["OMP_NUM_THREADS"] = str(WORKERS)
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

# Import helper snippets only (run_c417b6b746 does not import ortools or highspy at module top)
sys.path.insert(0, f"{SCANS}/2026-12-28-charlie-c417b6b746/tools")
import run_c417b6b746 as rc4

RAW_CPSAT_SEEDED_TPL = r"""
import lzma, os, resource, sys, time
from ortools.sat.python import cp_model

resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
inst_xz, inc_sol, out_full_sol = sys.argv[1:4]
nv, cur_best = int(sys.argv[4]), int(sys.argv[5])
secs, workers, seed = float(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8])

t0 = time.time()
inc = bytearray(nv + 1)
with open(inc_sol) as fi:
    for tok in fi.read().split():
        lit = int(tok)
        if 1 <= abs(lit) <= nv:
            inc[abs(lit)] = 1 if lit > 0 else 0

model = cp_model.CpModel()
xs = [None] * (nv + 1)
for i in range(1, nv + 1):
    xv = model.new_bool_var(f"x{i}")
    xs[i] = xv
    model.add_hint(xv, inc[i])

obj_terms, obj_wts = [], []
nh = 0
with lzma.open(inst_xz, "rt") as fw:
    for raw in fw:
        if not raw or raw[0] in ('c', 'p', '\n'):
            continue
        t = raw.split()
        if t[0] == 'h':
            model.add_bool_or([xs[int(x)] if int(x) > 0 else ~xs[-int(x)] for x in t[1:-1]])
            nh += 1
        else:
            w = int(t[0]); l = int(t[1])
            obj_terms.append(~xs[l] if l > 0 else xs[-l]); obj_wts.append(w)
model.minimize(cp_model.LinearExpr.weighted_sum(obj_terms, obj_wts))
print(f"RAW_CPSAT_BUILT nv={nv} nh={nh} ns={len(obj_terms)} seed={seed} build_dt={time.time()-t0:.1f}s", flush=True)

class CB(cp_model.CpSolverSolutionCallback):
    def __init__(self):
        super().__init__()
        self.best = cur_best; self.wrote = False; self.drops = 0
    def on_solution_callback(self):
        val = int(round(self.objective_value))
        if val < self.best:
            self.best = val; self.drops += 1; self.wrote = True
            tmp = out_full_sol + ".tmp"
            with open(tmp, "w") as fo:
                fo.write(" ".join(str(i if self.value(xs[i]) else -i) for i in range(1, nv + 1)) + "\n")
            os.replace(tmp, out_full_sol)
            print(f"CB_DROP obj={val} dt={time.time()-t0:.1f}s", flush=True)

sv = cp_model.CpSolver()
sv.parameters.max_time_in_seconds = secs
sv.parameters.num_search_workers = workers
sv.parameters.random_seed = seed
cb = CB()
t_sol = time.time()
st = sv.solve(model, cb)
st_name = sv.status_name(st)
lb = int(round(sv.best_objective_bound)) if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else -1
print(f"DONE status={st_name} drops={cb.drops} best_obj={cb.best} lb={lb} wrote={cb.wrote} dt={time.time()-t_sol:.1f}s", flush=True)
"""

RAIL_SUBSOLVER_CODE = r"""
import json, random, sys
from ortools.sat.python import cp_model
# Not used directly; rail LNS runs inside a dedicated subprocess to keep main process free of ortools+highspy
"""

STATE = {"started_utc": "", "deadline_utc": "2026-12-30T07:10:00Z", "stage1": {}, "stage2_p3": {}, "stage3": {}}


def now_s():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def rem_s():
    return DEADLINE_EPOCH - time.time()


def log(msg):
    line = f"[{now_s()} rem={rem_s()/60:.0f}m] {msg}"
    print(line, flush=True)
    with open(LOG_PATH, "a") as f:
        f.write(line + "\n")


def save_state():
    tmp = STATE_PATH + ".tmp"
    with open(tmp, "w") as f:
        json.dump(STATE, f, indent=2)
    os.replace(tmp, STATE_PATH)


def cleanup(*paths):
    for p in paths:
        if p and os.path.exists(p):
            try:
                os.remove(p)
            except OSError:
                pass


def make_preexec(mem_mb=MEM_MB, omp_threads=WORKERS):
    def _pre():
        try:
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
            os.environ["OMP_NUM_THREADS"] = str(omp_threads)
            os.environ["OPENBLAS_NUM_THREADS"] = "1"
            os.environ["MKL_NUM_THREADS"] = "1"
            lim = int(mem_mb) * 1024 * 1024
            resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
        except Exception:
            pass
    return _pre


def run_cmd(cmd, timeout_secs, mem_mb=MEM_MB, omp_threads=WORKERS, cwd=None):
    t0 = time.monotonic()
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                         cwd=cwd, preexec_fn=make_preexec(mem_mb, omp_threads))
    to = False
    try:
        out, err = p.communicate(timeout=timeout_secs)
        rc = p.returncode
    except subprocess.TimeoutExpired:
        to = True
        p.terminate()
        try:
            out, err = p.communicate(timeout=12)
        except subprocess.TimeoutExpired:
            p.kill()
            out, err = p.communicate()
        rc = -999
    return rc, out or "", err or "", time.monotonic() - t0, to


def chk_sh(sol_v_path, inst, h10):
    res = subprocess.run(["bash", CHK_SH, sol_v_path, inst, h10],
                         cwd=WS, capture_output=True, text=True, timeout=300)
    out = (res.stdout or "").strip()
    m = re.search(r"broken 0 .*cost (\d+) VALID.*hash True", out)
    assert m, f"chk.sh FAIL {h10}: rc={res.returncode} out={out} err={res.stderr}"
    return int(m[1]), out


def scan_wcnf_meta(inst):
    nv = nh = ns = sum_w = 0
    soft_items = []
    px = subprocess.Popen(["xzcat", inst], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    try:
        for ln in px.stdout:
            if not ln or ln[:1] in (b"c", b"\n", b"\r", b"p"):
                continue
            t = ln.split()
            if t[0] == b"h":
                nh += 1
                for x in t[1:-1]:
                    av = abs(int(x))
                    if av > nv:
                        nv = av
            else:
                ns += 1
                w = int(t[0])
                sum_w += w
                lits = [int(x) for x in t[1:-1]]
                for l in lits:
                    if abs(l) > nv:
                        nv = abs(l)
                if len(lits) == 1:
                    soft_items.append((abs(lits[0]), lits[0], w))
    finally:
        if px.stdout:
            px.stdout.close()
        px.wait()
    return nv, nh, ns, sum_w, soft_items


def build_role_overlap_clusters(inst, role_var_set, active_roles, n_clusters=6, cluster_size=18, seed=20261230):
    """Build interacting active-role clusters from 2-hop hard-clause co-occurrence."""
    t0 = time.monotonic()
    act_set = set(active_roles)
    var_roles = defaultdict(set)
    px = subprocess.Popen(["xzcat", inst], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    try:
        for ln in px.stdout:
            if not ln or ln[:1] != b"h":
                continue
            t = ln.split()
            r_in = []
            nr_in = []
            for x in t[1:-1]:
                v = abs(int(x))
                if v in role_var_set:
                    if v in act_set:
                        r_in.append(v)
                else:
                    nr_in.append(v)
            if r_in and nr_in:
                for rv in r_in:
                    for nrv in nr_in:
                        s = var_roles[nrv]
                        if len(s) <= 20:
                            s.add(rv)
    finally:
        if px.stdout:
            px.stdout.close()
        px.wait()

    pair = defaultdict(int)
    adj = defaultdict(lambda: defaultdict(int))
    for nrv, rs in var_roles.items():
        if 2 <= len(rs) <= 15:
            rl = list(rs)
            for i in range(len(rl)):
                a = rl[i]
                for j in range(i + 1, len(rl)):
                    b = rl[j]
                    adj[a][b] += 1
                    adj[b][a] += 1
                    pair[(min(a, b), max(a, b))] += 1

    # Greedy BFS ordering over active roles by strongest overlap (for Wave 2 halves)
    ordered = []
    remaining = set(active_roles)
    while remaining:
        start = max(remaining, key=lambda r: sum(adj[r].values()))
        ordered.append(start)
        remaining.remove(start)
        while remaining:
            # pick remaining role with highest total edge weight to last 8 added
            tail = ordered[-8:]
            best_r = max(remaining, key=lambda r: sum(adj[r].get(t, 0) for t in tail))
            if sum(adj[best_r].get(t, 0) for t in tail) == 0:
                break
            ordered.append(best_r)
            remaining.remove(best_r)

    # Diverse overlapping clusters of size `cluster_size`
    rng = random.Random(seed)
    seeds = list(active_roles)
    rng.shuffle(seeds)
    # Spread seed choices across ordered list
    step = max(1, len(ordered) // max(1, n_clusters))
    chosen_seeds = [ordered[(i * step) % len(ordered)] for i in range(n_clusters)]
    clusters = []
    for sd in chosen_seeds:
        cl = [sd]
        cl_set = {sd}
        while len(cl) < min(cluster_size, len(active_roles)):
            cand = None
            best_sc = -1
            for r in active_roles:
                if r in cl_set:
                    continue
                sc = sum(adj[r].get(c, 0) for c in cl)
                if sc > best_sc:
                    best_sc = sc
                    cand = r
            if cand is None:
                break
            cl.append(cand)
            cl_set.add(cand)
        clusters.append(cl)
    log(f"[cluster] built {len(clusters)} clusters (sz={cluster_size}), ordered={len(ordered)}, shared_vars={len(var_roles):,}, dt={time.monotonic()-t0:.1f}s")
    return clusters, ordered


def run_stage1_rail_e261():
    log("\n==================== STAGE 1.1: RAIL e261b085f6 (bar=152907, 4 cores) ====================")
    if rem_s() < 300:
        log("[e261b085f6] skipped (low remaining time)")
        return
    script = f"{WORK}/rail_e261_worker.py"
    code = f"""
import concurrent.futures, datetime, glob, json, lzma, os, random, re, resource, shutil, struct, subprocess, time
from collections import deque
from pathlib import Path
import numpy as np
from ortools.sat.python import cp_model

WS = Path("{WS}")
BASE = Path("{BASE}")
WORK = Path("{WORK}")
SOLS = Path("{SOLS}")
WINS = Path("{WINS}")
LOG_PATH = Path("{LOG_PATH}")
EXPAND_PC = Path("{EXPAND_PC_CLIP5}")
REV_ILS = Path("{RAIL_REV_ILS}")
CHK = Path("{CHK_SH}")

INST = WS / "scans/2026-12-27-andy-joey/clip5/rail/e261b085f69e740b24ab7cfa112d8443.wcnf.xz"
GP = WS / "scans/2026-12-27-andy-joey/clip5/rail/e261b085f69e740b24ab7cfa112d8443.g"
SEED_A = WS / "scans/2026-12-27-joey-pi/clip5/rail/e261b085f6_r4.sol"
SEED_B = WS / "runs/2026-12-28-2340-maxsat-railway8/claim/object/e261b085f69e740b24ab7cfa112d8443.sol.xz"
H10 = "e261b085f6"
BAR = 152907
OLD = 152910
WORKERS = 4
DEADLINE = {DEADLINE_EPOCH}

def rem(): return DEADLINE - time.time()
def log(msg):
    ln = f"[{{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}} rem={{rem()/60:.0f}}m] {{msg}}"
    print(ln, flush=True)
    with open(LOG_PATH, "a") as f: f.write(ln + "\\n")

def make_preexec(mem_mb=4096):
    def _pre():
        try:
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
            lim = int(mem_mb) * 1024 * 1024
            resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
        except Exception: pass
    return _pre

def load_graph(gp):
    b = open(gp, "rb").read()
    n = struct.unpack("<i", b[:4])[0]; m = struct.unpack("<q", b[4:12])[0]; o = 12
    w = np.frombuffer(b, dtype=np.int64, count=n+1, offset=o).copy(); o += 8*(n+1)
    fl = np.frombuffer(b, dtype=np.uint8, count=n+1, offset=o).copy(); o += n+1
    st = np.frombuffer(b, dtype=np.int64, count=n+2, offset=o).copy(); o += 8*(n+2)
    adj = np.frombuffer(b, dtype=np.int32, count=m, offset=o).copy()
    soft = (fl & 1) == 1; ok = soft & ((fl & 2) == 0)
    return n, m, w, soft, ok, st, adj, int(w[soft].sum())

def load_sol(path, n, ok):
    op = (lambda p: lzma.open(p, "rt", errors="ignore")) if str(path).endswith(".xz") else (lambda p: open(p, "r", errors="ignore"))
    A = np.zeros(n+1, dtype=bool)
    with op(path) as f:
        for line in f:
            s = line.strip()
            if not s: continue
            toks = s[2:].split() if s.startswith("v ") else (s[1:].split() if s.startswith("v") else s.split())
            for tok in toks:
                try: x = int(tok)
                except ValueError: continue
                if 0 < x <= n: A[x] = True
    A &= ok
    return A

def check_viol(A, st, adj):
    v = 0
    for u in np.nonzero(A)[0]:
        if A[adj[st[u]:st[u+1]]].any(): v += 1
    return v

def build_tc(A, n, st, adj):
    tc = np.zeros(n+1, dtype=np.int32)
    for u in np.nonzero(A)[0]: tc[adj[st[u]:st[u+1]]] += 1
    return tc

def save_pos(path, A):
    tmp = str(path) + ".tmp"
    with open(tmp, "w") as f: f.write("v " + " ".join(str(int(v)) for v in np.nonzero(A)[0]) + "\\n")
    os.replace(tmp, path)

def solve_mwis(free_list, A_ref, w, st, adj, tlim, seed, tie_break=True):
    if not free_list: return [], 0, 0, "EMPTY"
    k = len(free_list); idx_of = {{v: i for i, v in enumerate(free_list)}}
    loc_adj = [set() for _ in range(k)]; edge_cnt = 0
    for i, u in enumerate(free_list):
        s = loc_adj[i]
        for nb in adj[st[u]:st[u+1]]:
            j = idx_of.get(int(nb))
            if j is not None and j != i:
                s.add(j)
                if j > i: edge_cnt += 1
    old_w = sum(int(w[u]) for u in free_list if A_ref[u])
    if edge_cnt == 0: return list(free_list), old_w, sum(int(w[u]) for u in free_list), "TRIVIAL"
    uncovered = [set(s) for s in loc_adj]; cliques = []; pair_edges = []
    for u in sorted(range(k), key=lambda i: len(loc_adj[i]), reverse=True):
        while uncovered[u]:
            v = next(iter(uncovered[u])); common = loc_adj[u] & loc_adj[v]
            if not common:
                pair_edges.append((u, v)); uncovered[u].discard(v); uncovered[v].discard(u); continue
            clq = [u, v]
            for c in sorted(common, key=lambda x: len(uncovered[x] & common), reverse=True):
                sc = loc_adj[c]
                if all(x in sc for x in clq): clq.append(c)
            if len(clq) >= 3:
                cliques.append(clq)
                for ai in range(len(clq)):
                    a = clq[ai]; ua = uncovered[a]
                    for bi in range(ai+1, len(clq)):
                        b = clq[bi]; ua.discard(b); uncovered[b].discard(a)
            else:
                pair_edges.append((u, v)); uncovered[u].discard(v); uncovered[v].discard(u)
    mdl = cp_model.CpModel()
    X = [mdl.NewBoolVar("") for _ in range(k)]
    for clq in cliques: mdl.AddAtMostOne(X[i] for i in clq)
    for u, v in pair_edges: mdl.AddBoolOr([X[u].Not(), X[v].Not()])
    rng = random.Random(seed)
    if tie_break:
        mdl.Maximize(sum((int(w[free_list[i]]) * 1024 + rng.randint(0, 3)) * X[i] for i in range(k)))
    else:
        mdl.Maximize(sum(int(w[free_list[i]]) * X[i] for i in range(k)))
    for i, u in enumerate(free_list): mdl.AddHint(X[i], 1 if A_ref[u] else 0)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = float(tlim)
    sv.parameters.num_search_workers = 1
    sv.parameters.random_seed = rng.randint(1, 10**6)
    status = sv.Solve(mdl)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None, old_w, old_w, sv.StatusName(status)
    sel = [free_list[i] for i in range(k) if sv.Value(X[i])]
    return sel, old_w, sum(int(w[u]) for u in sel), sv.StatusName(status)

def grow_corridor(s0, target_K, max_nodes, A, ok, st, adj, tc, used_halo):
    if not A[s0] or s0 in used_halo: return None
    in_S = {{s0}}; S = [s0]; cnt_in_S = {{}}; q = deque()
    def push_from(u):
        for nb in adj[st[u]:st[u+1]]:
            inb = int(nb)
            if not A[inb]:
                c = cnt_in_S.get(inb, 0) + 1; cnt_in_S[inb] = c
                if ok[inb] and 2 <= tc[inb] <= 3: q.append(inb)
    push_from(s0)
    while q and len(S) < target_K:
        br = q.popleft()
        for nb in adj[st[br]:st[br+1]]:
            v = int(nb)
            if A[v] and v not in in_S and v not in used_halo:
                in_S.add(v); S.append(v); push_from(v)
                if len(S) >= target_K: break
        if len(S) < target_K and not q and len(S) < target_K // 2: break
    free = list(S)
    for v, c in cnt_in_S.items():
        if ok[v] and c == tc[v] and v not in used_halo:
            free.append(v)
            if len(free) >= max_nodes: break
    return free if len(free) >= 8 else None

def grow_ball(s0, target_K, A, ok, st, adj, used_halo, rng):
    if s0 in used_halo: return None
    R = [s0]; inR = {{s0}}; q = 0
    while q < len(R) and len(R) < target_K:
        u = R[q]; q += 1; nbs = adj[st[u]:st[u+1]]; ln = len(nbs)
        if ln == 0: continue
        start = rng.randrange(ln)
        for off in range(ln):
            v = int(nbs[(start + off) % ln])
            if ok[v] and v not in inR and v not in used_halo:
                inR.add(v); R.append(v)
                if len(R) >= target_K: break
    free = []
    for v in R:
        if A[v]: free.append(v)
        elif not any(A[int(nb)] and int(nb) not in inR for nb in adj[st[v]:st[v+1]]): free.append(v)
    return free if len(free) >= 12 else None

def run_lns_wave(tag, A, tc, n, w, ok, st, adj, total_w, budget_s, seed, k_corr, max_nodes, k_ball, tlim, best_pos):
    rng = random.Random(seed); ok_idx = np.nonzero(ok)[0]; sel_idx = np.nonzero(A)[0]
    cost = total_w - int(w[A].sum()); t0 = time.monotonic(); iters = imps = plat = gain = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as ex:
        while time.monotonic() - t0 < budget_s and rem() > 240:
            tasks = []; used = set(); sl = len(sel_idx); ol = len(ok_idx); att = 0
            while len(tasks) < WORKERS and att < 80:
                att += 1
                if rng.random() < 0.60:
                    free = grow_corridor(int(sel_idx[rng.randrange(sl)]), rng.randint(*k_corr), max_nodes, A, ok, st, adj, tc, used)
                    mode = "corr"
                else:
                    free = grow_ball(int(ok_idx[rng.randrange(ol)]), rng.randint(*k_ball), A, ok, st, adj, used, rng)
                    mode = "ball"
                if free is None: continue
                ext = set(free); bad = False
                for u in free:
                    if u in used: bad = True; break
                    for nb in adj[st[u]:st[u+1]]:
                        inb = int(nb)
                        if inb in used: bad = True; break
                        ext.add(inb)
                    if bad: break
                if bad: continue
                used |= ext; tasks.append((free, A, w, st, adj, tlim, rng.randint(1, 10**9), mode))
            if not tasks: continue
            futs = [ex.submit(lambda t: (t[7], t[0], *solve_mwis(t[0], t[1], t[2], t[3], t[4], t[5], t[6], True)), t) for t in tasks]
            chg = False
            for fut in futs:
                mode, free, sel, old_w, new_w, status = fut.result()
                iters += 1
                if sel is None or new_w < old_w: continue
                old_s = {{u for u in free if A[u]}}; new_s = set(sel)
                if old_s == new_s: continue
                for u in old_s - new_s: A[u] = False; tc[adj[st[u]:st[u+1]]] -= 1
                for u in new_s - old_s: A[u] = True; tc[adj[st[u]:st[u+1]]] += 1
                if new_w > old_w:
                    d = new_w - old_w; cost -= d; gain += d; imps += 1; chg = True
                    log(f"  [{{H10}} {{tag}} {{time.monotonic()-t0:5.1f}}s] it={{iters}} {{mode}} |free|={{len(free)}} +{{d}} -> cost={{cost}} (vs {{BAR}}: {{cost-BAR:+d}}) [{{status}}]")
                else: plat += 1
            if chg: sel_idx = np.nonzero(A)[0]; save_pos(best_pos, A)
            elif iters % 160 == 0:
                sel_idx = np.nonzero(A)[0]
                log(f"  [{{H10}} {{tag}} {{time.monotonic()-t0:5.1f}}s] it={{iters}} cost={{cost}} imps={{imps}} plat={{plat}}")
    log(f"[{{H10}} {{tag}}] done {{time.monotonic()-t0:.1f}}s iters={{iters}} imps={{imps}} plat={{plat}} gain={{gain}} cost={{cost}}")
    return cost, gain

def expand_and_check(pos_sol, full_sol):
    p = subprocess.run([str(EXPAND_PC), str(INST), str(pos_sol), "1", "1", str(full_sol)],
                       capture_output=True, text=True, timeout=300, preexec_fn=make_preexec(4096))
    assert p.returncode == 0, f"expand_pc fail: {{p.stderr}}"
    r = subprocess.run(["bash", str(CHK), str(full_sol), str(INST), H10],
                       cwd=str(WS), capture_output=True, text=True, timeout=300)
    out = (r.stdout or "").strip()
    log(f"  [{{H10}} chk.sh] {{out}}")
    m = re.search(r"broken 0 .*cost (\\d+) VALID.*hash True", out)
    assert m, f"chk.sh fail: {{out}} {{r.stderr}}"
    return int(m[1]), out

def run_ils_polish(A, tc, best_pos, full_in, full_v_in, full_v_out, n, w, ok, st, adj, total_w, seed):
    cur = total_w - int(w[A].sum())
    expand_and_check(best_pos, full_in)
    txt = full_in.read_text().strip()
    full_v_in.write_text(("v " + txt if not txt.startswith("v ") else txt) + "\\n")
    if full_v_out.exists(): full_v_out.unlink()
    p = subprocess.run([str(REV_ILS), str(INST), str(full_v_in), "180", str(seed), str(full_v_out)],
                       capture_output=True, text=True, timeout=260, preexec_fn=make_preexec(4096))
    log(f"  [{{H10}} rev_ils] rc={{p.returncode}} tail={{(p.stdout or '').strip()[-160:]}}")
    if full_v_out.exists() and full_v_out.stat().st_size > 0:
        Ai = load_sol(full_v_out, n, ok)
        if check_viol(Ai, st, adj) == 0:
            ci = total_w - int(w[Ai].sum())
            if ci < cur:
                log(f"  [{{H10}} rev_ils] IMPROVED {{cur}} -> {{ci}}")
                A[:] = Ai; tc[:] = build_tc(A, n, st, adj); save_pos(best_pos, A)
                return ci
    return cur

def main():
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    t_all = time.monotonic()
    n, m, w, soft, ok, st, adj, total_w = load_graph(GP)
    A = load_sol(SEED_A, n, ok)
    assert check_viol(A, st, adj) == 0
    start_c = total_w - int(w[A].sum())
    log(f"[{{H10}}] loaded n={{n:,}} edges={{m//2:,}} start={{start_c}} bar={{BAR}}")
    assert start_c == BAR, f"start {{start_c}} != bar {{BAR}}"
    best_pos = WORK / f"{{H10}}_best_pos.sol"
    full_in = WORK / f"{{H10}}_full_in.sol"
    full_v_in = WORK / f"{{H10}}_full_v_in.sol"
    full_v_out = WORK / f"{{H10}}_full_v_out.sol"
    final_full = WORK / f"{{H10}}_final_full.sol"
    save_pos(best_pos, A)
    tc = build_tc(A, n, st, adj)
    cost = start_c

    # Phase 0: small components
    vis = np.zeros(n+1, dtype=bool); g0 = 0
    for v in np.nonzero(ok)[0]:
        if vis[v]: continue
        stk = [int(v)]; vis[v] = True; comp = []
        while stk:
            u = stk.pop(); comp.append(u)
            for nb in adj[st[u]:st[u+1]]:
                inb = int(nb)
                if ok[inb] and not vis[inb]: vis[inb] = True; stk.append(inb)
        if len(comp) == 1 and not A[comp[0]]: A[comp[0]] = True; g0 += int(w[comp[0]])
        elif 2 <= len(comp) <= 100:
            sel, ow, nw, _ = solve_mwis(comp, A, w, st, adj, 2.0, 100+len(comp), False)
            if sel is not None and nw > ow:
                for u in comp: A[u] = False
                for u in sel: A[u] = True
                g0 += nw - ow
    if g0 > 0: tc = build_tc(A, n, st, adj); save_pos(best_pos, A); cost = total_w - int(w[A].sum())
    log(f"[{{H10}} P0] gain={{g0}} cost={{cost}}")

    # Phase 1: exact bipartite crossover vs old 152910
    B = load_sol(SEED_B, n, ok); g1 = 0
    if check_viol(B, st, adj) == 0:
        diff = A ^ B; seen = np.zeros(n+1, dtype=bool); comps = []
        for v in np.nonzero(diff)[0]:
            iv = int(v)
            if seen[iv]: continue
            q = [iv]; seen[iv] = True; comp = []
            while q:
                u = q.pop(); comp.append(u)
                for nb in adj[st[u]:st[u+1]]:
                    inb = int(nb)
                    if diff[inb] and not seen[inb]: seen[inb] = True; q.append(inb)
            comps.append(comp)
        for ci, comp in enumerate(comps):
            wA = sum(int(w[u]) for u in comp if A[u]); wB = sum(int(w[u]) for u in comp if B[u])
            if len(comp) <= 2500:
                sel, ow, nw, _ = solve_mwis(comp, A, w, st, adj, 3.0, 2000+ci, False)
                if sel is not None and nw > ow:
                    for u in comp: A[u] = False
                    for u in sel: A[u] = True
                    g1 += nw - ow
            elif wB > wA:
                for u in comp: A[u] = B[u]
                g1 += wB - wA
        if g1 > 0: tc = build_tc(A, n, st, adj); save_pos(best_pos, A); cost = total_w - int(w[A].sum())
        log(f"[{{H10}} P1] xover comps={{len(comps)}} gain={{g1}} cost={{cost}}")

    waves = [
        ("w1", 720.0, 202612301, (80, 350), 1800, (600, 1600), 5.0),
        ("w2", 900.0, 202612302, (120, 450), 2400, (800, 2000), 6.0),
        ("w3", 900.0, 202612303, (120, 450), 2400, (800, 2000), 8.0),
    ]
    for wtag, bud, sd, kc, mn, kb, tl in waves:
        if rem() < 300: break
        cost, wg = run_lns_wave(wtag, A, tc, n, w, ok, st, adj, total_w, bud, sd, kc, mn, kb, tl, best_pos)
        cost = run_ils_polish(A, tc, best_pos, full_in, full_v_in, full_v_out, n, w, ok, st, adj, total_w, sd % 10000)
        if wtag == "w1" and cost <= BAR - 10:
            log(f"[{{H10}}] early stop after w1 (cost={{cost}} <= {{BAR-10}})")
            break
        if wtag == "w2" and cost < BAR and wg == 0:
            log(f"[{{H10}}] early stop after w2 (won at {{cost}})")
            break

    chk_cost, chk_out = expand_and_check(best_pos, final_full)
    assert chk_cost == cost
    txt = final_full.read_text().strip()
    v_txt = ("v " + txt if not txt.startswith("v ") else txt) + "\\n"
    sol_p = SOLS / f"{{H10}}_{{chk_cost}}.sol"; sol_p.write_text(v_txt)
    won = chk_cost < BAR; best_path = str(sol_p)
    if won:
        win_p = WINS / f"WIN_railway-timetabling_{{H10}}_{{chk_cost}}.sol"
        shutil.copy2(sol_p, win_p); best_path = str(win_p)
    for fp in (best_pos, full_in, full_v_in, full_v_out, final_full, f"{{best_pos}}.tmp", f"{{final_full}}.tmp"):
        p = Path(fp)
        if p.exists(): p.unlink()
    res = {{"h10": H10, "family": "railway-timetabling", "bar": BAR, "old": OLD, "best_cost": chk_cost,
            "delta_vs_bar": chk_cost - BAR, "won": won, "verdict": "WON" if won else "HELD",
            "best_sol": best_path, "chk_out": chk_out, "elapsed_s": round(time.monotonic() - t_all, 1)}}
    (Path("{LOGS}") / "e261_result.json").write_text(json.dumps(res, indent=2))
    log(f"=== RAIL {{H10}} DONE in {{res['elapsed_s']/60:.1f}}m: {{res['verdict']}} cost={{chk_cost}} (bar={{BAR}}, delta={{chk_cost-BAR:+d}}) ===")

if __name__ == "__main__":
    main()
"""
    with open(script, "w") as f:
        f.write(code)
    try:
        rc, out, err, dt, to = run_cmd([PY, "-u", script], min(4200.0, max(120.0, rem_s() - 120.0)), mem_mb=7168, omp_threads=4)
        rp = f"{LOGS}/e261_result.json"
        if os.path.exists(rp):
            STATE["stage1"]["e261b085f6"] = json.loads(open(rp).read())
        else:
            STATE["stage1"]["e261b085f6"] = {"verdict": "ERROR", "rc": rc, "to": to, "err_tail": err[-400:]}
            log(f"[e261b085f6 ERROR] rc={rc} to={to} err={err[-400:]}")
        save_state()
    finally:
        cleanup(script)


def run_rbac_row_escalating(h10, bar, old, inst, seed_v, role_tiers, mode):
    """mode='df26' or '2a58'."""
    log(f"\n==================== STAGE 1: RBAC {h10} (bar={bar}, mode={mode}, 4 cores) ====================")
    st = {
        "h10": h10, "family": "parametric-RBAC", "bar": bar, "old": old,
        "best_cost": None, "won": False, "proven_opt": False,
        "p1a_lb": None, "p1b_lb": None, "global_lb": None,
        "verdict": "NOT_STARTED", "best_solver": "", "best_sol": "", "chk_out": "", "notes": [],
    }
    STATE["stage1"][h10] = st
    save_state()
    t_row = time.monotonic()

    nv, nh, ns, _, soft_items = scan_wcnf_meta(inst)
    role_vars = list({v for v, _, w in soft_items if w in role_tiers})
    role_var_set = set(role_vars)
    role_soft_map = {v: l for v, l, w in soft_items if w in role_tiers}
    all_vars = list(range(1, nv + 1))

    inc_plain = f"{WORK}/{h10}_inc.sol"
    free_file = f"{WORK}/{h10}_free.txt"
    red_wcnf = f"{WORK}/{h10}_red.wcnf"
    red_meta = f"{WORK}/{h10}_red.meta"
    out_sol = f"{WORK}/{h10}_out.sol"
    v_in = f"{WORK}/{h10}_rev_in.sol"
    v_out = f"{WORK}/{h10}_rev_out.sol"
    v_chk = f"{WORK}/{h10}_chk_v.sol"
    tmp_all = [inc_plain, free_file, red_wcnf, red_meta, out_sol, f"{out_sol}.tmp", v_in, v_out, v_chk]

    def chk_bank(plain_p, label):
        rc4.write_v_lit(plain_p, v_chk)
        cost, out = chk_sh(v_chk, inst, h10)
        if st["best_cost"] is None or cost < st["best_cost"]:
            sol_p = f"{SOLS}/{h10}_{cost}.sol"
            rc4.write_v_lit(plain_p, sol_p)
            for op in glob.glob(f"{SOLS}/{h10}_*.sol"):
                if os.path.abspath(op) != os.path.abspath(sol_p):
                    os.remove(op)
            st["best_cost"] = cost
            st["best_solver"] = label
            st["best_sol"] = sol_p
            st["chk_out"] = out
            if cost < bar:
                st["won"] = True
                st["verdict"] = "WON"
                win_p = f"{WINS}/WIN_prbac_{h10}_{cost}.sol"
                shutil.copy2(sol_p, win_p)
                for ow in glob.glob(f"{WINS}/WIN_prbac_{h10}_*.sol"):
                    if os.path.abspath(ow) != os.path.abspath(win_p):
                        os.remove(ow)
                st["best_sol"] = win_p
                log(f"  *** WON *** {h10} cost={cost} (bar={bar}, delta={cost-bar:+d}) via {label}")
            else:
                st["verdict"] = "HELD"
                log(f"  [BANK] {h10} BEST cost={cost} (bar={bar}, delta={cost-bar:+d}) via {label}")
            log(f"    chk.sh: {out}")
            save_state()
        return cost

    def run_ils(tag, secs, seed):
        if rem_s() < secs + 90:
            return
        rc4.write_v_lit(inc_plain, v_in)
        cleanup(v_out)
        rc, out, err, dt, to = run_cmd(
            [PRBAC_REV_ILS, inst, v_in, str(secs), str(seed), "3", "0", v_out],
            secs + 65.0, mem_mb=MEM_MB, omp_threads=1,
        )
        log(f"[{h10} {tag}] rc={rc} to={to} dt={dt:.1f}s tail={(out or '').strip()[-140:]}")
        if os.path.exists(v_out) and os.path.getsize(v_out) > 0:
            tmp_p = f"{WORK}/{h10}_ils_plain.sol"
            try:
                rc4.parse_any_to_plain(v_out, nv, tmp_p)
                cur_b = st["best_cost"]
                nc = chk_bank(tmp_p, tag)
                if nc < cur_b:
                    shutil.copy2(tmp_p, inc_plain)
            except Exception as e:
                log(f"[{h10} {tag}] parse/check err: {e}")
            finally:
                cleanup(tmp_p)

    def run_raw_cpsat(tag, secs, seed, mem_mb=7680):
        if rem_s() < 180:
            return None
        eff = min(float(secs), rem_s() - 120.0)
        cleanup(out_sol, f"{out_sol}.tmp")
        cur_b = st["best_cost"]
        log(f"[{h10} {tag}] START {eff:.0f}s, {WORKERS}t, seed={seed}, cur={cur_b}")
        rc, out, err, dt, to = run_cmd(
            [PY, "-u", "-c", RAW_CPSAT_SEEDED_TPL, inst, inc_plain, out_sol,
             str(nv), str(cur_b), str(eff), str(WORKERS), str(seed)],
            eff + 90.0, mem_mb=mem_mb, omp_threads=WORKERS,
        )
        last = (out or "").strip().splitlines()[-1] if (out or "").strip() else ""
        log(f"[{h10} {tag}] rc={rc} to={to} dt={dt:.1f}s | {last}")
        m_lb = re.search(r"lb=(\d+)", last)
        lb = int(m_lb[1]) if m_lb else None
        if lb is not None and (st["global_lb"] is None or lb > st["global_lb"]):
            st["global_lb"] = lb
            save_state()
        if os.path.exists(out_sol):
            nc = chk_bank(out_sol, tag)
            if nc < cur_b:
                shutil.copy2(out_sol, inc_plain)
        return lb

    try:
        rc4.parse_any_to_plain(seed_v, nv, inc_plain)
        start_cost = chk_bank(inc_plain, "final_seed")
        assert start_cost == bar, f"{h10}: start {start_cost} != bar {bar}"
        active_roles, inactive_roles = rc4.split_roles(inc_plain, nv, role_vars, role_soft_map)
        log(f"[{h10}] nv={nv:,} nh={nh:,} roles={len(role_vars)} act={len(active_roles)} inact={len(inactive_roles)} bar={bar}")

        red_proc = subprocess.Popen(
            [REDUCER_BIN, inst],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, preexec_fn=rc4.make_preexec(5120),
        )

        def do_reduce(free_set):
            with open(free_file, "w") as ff:
                ff.write(" ".join(map(str, sorted(free_set))) + "\n")
            red_proc.stdin.write(f"REDUCE {inc_plain} {free_file} {red_wcnf} {red_meta}\n")
            red_proc.stdin.flush()
            rl = red_proc.stdout.readline().strip()
            if not rl.startswith("REDUCED ok=1 "):
                return False, -1, -1, -1, rl
            rv = int(re.search(r"rem_vars=(\d+)", rl)[1])
            rh = int(re.search(r"rem_hard=(\d+)", rl)[1])
            rs = int(re.search(r"rem_soft=(\d+)", rl)[1])
            return True, rv, rh, rs, rl

        def run_red_cpsat(tag, secs, seed, worker_path=CPSAT_WORKER_2M2, mem_mb=MEM_MB):
            if rem_s() < 120:
                return None
            eff = min(float(secs), rem_s() - 90.0)
            cleanup(out_sol, f"{out_sol}.tmp")
            cur_b = st["best_cost"]
            rc, out, err, dt, to = run_cmd(
                [PY, "-u", worker_path, red_wcnf, red_meta, inc_plain, "0", str(cur_b),
                 str(eff), str(WORKERS), str(seed), out_sol],
                eff + 60.0, mem_mb=mem_mb, omp_threads=WORKERS,
            )
            last = (out or "").strip().splitlines()[-1] if (out or "").strip() else ""
            log(f"[{h10} {tag}] rc={rc} to={to} dt={dt:.1f}s | {last}")
            m_lb = re.search(r"lb=(\d+)", last)
            lb = int(m_lb[1]) if m_lb else None
            if os.path.exists(out_sol):
                nc = chk_bank(out_sol, tag)
                if nc < cur_b:
                    shutil.copy2(out_sol, inc_plain)
            return lb

        def run_red_highs(tag, secs, mem_mb=MEM_MB):
            if rem_s() < 120:
                return None
            eff = min(float(secs), rem_s() - 90.0)
            cleanup(out_sol, f"{out_sol}.tmp")
            cur_b = st["best_cost"]
            rc, out, err, dt, to = run_cmd(
                [PY, "-u", "-c", rc4.REDUCED_HIGHS_CODE, red_wcnf, red_meta, inc_plain, out_sol,
                 f"{LOGS}/{h10}_{tag}_highs.log", str(cur_b), str(eff), str(WORKERS)],
                eff + 70.0, mem_mb=mem_mb, omp_threads=WORKERS,
            )
            last = (out or "").strip().splitlines()[-1] if (out or "").strip() else ""
            log(f"[{h10} {tag}] rc={rc} to={to} dt={dt:.1f}s | {last}")
            m_lb = re.search(r"lb=(\d+)", last)
            lb = int(m_lb[1]) if m_lb else None
            if os.path.exists(out_sol):
                nc = chk_bank(out_sol, tag)
                if nc < cur_b:
                    shutil.copy2(out_sol, inc_plain)
            return lb

        try:
            ready = red_proc.stdout.readline().strip()
            log(f"[{h10} reducer] {ready}")

            if mode == "df26":
                # Wave 1: rk=0 CP-SAT 300s + HiGHS 240s -> p2b 6x90s -> ils 180s
                free0 = [v for v in all_vars if v not in role_var_set]
                ok, rv, rh, rs, rl = do_reduce(free0)
                log(f"[{h10} p1_rk0] {rl}")
                if ok and rv > 0 and rh <= 1_200_000:
                    st["p1a_lb"] = run_red_cpsat("p1a_cpsat_300s", 300, 202612301, CPSAT_WORKER_1M2)
                    st["p1b_lb"] = run_red_highs("p1b_highs_240s", 240)
                    save_state()

                rng = random.Random(20261230 + int(h10[:4], 16))
                for it, rk in enumerate([4, 6, 8, 10, 12, 16]):
                    if rem_s() < 300:
                        break
                    na = min(rk // 2, len(active_roles))
                    ni = min(rk - na, len(inactive_roles))
                    ch = set(rng.sample(active_roles, na)) | set(rng.sample(inactive_roles, ni))
                    free_set = [v for v in all_vars if (v not in role_var_set or v in ch)]
                    ok, rv, rh, rs, rl = do_reduce(free_set)
                    if not ok or rh > 1_200_000:
                        log(f"[{h10} p2b it={it}] skip rk={rk} rh={rh:,}")
                        continue
                    prev = st["best_cost"]
                    run_red_cpsat(f"p2b_it{it}_rk{rk}", 90, (202612301 + it * 409) & 0x7FFFFFFF, CPSAT_WORKER_1M2)
                    if st["best_cost"] < prev:
                        active_roles, inactive_roles = rc4.split_roles(inc_plain, nv, role_vars, role_soft_map)
                run_ils("p4_ils180_s777", 180, 777)

                # Wave 2: role-overlap clusters (all inactive + overlapping active, rh <= 1.8M) + raw CP-SAT 600s
                if st["best_cost"] >= bar and rem_s() > 600:
                    clusters, _ = build_role_overlap_clusters(inst, role_var_set, active_roles, n_clusters=3, cluster_size=22, seed=20261230)
                    for ci, cl in enumerate(clusters):
                        if rem_s() < 400:
                            break
                        ch = set(inactive_roles) | set(cl)
                        free_set = [v for v in all_vars if (v not in role_var_set or v in ch)]
                        ok, rv, rh, rs, rl = do_reduce(free_set)
                        log(f"[{h10} w2_cl{ci}] {rl}")
                        if ok and rh <= 1_800_000:
                            prev = st["best_cost"]
                            run_red_cpsat(f"w2_cl{ci}_cpsat", 300, 202612310 + ci, CPSAT_WORKER_2M2)
                            if ci < 2 and st["best_cost"] >= bar:
                                run_red_highs(f"w2_cl{ci}_highs", 300)
                            if st["best_cost"] < prev:
                                active_roles, inactive_roles = rc4.split_roles(inc_plain, nv, role_vars, role_soft_map)
                        if st["best_cost"] < bar:
                            break

            elif mode == "2a58":
                # Build exact 2-hop active-role overlap matrix
                clusters, ordered = build_role_overlap_clusters(inst, role_var_set, active_roles, n_clusters=6, cluster_size=18, seed=20261230)

                # Wave 1: 6 targeted clusters (all 20 inactive + 18 overlapping active, HiGHS 180s + CP-SAT 120s)
                for ci, cl in enumerate(clusters):
                    if st["best_cost"] < bar or rem_s() < 400:
                        break
                    ch = set(inactive_roles) | set(cl)
                    free_set = [v for v in all_vars if (v not in role_var_set or v in ch)]
                    ok, rv, rh, rs, rl = do_reduce(free_set)
                    log(f"[{h10} w1_cl{ci}] {rl}")
                    if not ok or rh > 1_600_000:
                        continue
                    prev = st["best_cost"]
                    run_red_highs(f"w1_cl{ci}_highs180", 180)
                    if st["best_cost"] >= bar:
                        run_red_cpsat(f"w1_cl{ci}_cpsat120", 120, 202612320 + ci, CPSAT_WORKER_2M2)
                    if st["best_cost"] < prev:
                        active_roles, inactive_roles = rc4.split_roles(inc_plain, nv, role_vars, role_soft_map)

                # Wave 2: 2 halves of active roles (42 + 43) + all 20 inactive (HiGHS 600s + CP-SAT 300s)
                if st["best_cost"] >= bar and rem_s() > 600:
                    mid = len(ordered) // 2
                    halves = [ordered[:mid], ordered[mid:]]
                    for hi, hl in enumerate(halves):
                        if st["best_cost"] < bar or rem_s() < 500:
                            break
                        ch = set(inactive_roles) | set(hl)
                        free_set = [v for v in all_vars if (v not in role_var_set or v in ch)]
                        ok, rv, rh, rs, rl = do_reduce(free_set)
                        log(f"[{h10} w2_half{hi}] {rl}")
                        if not ok or rh > 1_800_000:
                            continue
                        prev = st["best_cost"]
                        run_red_highs(f"w2_h{hi}_highs600", 600)
                        if st["best_cost"] >= bar:
                            run_red_cpsat(f"w2_h{hi}_cpsat300", 300, 202612330 + hi, CPSAT_WORKER_2M2)
                        if st["best_cost"] < prev:
                            active_roles, inactive_roles = rc4.split_roles(inc_plain, nv, role_vars, role_soft_map)

                # Wave 3a: All 105/105 roles free BCP-reduced isolated HiGHS MILP (600s)
                if st["best_cost"] >= bar and rem_s() > 500:
                    ok, rv, rh, rs, rl = do_reduce(all_vars)
                    log(f"[{h10} w3_all105_highs] {rl}")
                    if ok and rh <= 2_200_000:
                        lb_g = run_red_highs("w3_all105_highs600", 600, mem_mb=7680)
                        if lb_g is not None and (st["global_lb"] is None or lb_g > st["global_lb"]):
                            st["global_lb"] = lb_g
                            save_state()
                        if lb_g is not None and lb_g >= bar:
                            st["proven_opt"] = True
                            log(f"[{h10}] *** PROVEN OPTIMAL TIE *** global_lb={lb_g} >= bar={bar}")
        finally:
            try:
                if red_proc.poll() is None:
                    red_proc.stdin.write("QUIT\n"); red_proc.stdin.flush(); red_proc.wait(timeout=5)
            except Exception:
                try: red_proc.kill()
                except Exception: pass

        # Raw full-instance CP-SAT stages (outside reducer process)
        if mode == "df26" and st["best_cost"] >= bar and rem_s() > 400:
            prev = st["best_cost"]
            run_raw_cpsat("w2_raw_cpsat_600s", 600, 202612301, mem_mb=7680)
            if st["best_cost"] < prev:
                run_ils("w2_ils180_s1337", 180, 1337)
        elif mode == "2a58" and not st["proven_opt"]:
            if st["best_cost"] >= bar:
                for sd in (202612301, 202612302):
                    if st["best_cost"] < bar or rem_s() < 400:
                        break
                    run_raw_cpsat(f"w3_raw_cpsat_600s_{sd}", 600, sd, mem_mb=7168)
            if st["best_cost"] < bar:
                run_ils("polish_ils180_s777", 180, 777)
                run_raw_cpsat("polish_raw_cpsat_300s", 300, 202612399, mem_mb=7168)
    finally:
        cleanup(*tmp_all)
        st["elapsed_s"] = round(time.monotonic() - t_row, 1)
        save_state()
        log(f"=== RBAC {h10} DONE in {st['elapsed_s']/60:.1f}m: {st['verdict']} best={st['best_cost']} bar={bar} opt={st['proven_opt']} glb={st['global_lb']} solver={st['best_solver']} ===")


def run_bcp_lns_hybrid(row, st_dict, budget_s, tag="lns"):
    h10, inst, bar = row["h10"], row["inst"], row["bar"]
    eff_budget = min(float(budget_s), rem_s() - 180.0)
    if eff_budget < 120:
        log(f"[{h10} {tag}] skipped (eff_budget={eff_budget:.0f}s)")
        return
    log(f"[{h10} {tag}] START hybrid BCP-LNS 4t cur={st_dict['best_cost']} bar={bar} budget={eff_budget:.0f}s")

    inc_sol = f"{WORK}/{h10}_inc.sol"
    ver_sol = f"{WORK}/{h10}_ver.sol"
    free_file = f"{WORK}/{h10}_free.txt"
    red_wcnf = f"{WORK}/{h10}_red.wcnf"
    red_meta = f"{WORK}/{h10}_red.meta"
    out_sol = f"{WORK}/{h10}_out.sol"
    v_chk = f"{WORK}/{h10}_chk_v.sol"
    tmp_files = [inc_sol, ver_sol, free_file, red_wcnf, red_meta, out_sol, f"{out_sol}.tmp", v_chk]

    nv, nh, ns, _, soft_info = scan_wcnf_meta(inst)
    rc4.parse_any_to_plain(st_dict["best_sol"], nv, inc_sol)
    shutil.copy2(inc_sol, ver_sol)
    all_vars = list(range(1, nv + 1))

    red_proc = subprocess.Popen(
        [REDUCER_BIN, inst],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True, preexec_fn=make_preexec(5120, 1),
    )
    cur_best = st_dict["best_cost"]
    dirty = False
    last_ver = time.monotonic()
    drops = it = 0

    def flush(lbl):
        nonlocal dirty, last_ver, cur_best
        if not dirty:
            return
        try:
            rc4.write_v_lit(inc_sol, v_chk)
            vc, out_c = chk_sh(v_chk, inst, h10)
            if vc < st_dict["best_cost"]:
                sol_xz = f"{SOLS}/{h10}_{vc}.sol.xz"
                with open(v_chk, "rb") as fi, lzma.open(sol_xz, "wb", preset=1) as fo:
                    fo.write(fi.read())
                for op in glob.glob(f"{SOLS}/{h10}_*.sol.xz"):
                    if os.path.abspath(op) != os.path.abspath(sol_xz):
                        os.remove(op)
                st_dict["best_cost"] = vc
                st_dict["best_sol"] = sol_xz
                st_dict["best_solver"] = lbl
                st_dict["chk_out"] = out_c
                if vc < bar:
                    st_dict["won"] = True
                    st_dict["verdict"] = "WON"
                    win_xz = f"{WINS}/WIN_{row['family']}_{h10}_{vc}.sol.xz"
                    shutil.copy2(sol_xz, win_xz)
                    st_dict["best_sol"] = win_xz
                    log(f"  *** WON *** {h10} cost={vc} (bar={bar}, delta={vc-bar:+d}) via {lbl}")
                else:
                    st_dict["verdict"] = "IMPROVED"
                    log(f"  [BANK] {h10} IMPROVED cost={vc} (bar={bar}, delta={vc-bar:+d}) via {lbl}")
                log(f"    chk.sh: {out_c}")
                save_state()
            shutil.copy2(inc_sol, ver_sol)
            cur_best = min(cur_best, vc)
        except Exception as e:
            log(f"[{h10}] verify err {e}; reverting")
            shutil.copy2(ver_sol, inc_sol)
        dirty = False
        last_ver = time.monotonic()

    try:
        ready = red_proc.stdout.readline().strip()
        log(f"[{h10} reducer] nv={nv:,} nh={nh:,} ns={ns:,} | {ready}")
        if not ready.startswith("READY"):
            return
        rng = random.Random(row["seed_num"])
        fracs = [0.55, 0.65, 0.75, 0.85] if row["family"] == "planning-hplus" else [0.25, 0.40, 0.55, 0.75]
        f_idx = 0
        no_impr = 0
        t0 = time.monotonic()
        while (eff_budget - (time.monotonic() - t0)) >= 55 and rem_s() >= 200:
            vals = bytearray(nv + 1)
            for tok in open(inc_sol).read().split():
                lit = int(tok)
                if 1 <= abs(lit) <= nv:
                    vals[abs(lit)] = 1 if lit > 0 else 0
            bad_hi = [v for v, l, w in soft_info if w >= 10 and (vals[v] if l > 0 else 1 - vals[v]) == 0]
            bad_lo = [v for v, l, w in soft_info if w < 10 and (vals[v] if l > 0 else 1 - vals[v]) == 0]
            bad_all = bad_hi + bad_lo
            f_cur = fracs[f_idx]
            ok_red = False
            rv = rh = rs = -1
            for _ in range(6):
                target = max(400, int(nv * f_cur))
                free = set()
                if (it % 2) == 1 and bad_hi:
                    free.update(rng.sample(bad_hi, k=min(target, len(bad_hi))))
                    if len(free) < target:
                        free.update(rng.sample(bad_lo, k=min(target - len(free), len(bad_lo))))
                else:
                    free.update(rng.sample(bad_all, k=min(target, len(bad_all))))
                if len(free) < target:
                    if nv > 500_000:
                        while len(free) < target:
                            free.add(rng.randint(1, nv))
                    else:
                        rem_pool = [v for v in all_vars if v not in free]
                        free.update(rng.sample(rem_pool, k=min(target - len(free), len(rem_pool))))
                with open(free_file, "w") as ff:
                    ff.write(" ".join(map(str, sorted(free))) + "\n")
                red_proc.stdin.write(f"REDUCE {inc_sol} {free_file} {red_wcnf} {red_meta}\n")
                red_proc.stdin.flush()
                rline = red_proc.stdout.readline().strip()
                if rline.startswith("REDUCED ok=1 "):
                    rv = int(re.search(r"rem_vars=(\d+)", rline)[1])
                    rh = int(re.search(r"rem_hard=(\d+)", rline)[1])
                    rs = int(re.search(r"rem_soft=(\d+)", rline)[1])
                    if rh <= 1_050_000:
                        ok_red = True
                        break
                    f_cur *= 0.72
                else:
                    break
            if not ok_red or rv == 0 or rs == 0:
                f_idx = (f_idx + 1) % len(fracs)
                it += 1
                continue

            cleanup(out_sol, f"{out_sol}.tmp")
            use_highs = (row["family"] == "planning-hplus" and (it % 5) == 4 and rh <= 600_000)
            if use_highs:
                iter_s = min(60.0, max(15.0, eff_budget - (time.monotonic() - t0) - 15.0))
                rc, out, err, dt_it, to = run_cmd(
                    [PY, "-u", "-c", rc4.REDUCED_HIGHS_CODE, red_wcnf, red_meta, inc_sol, out_sol,
                     f"{LOGS}/{h10}_lns_highs.log", str(cur_best), str(iter_s), str(WORKERS)],
                    iter_s + 50.0, mem_mb=6144, omp_threads=WORKERS,
                )
                sname = "highs"
            else:
                iter_s = min(45.0, max(15.0, eff_budget - (time.monotonic() - t0) - 15.0))
                cb_bar = bar if cur_best >= bar else 0
                rc, out, err, dt_it, to = run_cmd(
                    [PY, "-u", CPSAT_WORKER_1M2, red_wcnf, red_meta, inc_sol, str(cb_bar), str(cur_best),
                     str(iter_s), str(WORKERS), str((row["seed_num"] + it * 7919) & 0x7FFFFFFF), out_sol],
                    iter_s + 45.0, mem_mb=6144, omp_threads=WORKERS,
                )
                sname = "cpsat"

            last_ln = (out or "").strip().splitlines()[-1] if (out or "").strip() else ""
            m_obj = re.search(r"best_obj=(\d+)", last_ln)
            new_obj = int(m_obj[1]) if (m_obj and os.path.exists(out_sol)) else cur_best
            if os.path.exists(out_sol) and new_obj < cur_best:
                shutil.copy2(out_sol, inc_sol)
                log(f"[{h10} {tag} it={it} {sname}] DROP {cur_best}->{new_obj} (bar={bar}, {new_obj-bar:+d}) f={f_cur:.3f} rv={rv} rh={rh:,} dt={dt_it:.1f}s")
                cur_best = new_obj
                drops += 1
                dirty = True
                no_impr = 0
                f_idx = 0
                if cur_best < bar or (time.monotonic() - last_ver) >= 180.0:
                    flush(f"{tag}_{sname}_it{it}")
            else:
                no_impr += 1
                if it % 8 == 0:
                    log(f"[{h10} {tag} it={it} {sname}] hold best={cur_best} f={f_cur:.3f} rv={rv} rh={rh:,} dt={dt_it:.1f}s")
                if dirty and (time.monotonic() - last_ver) >= 180.0:
                    flush(f"{tag}_it{it}")
                if no_impr > 0 and no_impr % 15 == 0:
                    f_idx = (f_idx + 1) % len(fracs)
            it += 1
        flush(f"{tag}_end")
        log(f"[{h10} {tag}] DONE it={it} drops={drops} best={cur_best}")
    finally:
        try:
            if red_proc.poll() is None:
                red_proc.stdin.write("QUIT\n"); red_proc.stdin.flush(); red_proc.wait(timeout=5)
        except Exception:
            try: red_proc.kill()
            except Exception: pass
        cleanup(*tmp_files)


def run_stage2_p3():
    log("\n==================== STAGE 2: P3 planning-hplus (3 XL rows, 4 cores) ====================")
    p3_rows = [
        {"h10": "4b9e7e29e8", "family": "planning-hplus", "bar": 1577, "old": 1644, "cap": 4500, "seed_num": 202612301,
         "inst": f"{ZENODO}/4b9e7e29e839a6d91220e23389c31c78.wcnf.xz",
         "seed": f"{SCANS}/2026-12-28-charlie-overnight-2core/sols/4b9e7e29e8_1644.sol.xz"},
        {"h10": "f5dcd9a905", "family": "planning-hplus", "bar": 1073, "old": 1595, "cap": 4500, "seed_num": 202612303,
         "inst": f"{ZENODO}/f5dcd9a9055a26ff73f99893be3864c1.wcnf.xz",
         "seed": f"{SCANS}/2026-12-29-charlie-overnight-4core/sols/f5dcd9a905_1595.sol.xz"},
        {"h10": "8cfca9608b", "family": "planning-hplus", "bar": 1441, "old": 1697, "cap": 3600, "seed_num": 202612302,
         "inst": f"{ZENODO}/8cfca9608b885a1000bc526ea46905c8.wcnf.xz",
         "seed": f"{SCANS}/2026-12-29-charlie-overnight-4core/sols/8cfca9608b_1697.sol.xz"},
    ]
    for r in p3_rows:
        if rem_s() < 300:
            log(f"[P3 {r['h10']}] skipped (low remaining time)")
            break
        st = {"h10": r["h10"], "family": r["family"], "bar": r["bar"], "old": r["old"],
              "best_cost": r["old"], "best_sol": r["seed"], "won": False, "verdict": "HELD",
              "best_solver": "seed", "chk_out": ""}
        STATE["stage2_p3"][r["h10"]] = st
        save_state()
        bud = min(float(r["cap"]), max(0.0, rem_s() - (1800.0 if rem_s() > 9000.0 else 300.0)))
        run_bcp_lns_hybrid(r, st, bud, tag="p3_hybrid")
        save_state()


def run_stage3_3c08():
    if rem_s() < 600:
        log("[Stage 3] skipped (remaining time < 600s)")
        return
    log("\n==================== STAGE 3: 3c08f86d04 (overcommitted-scheduling, 4 cores) ====================")
    r = {"h10": "3c08f86d04", "family": "overcommitted-scheduling", "bar": 414, "old": 945, "seed_num": 202612309,
         "inst": f"{ZENODO}/3c08f86d04f344a22d45b57be20c12cd.wcnf.xz",
         "seed": f"{SCANS}/2026-12-29-charlie-overnight-4core/sols/3c08f86d04_945.sol.xz"}
    st = {"h10": r["h10"], "family": r["family"], "bar": r["bar"], "old": r["old"],
          "best_cost": r["old"], "best_sol": r["seed"], "won": False, "verdict": "HELD",
          "best_solver": "seed", "chk_out": ""}
    STATE["stage3"]["3c08f86d04"] = st
    save_state()
    run_bcp_lns_hybrid(r, st, max(120.0, rem_s() - 240.0), tag="s3_lns")
    save_state()


def main():
    for d in (WORK, LOGS, SOLS, WINS):
        os.makedirs(d, exist_ok=True)
    STATE["started_utc"] = now_s()
    save_state()
    log("=== START OVERNIGHT 4-CORE RUN (deadline 09:10 Israel / 07:10Z, Telegram SILENT) ===")

    # Stage 1: Loop on the 3 reclaim rows
    try:
        run_stage1_rail_e261()
    except Exception as e:
        log(f"[ERROR Stage 1 e261b085f6] {type(e).__name__}: {e}")
        STATE["stage1"].setdefault("e261b085f6", {})["error"] = f"{type(e).__name__}: {e}"
        save_state()

    for args in [
        ("df26d31e58", 200936, 201000, f"{SCANS}/2026-12-27-andy-joey/clip6/rbac/df26d31e58185b81685282dfafde1bee.wcnf.xz",
         f"{SCANS}/2026-12-27-joey-pi/clip6/rbac/df26d31e58_r1.v", (5000, 7609), "df26"),
        ("2a583f314a", 36872, 36872, f"{SCANS}/2026-12-29-andy-reclaims/rbac/2a583f314a935d580e4e6c9aa4600640.wcnf.xz",
         f"{SCANS}/2026-12-29-charlie-rbac3-shot2/wins/WIN_prbac_2a583f314a_36872.sol", (526, 1045), "2a58"),
    ]:
        if rem_s() < 300:
            break
        try:
            run_rbac_row_escalating(*args)
        except Exception as e:
            log(f"[ERROR Stage 1 {args[0]}] {type(e).__name__}: {e}")
            STATE["stage1"].setdefault(args[0], {})["error"] = f"{type(e).__name__}: {e}"
            save_state()

    # Stage 2: P3 planning-hplus
    try:
        run_stage2_p3()
    except Exception as e:
        log(f"[ERROR Stage 2 P3] {type(e).__name__}: {e}")
        save_state()

    # Stage 3: 3c08f86d04 (if time permits)
    try:
        run_stage3_3c08()
    except Exception as e:
        log(f"[ERROR Stage 3 3c08] {type(e).__name__}: {e}")
        save_state()

    log("=== OVERNIGHT 4-CORE RUN COMPLETE ===")


if __name__ == "__main__":
    main()
