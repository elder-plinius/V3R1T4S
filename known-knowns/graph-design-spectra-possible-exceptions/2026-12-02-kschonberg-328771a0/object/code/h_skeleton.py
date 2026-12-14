"""Complete n6 H projections, with a resumable and explicit exact-cover tree.

Standard library only. This enumerates H skeletons, not full K16 designs.
The output is research data and is not a DRAT/LRAT certificate.
"""
import argparse
import datetime as dt
import hashlib
import itertools as it
import json
import os
from pathlib import Path
import signal
import sys
import time

BASE = Path(__file__).resolve().parents[1]
EDGES = list(it.combinations(range(8), 2))
EDGE_ID = {e: i for i, e in enumerate(EDGES)}
STOP = False


def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def edge(a, b):
    return (min(a, b), max(a, b))


def edge_list(mask):
    return [list(e) for i, e in enumerate(EDGES) if mask >> i & 1]


def atomic_json(path, value):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def graph_frame(remaining, mask):
    active = [v for v, d in enumerate(remaining) if d]
    if not active:
        return {"remaining": remaining, "mask": mask, "v": None, "choices": [], "next": 0}
    v = active[0]
    choices = list(it.combinations(active[1:], remaining[v]))
    return {"remaining": remaining, "mask": mask, "v": v,
            "choices": [list(c) for c in choices], "next": 0}


def graph_child(frame, choice):
    remaining = frame["remaining"][:]
    v = frame["v"]
    remaining[v] = 0
    mask = frame["mask"]
    for w in choice:
        remaining[w] -= 1
        mask |= 1 << EDGE_ID[edge(v, w)]
    active = [i for i, d in enumerate(remaining) if d]
    if any(d < 0 or (d and d > len(active) - 1) for d in remaining) or sum(remaining) % 2:
        return None
    return graph_frame(remaining, mask)


def canonical_graph(mask):
    """Visit every relabeling whose root-neighborhood maps to 0:{1,2,3}."""
    pairs = [e for i, e in enumerate(EDGES) if mask >> i & 1]
    neighbors = [{b if a == v else a for a, b in pairs if v in (a, b)} for v in range(8)]
    best = None
    for root in range(8):
        others = set(range(8)) - neighbors[root] - {root}
        for near in it.permutations(sorted(neighbors[root])):
            for far in it.permutations(sorted(others)):
                old_order = (root,) + near + far
                mapping = [0] * 8
                for new, old in enumerate(old_order):
                    mapping[old] = new
                value = 0
                for a, b in pairs:
                    value |= 1 << EDGE_ID[edge(mapping[a], mapping[b])]
                if best is None or value < best:
                    best = value
    return best


def local_rows(f_mask):
    pairs = [e for i, e in enumerate(EDGES) if f_mask >> i & 1]
    residual = [e for i, e in enumerate(EDGES) if not (f_mask >> i & 1)]
    residual_id = {e: i + 20 for i, e in enumerate(residual)}
    columns = ([{"kind": "block", "edge_index": i} for i in range(12)]
               + [{"kind": "low", "host": h} for h in range(8)]
               + [{"kind": "HH", "edge": list(e)} for e in residual])
    rows = []
    for ei, (p, q) in enumerate(pairs):
        for r in [None] + [h for h in range(8) if h not in (p, q)]:
            available = [h for h in range(8) if h not in (p, q, r)]
            for size in range(4):
                for b_hosts in it.combinations(available, size):
                    covered = [edge(a, b) for a in ([p, q] if r is None else [p, q, r])
                               for b in b_hosts]
                    if any(e not in residual_id for e in covered):
                        continue
                    low = list(b_hosts) + ([] if r is None else [r])
                    cols = [ei] + [12 + h for h in low] + [residual_id[e] for e in covered]
                    assert len(cols) == len(set(cols))
                    mask = sum(1 << c for c in cols)
                    rows.append({"row_id": len(rows), "edge_index": ei, "pair": [p, q],
                                 "third_A_H": r, "B_H": list(b_hosts),
                                 "columns": sorted(cols), "mask": mask})
    return {"F_mask": f_mask, "F_edges": [list(e) for e in pairs],
            "columns": columns, "rows": rows}


def audit_skeleton(manifest, selected):
    """Literal local property checks; not an independent reproduction program."""
    rows = [manifest["rows"][i] for i in selected]
    assert len(rows) == 12
    assert sorted(r["edge_index"] for r in rows) == list(range(12))
    low, covered = [], []
    f_edges = {tuple(e) for e in manifest["F_edges"]}
    for row in rows:
        p, q = row["pair"]
        r, b = row["third_A_H"], row["B_H"]
        values = [p, q] + ([] if r is None else [r]) + b
        assert len(values) == len(set(values)) and len(b) <= 3
        low.extend(b)
        if r is not None:
            low.append(r)
        covered.extend(edge(a, h) for a in ([p, q] if r is None else [p, q, r]) for h in b)
    assert sorted(low) == list(range(8))
    assert len(covered) == 16 and set(covered) == set(EDGES) - f_edges
    t = sum(row["third_A_H"] is not None for row in rows)
    sum_y = sum(len(row["B_H"]) for row in rows)
    sum_xy = sum(len(row["B_H"]) for row in rows if row["third_A_H"] is not None)
    assert t <= 2 and sum_y == 8 - t and sum_xy == 2 * t
    return rows, {"t": t, "sum_y": sum_y, "sum_xy": sum_xy}


class Streams:
    """Checkpointed append-only outputs with per-record hash chains."""
    def __init__(self, out, state, max_bytes):
        self.out, self.state, self.max_bytes = out, state, max_bytes
        self.handles = {}
        for name, meta in state["streams"].items():
            path = out / name
            digest = bytes(32)
            with path.open("rb") as source:
                consumed = 0
                while consumed < meta["bytes"]:
                    line = source.readline()
                    if not line or consumed + len(line) > meta["bytes"]:
                        raise ValueError("checkpoint output prefix is missing or partial")
                    digest = hashlib.sha256(digest + line).digest()
                    consumed += len(line)
            if digest.hex() != meta["chain_sha256"]:
                raise ValueError("checkpoint output hash differs")
            with path.open("r+b") as stream:
                stream.truncate(meta["bytes"])

    def emit(self, family, record):
        name = self.state["stream_current"].get(family)
        if name is None or self.state["streams"][name]["bytes"] >= 16 * 1024 ** 2:
            seq = self.state["stream_next"].get(family, 0)
            name = "%s-%05d.jsonl" % (family, seq)
            self.state["stream_next"][family] = seq + 1
            self.state["stream_current"][family] = name
            self.state["streams"][name] = {"bytes": 0, "chain_sha256": bytes(32).hex()}
            # An uncheckpointed future chunk may remain from a killed process.
            (self.out / name).write_bytes(b"")
        if name not in self.handles:
            self.handles[name] = (self.out / name).open("ab")
        raw = (json.dumps(record, separators=(",", ":"), sort_keys=True) + "\n").encode()
        meta = self.state["streams"][name]
        self.handles[name].write(raw)
        meta["bytes"] += len(raw)
        meta["chain_sha256"] = hashlib.sha256(bytes.fromhex(meta["chain_sha256"]) + raw).hexdigest()

    def flush(self):
        for handle in self.handles.values():
            handle.flush()
            os.fsync(handle.fileno())

    def total_bytes(self):
        return sum(meta["bytes"] for meta in self.state["streams"].values())

    def close(self):
        self.flush()
        for handle in self.handles.values():
            handle.close()


def initial_state(source_hash):
    f_mask = sum(1 << EDGE_ID[(0, v)] for v in (1, 2, 3))
    return {"format": "n6-H-skeleton-v1", "script_sha256": source_hash,
            "started_utc": utc(), "phase": "graphs", "complete": False,
            "graph_stack": [graph_frame([0, 2, 2, 2, 3, 3, 3, 3], f_mask)],
            "graph_representatives": {}, "normalized_graph_count": 0,
            "F_index": 0, "H_stack": [], "H_root_started": False,
            "next_node_id": 0, "skeleton_count": 0, "counts_by_F_t": {},
            "streams": {}, "stream_current": {}, "stream_next": {}}


def choose_column(used, rows, incidence, full_mask):
    best = None
    for col in list(range(20, 36)) + list(range(12, 20)) + list(range(12)):
        if used >> col & 1:
            continue
        candidates = [rid for rid in incidence[col] if not rows[rid]["mask"] & used]
        if best is None or len(candidates) < len(best[1]):
            best = (col, candidates)
        if not candidates:
            break
    assert used != full_mask and best is not None
    return best


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=int, default=540)
    parser.add_argument("--checkpoint-seconds", type=int, default=60)
    parser.add_argument("--graphs-only", action="store_true")
    parser.add_argument("--tree-max-mib", type=int, default=512)
    args = parser.parse_args()
    if not 1 <= args.seconds <= 540 or not 1 <= args.checkpoint_seconds <= 60:
        parser.error("internal seconds must be 1..540 and checkpoint interval 1..60")
    out = BASE / "result"
    out.mkdir(exist_ok=True)
    checkpoint = out / "checkpoint.json"
    source_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    state = json.loads(checkpoint.read_text()) if checkpoint.exists() else initial_state(source_hash)
    if state["script_sha256"] != source_hash or state["format"] != "n6-H-skeleton-v1":
        raise ValueError("checkpoint requires the original script and format")
    streams = Streams(out, state, args.tree_max_mib * 1024 ** 2)
    start = time.monotonic()
    deadline, next_checkpoint = start + args.seconds, start + args.checkpoint_seconds
    signal.signal(signal.SIGTERM, lambda *_: globals().__setitem__("STOP", True))
    signal.signal(signal.SIGINT, lambda *_: globals().__setitem__("STOP", True))

    def save(reason):
        streams.flush()
        state["saved_utc"], state["stop_reason"] = utc(), reason
        atomic_json(checkpoint, state)

    save("started_or_resumed")
    while state["phase"] == "graphs" and not STOP and time.monotonic() < deadline:
        stack = state["graph_stack"]
        if not stack:
            state["graphs"] = [{"F_mask": int(mask), "normalized_count": count}
                               for mask, count in sorted(state["graph_representatives"].items(),
                                                         key=lambda pair: int(pair[0]))]
            atomic_json(out / "graphs.json", {"format": state["format"],
                        "normalized_graph_count": state["normalized_graph_count"],
                        "graphs": [dict(g, F_edges=edge_list(g["F_mask"])) for g in state["graphs"]]})
            state["phase"] = "H"
            save("graph_generation_complete")
            break
        frame = stack[-1]
        if frame["v"] is None:
            canonical = str(canonical_graph(frame["mask"]))
            reps = state["graph_representatives"]
            reps[canonical] = reps.get(canonical, 0) + 1
            state["normalized_graph_count"] += 1
            stack.pop()
        elif frame["next"] >= len(frame["choices"]):
            stack.pop()
        else:
            choice = frame["choices"][frame["next"]]
            frame["next"] += 1
            child = graph_child(frame, choice)
            if child is not None:
                stack.append(child)
        if time.monotonic() >= next_checkpoint:
            save("periodic")
            next_checkpoint = time.monotonic() + args.checkpoint_seconds
    manifest = None
    loaded_f = None
    full_mask = (1 << 36) - 1
    while (state["phase"] == "H" and not args.graphs_only and not STOP
           and time.monotonic() < deadline and streams.total_bytes() < streams.max_bytes):
        fi = state["F_index"]
        if fi == len(state["graphs"]):
            state["phase"], state["complete"] = "H_complete_L_pending", True
            save("H_complete_L_pending")
            break
        if loaded_f != fi:
            manifest = local_rows(state["graphs"][fi]["F_mask"])
            manifest["F_index"] = fi
            atomic_json(out / ("rows-F%d.json" % fi), manifest)
            rows = manifest["rows"]
            incidence = [[] for _ in range(36)]
            for row in rows:
                for col in row["columns"]:
                    incidence[col].append(row["row_id"])
            loaded_f = fi

        def enter(parent, entered_row, used, selected):
            node = state["next_node_id"]
            state["next_node_id"] += 1
            streams.emit("H-tree", {"event": "open", "node": node, "F_index": fi,
                                    "parent": parent, "entered_row": entered_row, "used": used})
            if used == full_mask:
                chosen, identities = audit_skeleton(manifest, selected)
                sid = state["skeleton_count"]
                state["skeleton_count"] += 1
                key = "%d/%d" % (fi, identities["t"])
                state["counts_by_F_t"][key] = state["counts_by_F_t"].get(key, 0) + 1
                streams.emit("skeletons", {"F_index": fi, "skeleton_id": sid,
                             "chosen_row_ids": selected, **identities,
                             "blocks": [{k: r[k] for k in ("edge_index", "pair", "third_A_H", "B_H")}
                                        for r in sorted(chosen, key=lambda r: r["edge_index"])]})
                streams.emit("H-tree", {"event": "solution", "node": node, "skeleton_id": sid})
                streams.emit("H-tree", {"event": "close", "node": node})
                return None
            col, candidates = choose_column(used, rows, incidence, full_mask)
            streams.emit("H-tree", {"event": "branch", "node": node,
                                    "column": col, "candidate_row_ids": candidates})
            if not candidates:
                streams.emit("H-tree", {"event": "dead", "node": node, "column": col})
                streams.emit("H-tree", {"event": "close", "node": node})
                return None
            return {"node": node, "used": used, "selected": selected,
                    "column": col, "candidates": candidates, "next": 0}

        stack = state["H_stack"]
        if not state["H_root_started"]:
            state["H_root_started"] = True
            root = enter(None, None, 0, [])
            if root is not None:
                stack.append(root)
        elif not stack:
            streams.emit("H-tree", {"event": "F_complete", "F_index": fi})
            state["F_index"] += 1
            state["H_root_started"] = False
            save("F_complete")
        else:
            frame = stack[-1]
            if frame["next"] == len(frame["candidates"]):
                streams.emit("H-tree", {"event": "close", "node": frame["node"]})
                stack.pop()
            else:
                rid = frame["candidates"][frame["next"]]
                frame["next"] += 1
                assert not rows[rid]["mask"] & frame["used"]
                child = enter(frame["node"], rid, frame["used"] | rows[rid]["mask"],
                              frame["selected"] + [rid])
                if child is not None:
                    stack.append(child)
        if time.monotonic() >= next_checkpoint:
            save("periodic")
            next_checkpoint = time.monotonic() + args.checkpoint_seconds
    if state["complete"]:
        reason = "H_complete_L_pending"
    elif args.graphs_only and state["phase"] != "graphs":
        reason = "graphs_only_complete"
    elif STOP:
        reason = "signal_checkpoint"
    elif streams.total_bytes() >= streams.max_bytes:
        reason = "output_cap_checkpoint_not_exhausted"
    else:
        reason = "wall_checkpoint_not_exhausted"
    save(reason)
    streams.close()
    print(json.dumps({"saved_utc": state["saved_utc"], "reason": reason,
          "normalized_graph_count": state["normalized_graph_count"],
          "F_representatives": len(state.get("graphs", [])), "F_index": state["F_index"],
          "H_nodes": state["next_node_id"], "skeleton_count": state["skeleton_count"],
          "counts_by_F_t": state["counts_by_F_t"], "H_complete": state["complete"],
          "L_complete": False, "stream_bytes": streams.total_bytes(),
          "checkpoint": str(checkpoint.relative_to(BASE))}, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
