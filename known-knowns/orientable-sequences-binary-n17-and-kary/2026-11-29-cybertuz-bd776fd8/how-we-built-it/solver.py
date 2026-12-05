"""Max-period orientable sequence OS_k(n) via ILP on the de Bruijn graph B(k,n).

Model (PREREG runs/2026-11-27-1739, criterion from bank/targets.json verbatim):
  vertices = non-palindromic length-n strings over alphabet {0..k-1}
  edge u->v iff suffix_{n-1}(u) == prefix_{n-1}(v)
  select a set of edges forming vertex-disjoint cycles s.t. at most one of
  {w, rev(w)} is selected; maximize the number of selected vertices (= period).

Binary edge vars y[u,v]; x_w is expressed directly as the in-degree sum of w
(x is determined by y). Pair constraint on in-degree sums. Lazy subtour
elimination: after each MIP solve, decompose the support into cycles and cut
every cycle except the longest with an edge-exit constraint.

Output: the cyclic sequence s (v_0 followed by the last symbol of each
subsequent vertex) plus stats. Independent verification is done by
orientable_checker.py (bank's method, written separately).
"""
import sys, time, json, random
from collections import defaultdict
import highspy


def rev_str(s, k):
    return s[::-1]


def is_pal(s):
    return s == s[::-1]


def build_graph(k, n):
    """Return (verts, succ) where verts is a list of non-palindromic strings
    and succ maps vertex -> list of successor vertices (both non-pal)."""
    pal_clear = k ** ((n + 1) // 2)
    verts = []
    for i in range(k ** n):
        # decode
        s = []
        x = i
        for _ in range(n):
            s.append(x % k)
            x //= k
        s = s[::-1]
        t = s[::-1]
        if s == t:
            continue
        verts.append(''.join(map(str, s)))
    vset = set(verts)
    succ = {}
    m = k ** (n - 1)
    for u in verts:
        suf = u[1:]
        outs = []
        for c in range(k):
            v = suf + str(c)
            if v in vset:
                outs.append(v)
        succ[u] = outs
    return verts, succ


def try_merge_cycles(cycles, succ, edge_id):
    """Greedily splice cycles into one: if u in C1, v in C2 and edges u->v,
    v->u' (u' = succ of v in C2) and v' = succ of u in C1, wait — splice:
    pick edge u->v (u in C1, v in C2) with u's successor u' in C1 and v's
    successor v' in C2; require edges u'->v' to splice C2 in after u'.
    Returns single cycle or None."""
    cycles = [list(c) for c in cycles]
    while len(cycles) > 1:
        merged = False
        for i in range(len(cycles)):
            for j in range(len(cycles)):
                if i == j:
                    continue
                C1, C2 = cycles[i], cycles[j]
                pos1 = {v: idx for idx, v in enumerate(C1)}
                pos2 = {v: idx for idx, v in enumerate(C2)}
                for a_idx, u in enumerate(C1):
                    up = C1[(a_idx + 1) % len(C1)]
                    for b_idx, v in enumerate(C2):
                        vp = C2[(b_idx + 1) % len(C2)]
                        # splice ...u -> v ... vp -> up ... : need edges (u,v)
                        # and (vp,up)  [panel 3: the old (up,vp) test was wrong
                        # and unreachable — dead code with a latent bug]
                        if (u, v) in edge_id and (vp, up) in edge_id:
                            # splice: ... u -> v ... vp -> up ... (rest of C1)
                            newC = C1[:a_idx + 1] + C2[b_idx + 1:] + C2[:b_idx + 1] + C1[a_idx + 1:]
                            for kk in sorted((i, j), reverse=True):
                                cycles.pop(kk)
                            cycles.append(newC)
                            merged = True
                            break
                    if merged:
                        break
                if merged:
                    break
            if merged:
                break
        if not merged:
            return None
    return cycles[0]


def solve_ilp(k, n, time_limit=300.0, mip_gap=0.0, verbose=True, seed=0,
              win_target=None, wall_budget=None):
    """Returns dict: period (or None), sequence, bound, stats.
    If win_target is set, stop early (proven_optimal=False) once a valid
    single cycle of length >= win_target is found.
    If wall_budget (seconds) is set, the whole call stops at that deadline
    and returns the longest valid single cycle found so far
    (status='deadline', proven_optimal=False)."""
    t0 = time.time()
    verts, succ = build_graph(k, n)
    V = len(verts)
    pred = defaultdict(list)
    for u, outs in succ.items():
        for v in outs:
            pred[v].append(u)
    E = sum(len(o) for o in succ.values())
    if verbose:
        print(f"[{k},{n}] vertices={V} edges={E}", flush=True)

    h = highspy.Highs()
    h.setOptionValue('output_flag', verbose)
    h.setOptionValue('time_limit', float(time_limit))
    h.setOptionValue('mip_rel_gap', float(mip_gap))
    h.setOptionValue('random_seed', seed)
    # leave headroom for the user's own CPU-heavy workload on this machine
    h.setOptionValue('threads', 6)

    # edge variables
    edge_id = {}
    eidx = 0
    for u, outs in succ.items():
        for v in outs:
            edge_id[(u, v)] = eidx
            eidx += 1
    NE = eidx
    for i in range(NE):
        h.addVariable(lb=0, ub=1, obj=0.0, type=highspy.HighsVarType.kInteger, name=f"y{i}")
    # x_w helper vars (continuous, determined by y); indices are sequential
    x_id = {}
    for w in verts:
        x_id[w] = eidx
        h.addVariable(lb=0, ub=1, obj=1.0, type=highspy.HighsVarType.kContinuous, name=f"x:{w}")
        eidx += 1

    # x_w = in-degree of w ; out-degree of w = x_w (forces pure cycles)
    inf = 1e30
    for w in verts:
        inds = [edge_id[(u, w)] for u in pred[w]]
        h.addRow(0.0, 0.0, len(inds) + 1,
                 [x_id[w]] + inds, [1.0] + [-1.0] * len(inds))
        outs = [edge_id[(w, v)] for v in succ[w]]
        h.addRow(0.0, 0.0, len(outs) + 1,
                 [x_id[w]] + outs, [1.0] + [-1.0] * len(outs))
    # pair constraint: x_w + x_rev(w) <= 1, add once per pair
    added = set()
    npair = 0
    for w in verts:
        r = w[::-1]
        if r in x_id and (w, r) not in added and (r, w) not in added:
            added.add((w, r))
            h.addRow(-inf, 1.0, 2, [x_id[w], x_id[r]], [1.0, 1.0])
            npair += 1
    h.changeObjectiveSense(highspy.ObjSense.kMaximize)
    if verbose:
        print(f"[{k},{n}] pair constraints={npair}", flush=True)

    added_cuts = 0
    best = None
    best_cycle = []
    deadline = (time.time() + wall_budget) if wall_budget else None
    it = 0
    while True:
        it += 1
        solve_tl = time_limit
        if deadline is not None:
            remaining = deadline - time.time()
            if remaining <= 0:
                seq = cycle_to_sequence(best_cycle, k, n) if best_cycle else None
                if verbose:
                    print(f"[{k},{n}] DEADLINE: best single cycle={len(best_cycle)} "
                          f"cuts={added_cuts} secs={time.time()-t0:.1f}", flush=True)
                return dict(period=len(best_cycle) if best_cycle else None,
                            sequence=seq, status='deadline', iters=it,
                            cuts=added_cuts, secs=time.time() - t0,
                            proven_optimal=False)
            solve_tl = min(time_limit, remaining)
        h.setOptionValue('time_limit', float(solve_tl))
        h.run()
        st = h.getModelStatus()
        status = h.modelStatusToString(st)
        sol = h.getSolution()
        if not sol.value_valid:
            if verbose:
                print(f"[{k},{n}] iter {it}: no solution ({status})", flush=True)
            if best_cycle:
                seq = cycle_to_sequence(best_cycle, k, n)
                return dict(period=len(best_cycle), sequence=seq,
                            status='deadline_no_solve', iters=it,
                            cuts=added_cuts, secs=time.time() - t0,
                            proven_optimal=False)
            return dict(period=None, sequence=None, status=status, iters=it,
                        cuts=added_cuts, secs=time.time() - t0,
                        proven_optimal=False)
        yval = sol.col_value
        # extract functional graph on selected vertices
        out_edge = {}
        for (u, v), ei in edge_id.items():
            if yval[ei] > 0.5:
                if u in out_edge:
                    raise RuntimeError('degree violation in support')
                out_edge[u] = v
        # decompose into cycles
        color = {}
        cycles = []
        for start in out_edge:
            if start in color:
                continue
            path = []
            pos = {}
            cur = start
            while cur is not None and cur in out_edge and cur not in color:
                if cur in pos:
                    cycles.append(path[pos[cur]:])
                    for x in path:
                        color[x] = 1
                    break
                pos[cur] = len(path)
                path.append(cur)
                cur = out_edge[cur]
            else:
                # ran into already-colored node: mark path colored (shouldn't happen with binary y)
                for x in path:
                    color[x] = 1
        if len(cycles) <= 1:
            cyc = max(cycles, key=len) if cycles else []
            seq = cycle_to_sequence(cyc, k, n)
            obj = h.getObjectiveValue()
            bound = h.getInfo().mip_dual_bound
            if verbose:
                print(f"[{k},{n}] DONE iter {it}: period={len(cyc)} obj={obj} bound={bound} "
                      f"cuts={added_cuts} secs={time.time()-t0:.1f} status={status}", flush=True)
            return dict(period=len(cyc), sequence=seq, obj=obj, bound=bound,
                        status=status, iters=it, cuts=added_cuts,
                        secs=time.time() - t0, proven_optimal=(status == 'Optimal'))
        if len(cycles[0]) > len(best_cycle):
            best_cycle = cycles[0]
        # try to merge the support cycles into one (a merged cycle keeps the
        # same vertex set, so it satisfies the pair constraint a fortiori)
        merged = try_merge_cycles(cycles, succ, edge_id)
        if merged is not None and (win_target is None or len(merged) >= win_target):
            seq = cycle_to_sequence(merged, k, n)
            if verbose:
                print(f"[{k},{n}] MERGED iter {it}: period={len(merged)} "
                      f"cuts={added_cuts} secs={time.time()-t0:.1f}", flush=True)
            return dict(period=len(merged), sequence=seq,
                        obj=h.getObjectiveValue(), bound=h.getInfo().mip_dual_bound,
                        status=status, iters=it, cuts=added_cuts,
                        secs=time.time() - t0, proven_optimal=False)
        if win_target is not None and len(cycles[0]) >= win_target:
            seq = cycle_to_sequence(cycles[0], k, n)
            if verbose:
                print(f"[{k},{n}] WIN-CYCLE iter {it}: period={len(cycles[0])}", flush=True)
            return dict(period=len(cycles[0]), sequence=seq,
                        obj=h.getObjectiveValue(), bound=h.getInfo().mip_dual_bound,
                        status=status, iters=it, cuts=added_cuts,
                        secs=time.time() - t0, proven_optimal=False)
        # add connectivity cuts for all but the longest cycle.
        # Valid form (panel 3, defect D2): sum_{edges leaving S} y >=
        # x_{w0} - sum_{u in S \ {w0}} x_u. The naive conditional form
        # (>= x_{w0} alone) would wrongly cut off a solution that coincides
        # exactly with cycle S when |S| is optimal; the extra terms keep the
        # cut off only when S is a proper subset of a larger selected cover.
        cycles.sort(key=len, reverse=True)
        for cyc in cycles[1:]:
            S = set(cyc)
            rows_i, rows_v = [], []
            for u in S:
                for v in succ[u]:
                    if v not in S:
                        rows_i.append(edge_id[(u, v)])
                        rows_v.append(1.0)
            w0 = cyc[0]
            # rows_i is empty only if S is closed under succ (impossible for
            # k >= 3: every vertex has >= k-1 >= 2 non-pal successors and the
            # cycle uses one). If it ever happens, fail loud rather than cut
            # off feasible single-cycle solutions.
            assert rows_i, 'closed subtour S: conditional cut undefined'
            others = [x_id[u] for u in S if u != w0]
            h.addRow(0.0, inf, len(rows_i) + 1 + len(others),
                     rows_i + [x_id[w0]] + others,
                     rows_v + [-1.0] + [1.0] * len(others))
            added_cuts += 1
        if verbose and it % 10 == 0:
            print(f"[{k},{n}] iter {it}: {len(cycles)} cycles, longest={len(cycles[0])}, "
                  f"cuts={added_cuts}, t={time.time()-t0:.0f}s", flush=True)


def cycle_to_sequence(cyc, k, n):
    """cycle = list of vertices v_0..v_{p-1} with edge v_i -> v_{i+1 mod p}.
    s[i] = v_i[0] (= last char of v_{i-1}), so s has length p and its cyclic
    n-windows are exactly the cycle's vertices."""
    s = ''.join(v[0] for v in cyc)
    assert len(s) == len(cyc)
    return s


def sequence_to_cycle(s, k, n):
    """Inverse of cycle_to_sequence: p = len(s), w_i = s[i..i+n-1] cyclic."""
    p = len(s)
    return [''.join(s[(i + j) % p] for j in range(n)) for i in range(p)]


if __name__ == '__main__':
    k, n = int(sys.argv[1]), int(sys.argv[2])
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 300.0
    r = solve_ilp(k, n, time_limit=tl)
    out = dict(k=k, n=n, period=r['period'], sequence=r.get('sequence'),
               status=r['status'], iters=r['iters'], cuts=r['cuts'],
               secs=round(r['secs'], 1))
    print(json.dumps(out))
