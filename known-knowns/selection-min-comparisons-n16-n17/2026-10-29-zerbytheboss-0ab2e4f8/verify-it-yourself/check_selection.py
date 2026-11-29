#!/usr/bin/env python3
"""Independent clean-room verifier for acyclic Rust selection decision graphs.

Written from the mathematical definition of comparison-based selection DAGs
using only the Python standard library. Validates all four n=18 certificates
(ranks 6, 7, 8, and 9) without consulting doc-comment relation hints:
  1. Parses constants (N, I), run() entrypoint, and every select_* function.
  2. Verifies reachability from root select_0, zero incoming calls to root,
     and strict acyclicity (DAG) of the call graph.
  3. Propagates transitive partial-order bitmasks in topological order,
     intersecting incoming preconditions across all call sites of each node.
  4. Checks every branch comparison compares incomparable elements, every
     discarded element is provably out of rank range, callee ranks match
     (caller_rank - discarded_below), and leaf returns have exact rank.
  5. Computes the exact maximum comparison depth across all DAG paths and
     confirms it matches the certified worst-case bound.
"""

from __future__ import annotations

import gzip
import os
import re
import sys
from collections import deque

IDENT_RE = re.compile(r"^[a-z][a-z0-9_]*$")
CONST_RE = re.compile(r"^pub\s+const\s+(N|I)\s*:\s*usize\s*=\s*(\d+)\s*;$", re.M)
RUN_RE = re.compile(
    r"pub\s+fn\s+run\(\s*input\s*:\s*\[usize;\s*(\d+)\]\s*\)\s*->\s*usize\s*\{\s*(select_\d+)\(input\)\s*\}",
    re.S,
)
FN_HEADER_RE = re.compile(
    r"(?:^///\s*n\s*=\s*(\d+)(?:\s*,\s*i\s*=\s*(\d+))?[^\n]*\n)?"
    r"^fn\s+(select_\d+)\(\s*\[([^\]]*)\]\s*:\s*\[usize;\s*(\d+)\]\s*\)\s*->\s*usize\s*\{\n"
    r"(.*?)\n\}",
    re.M | re.S,
)


def _split_names(raw: str) -> list[str]:
    cleaned = raw.strip().strip("()")
    if not cleaned:
        return []
    parts = [tok.strip() for tok in cleaned.split(",")]
    for tok in parts:
        if not IDENT_RE.match(tok):
            raise ValueError(f"Invalid identifier: {tok!r}")
    return parts


def _parse_action(stmt: str) -> tuple:
    m_call = re.fullmatch(r"(select_\d+)\(\s*\[([^\]]*)\]\s*\)", stmt)
    if m_call:
        return ("call", m_call.group(1), _split_names(m_call.group(2)))
    if IDENT_RE.match(stmt):
        return ("ret", stmt)
    raise ValueError(f"Unrecognized statement: {stmt!r}")


def parse_decision_graph(source: str) -> tuple[dict, str, dict[str, int]]:
    consts = {k: int(v) for k, v in CONST_RE.findall(source)}
    m_run = RUN_RE.search(source)
    if not m_run:
        raise ValueError("Missing pub fn run(input: [usize; N]) -> usize")
    run_n, root = int(m_run.group(1)), m_run.group(2)
    if consts.get("N") != run_n:
        raise ValueError(f"N constant {consts.get('N')} != run arity {run_n}")

    declared_fns = re.findall(r"^fn\s+(select_\d+)\b", source, re.M)
    funcs: dict[str, dict] = {}
    for m in FN_HEADER_RE.finditer(source):
        doc_n, doc_i, fname, raw_params, raw_arity, raw_body = m.groups()
        params = _split_names(raw_params)
        arity = int(raw_arity)
        if len(params) != arity or len(set(params)) != arity:
            raise ValueError(f"{fname}: parameter arity/uniqueness mismatch")
        if doc_n is not None and int(doc_n) != arity:
            raise ValueError(f"{fname}: doc n={doc_n} != arity {arity}")
        rank = int(doc_i) if doc_i is not None else 0
        lines = [ln.strip() for ln in raw_body.splitlines() if ln.strip()]
        if len(lines) == 1:
            node = {"params": params, "rank": rank, "cmp": None, "edges": [(_parse_action(lines[0]), {})]}
        elif len(lines) == 5:
            m_if = re.fullmatch(r"if\s+([a-z][a-z0-9_]*)\s*<\s*([a-z][a-z0-9_]*)\s*\{", lines[0])
            if not m_if or lines[2] != "} else {" or lines[4] != "}":
                raise ValueError(f"{fname}: malformed if/else block")
            node = {
                "params": params,
                "rank": rank,
                "cmp": (m_if.group(1), m_if.group(2)),
                "edges": [(_parse_action(lines[1]), {}), (_parse_action(lines[3]), {})],
            }
        elif len(lines) == 6:
            m_let = re.fullmatch(
                r"let\s+(\([^)]+\)|[a-z][a-z0-9_]*)\s*=\s*if\s+([a-z][a-z0-9_]*)\s*<\s*([a-z][a-z0-9_]*)\s*\{",
                lines[0],
            )
            if not m_let or lines[2] != "} else {" or lines[4] != "};":
                raise ValueError(f"{fname}: malformed let-if block")
            lhs = _split_names(m_let.group(1))
            t_vals = _split_names(lines[1])
            e_vals = _split_names(lines[3])
            if not (len(lhs) == len(t_vals) == len(e_vals)):
                raise ValueError(f"{fname}: tuple binding length mismatch")
            after = _parse_action(lines[5])
            node = {
                "params": params,
                "rank": rank,
                "cmp": (m_let.group(2), m_let.group(3)),
                "edges": [(after, dict(zip(lhs, t_vals))), (after, dict(zip(lhs, e_vals)))],
            }
        else:
            raise ValueError(f"{fname}: unsupported body line count {len(lines)}")
        funcs[fname] = node

    if len(funcs) != len(declared_fns):
        raise ValueError(f"Parsed {len(funcs)} functions but file declares {len(declared_fns)}")
    if root not in funcs:
        raise ValueError(f"Root function {root} missing")
    return funcs, root, consts


def _add_order_edge(above: list[int], below: list[int], lo: int, hi: int) -> None:
    """Record lo < hi and compute transitive closure over bitmasks."""
    lo_and_pred = below[lo] | (1 << lo)
    hi_and_succ = above[hi] | (1 << hi)
    mask_lo = lo_and_pred
    while mask_lo:
        lsb = mask_lo & -mask_lo
        u = lsb.bit_length() - 1
        above[u] |= hi_and_succ
        mask_lo ^= lsb
    mask_hi = hi_and_succ
    while mask_hi:
        lsb = mask_hi & -mask_hi
        v = lsb.bit_length() - 1
        below[v] |= lo_and_pred
        mask_hi ^= lsb


def _popcount(x: int) -> int:
    return x.bit_count() if hasattr(x, "bit_count") else bin(x).count("1")


def verify_graph(path: str, expected_n: int, expected_i1: int, expected_worst: int) -> dict[str, int]:
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", encoding="ascii") as fh:
        source = fh.read()

    funcs, root, consts = parse_decision_graph(source)
    if consts.get("N") != expected_n:
        raise ValueError(f"{path}: N={consts.get('N')} != {expected_n}")
    if consts.get("I") != expected_i1 - 1:
        raise ValueError(f"{path}: I={consts.get('I')} != {expected_i1 - 1}")
    if funcs[root]["rank"] != expected_i1 - 1:
        raise ValueError(f"{path}: root rank {funcs[root]['rank']} != {expected_i1 - 1}")

    # Reachability and DAG acyclicity check
    adj: dict[str, list[str]] = {fn: [] for fn in funcs}
    indeg: dict[str, int] = {fn: 0 for fn in funcs}
    for fn, node in funcs.items():
        for act, _ in node["edges"]:
            if act[0] == "call":
                callee = act[1]
                if callee not in funcs:
                    raise ValueError(f"{fn}: calls undefined {callee}")
                adj[fn].append(callee)
                indeg[callee] += 1
    if indeg[root] != 0:
        raise ValueError(f"Root {root} has non-zero in-degree {indeg[root]}")

    # Topological order via Kahn's algorithm from reachable subgraph
    seen = {root}
    q_reach = deque([root])
    while q_reach:
        u = q_reach.popleft()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                q_reach.append(v)
    if len(seen) != len(funcs):
        unreachable = sorted(set(funcs) - seen)
        raise ValueError(f"Unreachable functions present: {unreachable[:5]}")

    rem_in = dict(indeg)
    topo: list[str] = []
    q_topo = deque([root])
    while q_topo:
        u = q_topo.popleft()
        topo.append(u)
        for v in adj[u]:
            rem_in[v] -= 1
            if rem_in[v] == 0:
                q_topo.append(v)
    if len(topo) != len(funcs):
        raise ValueError("Call graph contains a cycle")

    # Forward poset propagation with strict intersection across callers
    pre_above: dict[str, list[int] | None] = {fn: None for fn in funcs}
    pre_below: dict[str, list[int] | None] = {fn: None for fn in funcs}
    pre_above[root] = [0] * expected_n
    pre_below[root] = [0] * expected_n

    node_depth_parts: dict[str, list[str | tuple]] = {}
    for fn in topo:
        node = funcs[fn]
        params = node["params"]
        m = len(params)
        r = node["rank"]
        p_idx = {name: idx for idx, name in enumerate(params)}
        ab = pre_above[fn]
        bl = pre_below[fn]
        if ab is None or bl is None:
            raise ValueError(f"{fn}: missing precondition")

        if node["cmp"] is None:
            branches = [(list(ab), list(bl), node["edges"][0])]
        else:
            x_name, y_name = node["cmp"]
            if x_name not in p_idx or y_name not in p_idx:
                raise ValueError(f"{fn}: comparison variables {x_name}, {y_name} not in params")
            x, y = p_idx[x_name], p_idx[y_name]
            if x == y:
                raise ValueError(f"{fn}: self-comparison {x_name}")
            if ((ab[x] >> y) & 1) or ((ab[y] >> x) & 1):
                raise ValueError(f"{fn}: redundant comparison {x_name} vs {y_name}")
            ab_t, bl_t = list(ab), list(bl)
            _add_order_edge(ab_t, bl_t, x, y)
            ab_e, bl_e = list(ab), list(bl)
            _add_order_edge(ab_e, bl_e, y, x)
            branches = [(ab_t, bl_t, node["edges"][0]), (ab_e, bl_e, node["edges"][1])]

        callees_or_leaf: list[tuple] = []
        for b_ab, b_bl, (act, bind) in branches:
            if act[0] == "ret":
                ret_name = bind.get(act[1], act[1])
                if ret_name not in p_idx:
                    raise ValueError(f"{fn}: return variable {ret_name} not in params")
                rp = p_idx[ret_name]
                n_below = _popcount(b_bl[rp])
                n_above = _popcount(b_ab[rp])
                if n_below != r or n_above != m - 1 - r:
                    raise ValueError(
                        f"{fn}: leaf {ret_name} has ({n_below} below, {n_above} above), expected ({r}, {m - 1 - r})"
                    )
                callees_or_leaf.append(("ret",))
            else:
                g = act[1]
                g_params = funcs[g]["params"]
                arg_indices = []
                for arg in act[2]:
                    actual = bind.get(arg, arg)
                    if actual not in p_idx:
                        raise ValueError(f"{fn}: call arg {actual} not in params")
                    arg_indices.append(p_idx[actual])
                if len(arg_indices) != len(g_params) or len(set(arg_indices)) != len(arg_indices):
                    raise ValueError(f"{fn}: invalid argument list for call to {g}")
                arg_set = set(arg_indices)
                dropped_below = 0
                for elem in range(m):
                    if elem in arg_set:
                        continue
                    elem_below = _popcount(b_bl[elem])
                    elem_above = _popcount(b_ab[elem])
                    if elem_above >= m - r:
                        dropped_below += 1
                    elif elem_below >= r + 1:
                        pass
                    else:
                        raise ValueError(
                            f"{fn}: drops {params[elem]} which may still have rank {r} "
                            f"(below={elem_below}, above={elem_above}, m={m})"
                        )
                expected_callee_rank = r - dropped_below
                if funcs[g]["rank"] != expected_callee_rank:
                    raise ValueError(
                        f"{fn}: callee {g} rank {funcs[g]['rank']} != expected {expected_callee_rank}"
                    )

                k = len(arg_indices)
                proj_ab = [0] * k
                proj_bl = [0] * k
                for i_pos, a_i in enumerate(arg_indices):
                    for j_pos, a_j in enumerate(arg_indices):
                        if (b_ab[a_i] >> a_j) & 1:
                            proj_ab[i_pos] |= 1 << j_pos
                            proj_bl[j_pos] |= 1 << i_pos
                if pre_above[g] is None:
                    pre_above[g] = proj_ab
                    pre_below[g] = proj_bl
                else:
                    cur_ab = pre_above[g]
                    cur_bl = pre_below[g]
                    assert cur_bl is not None
                    for idx_k in range(k):
                        cur_ab[idx_k] &= proj_ab[idx_k]
                        cur_bl[idx_k] &= proj_bl[idx_k]
                callees_or_leaf.append(("call", g))
        node_depth_parts[fn] = callees_or_leaf

    # Compute worst-case depth backward in reverse topological order
    depth: dict[str, int] = {}
    for fn in reversed(topo):
        step = 1 if funcs[fn]["cmp"] is not None else 0
        branch_max = 0
        for item in node_depth_parts[fn]:
            if item[0] == "call":
                branch_max = max(branch_max, depth[item[1]])
        depth[fn] = step + branch_max

    worst = depth[root]
    if worst != expected_worst:
        raise ValueError(f"{path}: worst-case comparisons {worst} != expected {expected_worst}")
    return {"functions": len(funcs), "worst": worst}


def main() -> int:
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cert_dir = os.path.join(base, "object")
    targets = [
        ("select_6th_of_18_31cmp.rs", 18, 6, 31),
        ("select_7th_of_18_34cmp.rs.gz", 18, 7, 34),
        ("select_8th_of_18_35cmp.rs.gz", 18, 8, 35),
        ("select_9th_of_18_34cmp.rs.gz", 18, 9, 34),
    ]
    for filename, n, rank_1based, expected_worst in targets:
        path = os.path.join(cert_dir, filename)
        if not os.path.isfile(path):
            print(f"FAIL: missing certificate {path}", file=sys.stderr)
            return 1
        stats = verify_graph(path, n, rank_1based, expected_worst)
        print(
            f"CERTIFICATE ({n}, {rank_1based}) [{filename}]: "
            f"functions={stats['functions']} exact_worst={stats['worst']} verified."
        )
    print("ALL 4 SELECTION CERTIFICATES VERIFIED: PASS")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"VERIFICATION FAILED: {exc}", file=sys.stderr)
        sys.exit(1)
