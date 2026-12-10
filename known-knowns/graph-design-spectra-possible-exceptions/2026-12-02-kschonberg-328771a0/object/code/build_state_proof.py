"""Compile audited finite-state H/L trees into extension CNF and positive-hint LRAT.

This compiler checks tree structure, not the scientific meaning of state axioms.
An independent semantic verifier must validate all domains, branches and dead
states from the literal graph before this can be an audited encoding.
"""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import signal
import sys
import time

from h_skeleton import atomic_json, utc

BASE = Path(__file__).resolve().parents[1]
STOP = False
CHUNK = 500 * 1024


class ChunkWriter:
    def __init__(self, out, name, metadata):
        self.out, self.name, self.metadata = out, name, metadata
        self.buffer = bytearray()

    def write(self, value):
        raw = value.encode("utf-8") if isinstance(value, str) else value
        pos = 0
        while pos < len(raw):
            amount = min(CHUNK - len(self.buffer), len(raw) - pos)
            self.buffer.extend(raw[pos:pos + amount])
            pos += amount
            if len(self.buffer) == CHUNK:
                self.flush()

    def flush(self):
        if not self.buffer:
            return
        raw = bytes(self.buffer)
        packed = gzip.compress(raw, compresslevel=9, mtime=0)
        name = "%s-%05d.gz" % (self.name, len(self.metadata))
        path = self.out / name
        with path.open("wb") as stream:
            stream.write(packed)
            stream.flush()
            os.fsync(stream.fileno())
        self.metadata.append({"name": name, "uncompressed_bytes": len(raw),
                              "uncompressed_sha256": hashlib.sha256(raw).hexdigest(),
                              "compressed_bytes": len(packed),
                              "compressed_sha256": hashlib.sha256(packed).hexdigest()})
        self.buffer.clear()


def compact(stage, record):
    surface = 0 if stage == "H" else 1
    event = record["event"]
    if event == "open":
        if stage == "H":
            return [surface, 0, record["node"], record["parent"], record["entered_row"],
                    record["F_index"], record["used"]]
        return [surface, 0, record["node"], record["parent"], record["entered_signature"],
                record["skeleton_id"], record["A_used"], record["B_counts"], record["selected_signature_ids"]]
    if event == "branch":
        return ([surface, 1, record["node"], record["column"], record["candidate_row_ids"]]
                if stage == "H" else [surface, 1, record["node"], record["A_block"],
                                       record["candidate_signature_ids"]])
    if event == "dead":
        return [surface, 2, record["node"], record["column"] if stage == "H" else record["reason"]]
    if event == "solution":
        if stage != "H":
            raise ValueError("a positive L solution cannot compile to a refutation")
        return [surface, 3, record["node"], record["skeleton_id"]]
    if event == "close":
        return [surface, 4, record["node"]]
    if event in ("F_complete", "skeleton_complete"):
        return [surface, 5, record["F_index"] if stage == "H" else record["skeleton_id"]]
    raise ValueError("unknown semantic event")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=int, default=540)
    parser.add_argument("--checkpoint-seconds", type=int, default=60)
    args = parser.parse_args()
    if not 1 <= args.seconds <= 540 or not 1 <= args.checkpoint_seconds <= 60:
        parser.error("seconds must be 1..540 and checkpoints 1..60")
    out = BASE / "state-proof"
    out.mkdir(exist_ok=True)
    h_raw = (BASE / "result" / "checkpoint.json").read_bytes()
    l_raw = (BASE / "result-L" / "checkpoint.json").read_bytes()
    h, l = json.loads(h_raw), json.loads(l_raw)
    if not h["complete"] or not l["complete"] or l["solution_found"]:
        raise ValueError("both immutable H and L trees must be complete refutations")
    hashes = {"H_checkpoint_sha256": hashlib.sha256(h_raw).hexdigest(),
              "L_checkpoint_sha256": hashlib.sha256(l_raw).hexdigest(),
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    checkpoint = out / "checkpoint.json"
    if checkpoint.exists():
        state = json.loads(checkpoint.read_text())
        if any(state[key] != value for key, value in hashes.items()):
            raise ValueError("immutable input or compiler differs")
        for metadata in state["artifacts"].values():
            for chunk in metadata:
                if hashlib.sha256((out / chunk["name"]).read_bytes()).hexdigest() != chunk["compressed_sha256"]:
                    raise ValueError("checkpoint proof chunk differs")
    else:
        total = h["next_node_id"] + l["next_node_id"]
        state = {"format": "n6-extension-state-proof-v1", **hashes, "started_utc": utc(),
                 "complete": False, "stage": "L", "H_nodes": h["next_node_id"],
                 "L_nodes": l["next_node_id"], "variables": total,
                 "initial_clauses": total + 1, "closed_nodes": 0,
                 "unit_ids": [0] * (total + 1), "stack": [], "H_roots": [], "L_roots": {},
                 "cursor": {"file_index": 0, "offset": 0, "chain_sha256": bytes(32).hex()},
                 "inputs": {"H": [dict(meta, name=name) for name, meta in sorted(h["streams"].items())
                                  if name.startswith("H-tree-")],
                            "L": [dict(meta, name=name) for name, meta in sorted(l["streams"].items())
                                  if name.startswith("L-tree-")]},
                 "artifacts": {"cnf": [], "lrat": [], "semantic-tree": []}, "header_written": False}
    writers = {name: ChunkWriter(out, name, metadata) for name, metadata in state["artifacts"].items()}
    start = time.monotonic()
    deadline, next_checkpoint = start + args.seconds, start + args.checkpoint_seconds
    signal.signal(signal.SIGTERM, lambda *_: globals().__setitem__("STOP", True))
    signal.signal(signal.SIGINT, lambda *_: globals().__setitem__("STOP", True))

    def save(reason):
        for writer in writers.values():
            writer.flush()
        state["saved_utc"], state["stop_reason"] = utc(), reason
        atomic_json(checkpoint, state)

    if not state["header_written"]:
        writers["cnf"].write("p cnf %d %d\n" % (state["variables"], state["initial_clauses"]))
        state["header_written"] = True
    save("started_or_resumed")
    input_handle, input_key = None, None
    while not state["complete"] and not STOP and time.monotonic() < deadline:
        stage, cursor = state["stage"], state["cursor"]
        files = state["inputs"][stage]
        if cursor["file_index"] == len(files):
            if state["stack"]:
                raise ValueError("unfinished input tree stack")
            if stage == "L":
                state["stage"] = "H"
                state["cursor"] = {"file_index": 0, "offset": 0, "chain_sha256": bytes(32).hex()}
                save("L_compiled")
                continue
            if state["closed_nodes"] != state["variables"] or len(state["H_roots"]) != len(h["graphs"]):
                raise ValueError("node or root count differs")
            clause = " ".join(map(str, state["H_roots"])) + " 0\n"
            writers["cnf"].write(clause)
            final_id = state["initial_clauses"] + state["closed_nodes"] + 1
            hints = [state["unit_ids"][var] for var in state["H_roots"]] + [state["initial_clauses"]]
            writers["lrat"].write("%d 0 %s 0\n" % (final_id, " ".join(map(str, hints))))
            state["complete"] = True
            state["final_empty_clause_id"] = final_id
            break
        meta = files[cursor["file_index"]]
        if cursor["offset"] == meta["bytes"]:
            if cursor["chain_sha256"] != meta["chain_sha256"]:
                raise ValueError("semantic input chain differs")
            cursor["file_index"] += 1
            cursor["offset"], cursor["chain_sha256"] = 0, bytes(32).hex()
            continue
        source = BASE / ("result" if stage == "H" else "result-L") / meta["name"]
        key = (stage, cursor["file_index"])
        if key != input_key:
            if input_handle is not None:
                input_handle.close()
            input_handle = source.open("rb")
            input_handle.seek(cursor["offset"])
            input_key = key
        raw = input_handle.readline()
        if not raw or cursor["offset"] + len(raw) > meta["bytes"]:
            raise ValueError("missing semantic input prefix")
        cursor["offset"] += len(raw)
        cursor["chain_sha256"] = hashlib.sha256(bytes.fromhex(cursor["chain_sha256"]) + raw).hexdigest()
        record = json.loads(raw)
        writers["semantic-tree"].write(json.dumps(compact(stage, record), separators=(",", ":")) + "\n")
        event = record["event"]
        if event == "open":
            var = record["node"] + 1 + (state["H_nodes"] if stage == "L" else 0)
            if not 1 <= var <= state["variables"] or state["unit_ids"][var]:
                raise ValueError("invalid or repeated state variable")
            if record["parent"] is None:
                if state["stack"]:
                    raise ValueError("root opened inside another tree")
                if stage == "H":
                    state["H_roots"].append(var)
                else:
                    key = str(record["skeleton_id"])
                    if key in state["L_roots"]:
                        raise ValueError("duplicate L skeleton root")
                    state["L_roots"][key] = var
            else:
                if not state["stack"] or state["stack"][-1]["node"] != record["parent"]:
                    raise ValueError("non-nested semantic child")
                state["stack"][-1]["children"].append(var)
            state["stack"].append({"node": record["node"], "var": var, "children": [],
                                   "candidate_count": None, "terminal": None})
        elif event == "branch":
            frame = state["stack"][-1]
            if frame["node"] != record["node"] or frame["candidate_count"] is not None:
                raise ValueError("invalid duplicate branch")
            frame["candidate_count"] = len(record["candidate_row_ids"] if stage == "H"
                                             else record["candidate_signature_ids"])
        elif event == "dead":
            if state["stack"][-1]["node"] != record["node"]:
                raise ValueError("dead state nesting differs")
            state["stack"][-1]["terminal"] = "dead"
        elif event == "solution":
            frame = state["stack"][-1]
            if stage != "H" or frame["node"] != record["node"]:
                raise ValueError("positive or nonnested solution")
            frame["terminal"] = "H_solution"
            frame["children"] = [state["L_roots"][str(record["skeleton_id"])]]
        elif event == "close":
            frame = state["stack"].pop()
            if frame["node"] != record["node"]:
                raise ValueError("close nesting differs")
            if frame["terminal"] == "dead":
                if frame["children"] or frame["candidate_count"] not in (None, 0):
                    raise ValueError("dead state has candidates or children")
            elif frame["terminal"] != "H_solution":
                if frame["candidate_count"] != len(frame["children"]):
                    raise ValueError("candidate child count differs")
            state["closed_nodes"] += 1
            clause_id = state["closed_nodes"]
            var, children = frame["var"], frame["children"]
            if any(not state["unit_ids"][child] for child in children):
                raise ValueError("child state not yet refuted")
            writers["cnf"].write(" ".join(map(str, [-var] + children)) + " 0\n")
            unit_id = state["initial_clauses"] + state["closed_nodes"]
            hints = [state["unit_ids"][child] for child in children] + [clause_id]
            writers["lrat"].write("%d %d 0 %s 0\n" % (unit_id, -var, " ".join(map(str, hints))))
            state["unit_ids"][var] = unit_id
        elif event in ("F_complete", "skeleton_complete"):
            if state["stack"]:
                raise ValueError("completion marker inside a tree")
        if time.monotonic() >= next_checkpoint:
            save("periodic")
            next_checkpoint = time.monotonic() + args.checkpoint_seconds
    reason = "compiled" if state["complete"] else "signal_checkpoint" if STOP else "wall_checkpoint"
    if input_handle is not None:
        input_handle.close()
    save(reason)
    if state["complete"]:
        logical = {}
        for name, metadata in state["artifacts"].items():
            digest, size = hashlib.sha256(), 0
            for chunk in metadata:
                raw = gzip.decompress((out / chunk["name"]).read_bytes())
                if len(raw) != chunk["uncompressed_bytes"] or hashlib.sha256(raw).hexdigest() != chunk["uncompressed_sha256"]:
                    raise ValueError("logical output chunk differs")
                digest.update(raw)
                size += len(raw)
            logical[name] = {"sha256": digest.hexdigest(), "bytes": size}
        state["logical_objects"] = logical
        save(reason)
    manifest = {key: state[key] for key in ("format", "H_checkpoint_sha256", "L_checkpoint_sha256",
                "script_sha256", "variables", "initial_clauses", "complete", "artifacts")}
    manifest["logical_objects"] = state.get("logical_objects", {})
    manifest["semantic_axioms_require_independent_literal_graph_audit"] = True
    manifest["LRAT_checked"] = False
    atomic_json(out / "proof-manifest.json", manifest)
    print(json.dumps({"saved_utc": state["saved_utc"], "reason": reason, "complete": state["complete"],
          "variables": state["variables"], "initial_clauses": state["initial_clauses"],
          "closed_nodes": state["closed_nodes"], "LRAT_checked": False,
          "artifact_chunks": {name: len(meta) for name, meta in state["artifacts"].items()},
          "logical_objects": state.get("logical_objects", {}),
          "compressed_bytes": sum(chunk["compressed_bytes"] for meta in state["artifacts"].values()
                                  for chunk in meta)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
