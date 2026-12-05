"""Exhaust L signatures for saved complete n6 H projections.

The transcript is an auditable semantic tree, not a DRAT/LRAT proof.
Run only under the workspace bounded runner and parent-granted compute slot.
"""
import argparse
import hashlib
import itertools as it
import json
import signal
import sys
import time
from pathlib import Path

from h_skeleton import Streams, atomic_json, utc

BASE = Path(__file__).resolve().parents[1]
STOP = False
COMBINATIONS = list(it.combinations(range(12), 5))


def make_active(record, raw):
    blocks = sorted(record["blocks"], key=lambda b: b["edge_index"])
    return {"skeleton": record, "skeleton_record_sha256": hashlib.sha256(raw).hexdigest(),
            "blocks": blocks, "A_target": sum(1 << i for i, b in enumerate(blocks)
                                               if b["third_A_H"] is None),
            "B_target": [3 - len(b["B_H"]) for b in blocks],
            "generator": {"comb_index": 0, "roles": 0, "patterns": []},
            "patterns": None, "root_started": False, "stack": []}


def generate_one(active):
    generator = active["generator"]
    ci, role_bits = generator["comb_index"], generator["roles"]
    if ci == len(COMBINATIONS):
        patterns = sorted(generator["patterns"], key=lambda p: (p["A_mask"], p["B_mask"]))
        for pi, pattern in enumerate(patterns):
            pattern["signature_id"] = pi
        active["patterns"] = patterns
        active["generator"] = None
        return True
    used = COMBINATIONS[ci]
    generator["roles"] += 1
    if generator["roles"] == 32:
        generator["roles"] = 0
        generator["comb_index"] += 1
    a_mask = b_mask = neighborhood = 0
    for pos, ei in enumerate(used):
        block = active["blocks"][ei]
        if role_bits >> pos & 1:
            if block["third_A_H"] is not None:
                return False
            a_mask |= 1 << ei
            hosts = block["B_H"]
        else:
            b_mask |= 1 << ei
            hosts = block["pair"] + ([] if block["third_A_H"] is None else [block["third_A_H"]])
        bits = sum(1 << h for h in hosts)
        if neighborhood & bits:
            return False
        neighborhood |= bits
    if neighborhood == 255:
        assert a_mask and not a_mask & b_mask and (a_mask | b_mask).bit_count() == 5
        generator["patterns"].append({"A_mask": a_mask, "B_mask": b_mask,
                        "A_blocks": [i for i in range(12) if a_mask >> i & 1],
                        "B_blocks": [i for i in range(12) if b_mask >> i & 1]})
    return False


def compatible(left, right):
    return ((left["A_mask"] & right["B_mask"]).bit_count()
            + (right["A_mask"] & left["B_mask"]).bit_count()) == 1


def candidate_branch(active, a_used, b_counts, selected):
    patterns = active["patterns"]
    eligible = []
    for pi, pattern in enumerate(patterns):
        if pattern["A_mask"] & a_used:
            continue
        if any(b_counts[i] >= active["B_target"][i] for i in pattern["B_blocks"]):
            continue
        if any(not compatible(pattern, patterns[s]) for s in selected):
            continue
        eligible.append(pi)
    best = None
    for block in range(12):
        if not (active["A_target"] >> block & 1) or a_used >> block & 1:
            continue
        options = [pi for pi in eligible if patterns[pi]["A_mask"] >> block & 1]
        if best is None or len(options) < len(best[1]):
            best = (block, options)
    return best


def witness(active, selected):
    patterns = [active["patterns"][pi] for pi in selected]
    maps = []
    for ei, block in enumerate(active["blocks"]):
        third = block["third_A_H"]
        if third is None:
            candidates = [8 + li for li, pattern in enumerate(patterns) if pattern["A_mask"] >> ei & 1]
            assert len(candidates) == 1
            third = candidates[0]
        b_hosts = block["B_H"] + [8 + li for li, pattern in enumerate(patterns)
                                    if pattern["B_mask"] >> ei & 1]
        assert len(b_hosts) == 3
        values = block["pair"] + [third] + b_hosts
        assert len(values) == len(set(values)) == 6
        maps.append(values)
    edges = [(0, 1)] + [(a, b) for a in (0, 1, 2) for b in (3, 4, 5)]
    covered = [tuple(sorted((row[a], row[b]))) for row in maps for a, b in edges]
    assert len(covered) == 120 and set(covered) == set(it.combinations(range(16), 2))
    return {"graph": "n6/G189", "order": 16, "maps": maps,
            "skeleton_id": active["skeleton"]["skeleton_id"],
            "signature_ids_in_L_label_order": selected}


def validate_inputs(h_out, input_files):
    for meta in input_files:
        digest, size = bytes(32), 0
        with (h_out / meta["name"]).open("rb") as stream:
            while size < meta["bytes"]:
                raw = stream.readline()
                if not raw or size + len(raw) > meta["bytes"]:
                    raise ValueError("missing complete H skeleton input prefix")
                digest = hashlib.sha256(digest + raw).digest()
                size += len(raw)
        if digest.hex() != meta["chain_sha256"]:
            raise ValueError("H skeleton input chain differs")


def next_record(h_out, state):
    cursor = state["input_cursor"]
    while cursor["file_index"] < len(state["input_files"]):
        meta = state["input_files"][cursor["file_index"]]
        if cursor["offset"] == meta["bytes"]:
            cursor["file_index"] += 1
            cursor["offset"] = 0
            continue
        with (h_out / meta["name"]).open("rb") as stream:
            stream.seek(cursor["offset"])
            raw = stream.readline()
        if not raw or cursor["offset"] + len(raw) > meta["bytes"]:
            raise ValueError("invalid H input cursor")
        cursor["offset"] += len(raw)
        return json.loads(raw), raw
    return None, None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=int, default=540)
    parser.add_argument("--checkpoint-seconds", type=int, default=60)
    parser.add_argument("--tree-max-mib", type=int, default=512)
    args = parser.parse_args()
    if not 1 <= args.seconds <= 540 or not 1 <= args.checkpoint_seconds <= 60:
        parser.error("seconds must be 1..540 and checkpoints 1..60")
    h_out, out = BASE / "result", BASE / "result-L"
    out.mkdir(exist_ok=True)
    h_raw = (h_out / "checkpoint.json").read_bytes()
    h_state = json.loads(h_raw)
    if not h_state["complete"] or h_state["phase"] != "H_complete_L_pending":
        raise ValueError("L enumeration requires the complete immutable H skeleton census")
    h_hash = hashlib.sha256(h_raw).hexdigest()
    source_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    h_source_hash = hashlib.sha256((BASE / "code" / "h_skeleton.py").read_bytes()).hexdigest()
    checkpoint = out / "checkpoint.json"
    if checkpoint.exists():
        state = json.loads(checkpoint.read_text())
        if (state["script_sha256"] != source_hash or state["H_checkpoint_sha256"] != h_hash
                or state["H_script_sha256"] != h_source_hash):
            raise ValueError("immutable script/H inputs differ from checkpoint")
    else:
        state = {"format": "n6-L-signature-v1", "script_sha256": source_hash,
                 "H_script_sha256": h_source_hash, "H_checkpoint_sha256": h_hash,
                 "started_utc": utc(), "complete": False, "solution_found": False,
                 "input_files": [dict(meta, name=name) for name, meta in sorted(h_state["streams"].items())
                                 if name.startswith("skeletons-")],
                 "input_cursor": {"file_index": 0, "offset": 0}, "active": None,
                 "skeletons_closed": 0, "next_node_id": 0, "signature_counts": {},
                 "streams": {}, "stream_current": {}, "stream_next": {}}
    validate_inputs(h_out, state["input_files"])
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
    while (not state["complete"] and not state["solution_found"] and not STOP
           and time.monotonic() < deadline and streams.total_bytes() < streams.max_bytes):
        if state["active"] is None:
            record, raw = next_record(h_out, state)
            if record is None:
                state["complete"] = True
                break
            state["active"] = make_active(record, raw)
        active = state["active"]
        sid = active["skeleton"]["skeleton_id"]
        if active["patterns"] is None:
            if generate_one(active):
                atomic_json(out / ("patterns-S%d.json" % sid),
                            {"skeleton_id": sid, "skeleton_record_sha256": active["skeleton_record_sha256"],
                             "patterns": active["patterns"]})
                state["signature_counts"][str(sid)] = len(active["patterns"])
        else:
            def enter(parent, entered, a_used, b_counts, selected):
                node = state["next_node_id"]
                state["next_node_id"] += 1
                streams.emit("L-tree", {"event": "open", "node": node, "parent": parent,
                             "entered_signature": entered, "skeleton_id": sid,
                             "A_used": a_used, "B_counts": b_counts, "selected_signature_ids": selected})
                reason = None
                remaining = (active["A_target"] & ~a_used).bit_count()
                if len(selected) == 8:
                    if a_used == active["A_target"] and b_counts == active["B_target"]:
                        found = witness(active, selected)
                        atomic_json(out / "candidate-design.json", found)
                        streams.emit("L-tree", {"event": "solution", "node": node,
                                               "witness": "candidate-design.json"})
                        state["solution_found"] = True
                    else:
                        reason = "eight_hosts_capacity_mismatch"
                elif remaining < 8 - len(selected):
                    reason = "too_few_unfilled_A_slots_for_nonempty_A_signatures"
                if state["solution_found"] or reason is not None:
                    if reason is not None:
                        streams.emit("L-tree", {"event": "dead", "node": node, "reason": reason})
                    streams.emit("L-tree", {"event": "close", "node": node})
                    return None
                branch = candidate_branch(active, a_used, b_counts, selected)
                assert branch is not None
                block, candidates = branch
                streams.emit("L-tree", {"event": "branch", "node": node, "A_block": block,
                                       "candidate_signature_ids": candidates})
                if not candidates:
                    streams.emit("L-tree", {"event": "dead", "node": node, "reason": "empty_A_domain"})
                    streams.emit("L-tree", {"event": "close", "node": node})
                    return None
                return {"node": node, "A_used": a_used, "B_counts": b_counts,
                        "selected": selected, "A_block": block, "candidates": candidates, "next": 0}

            stack = active["stack"]
            if not active["root_started"]:
                active["root_started"] = True
                root = enter(None, None, 0, [0] * 12, [])
                if root is not None:
                    stack.append(root)
            elif not stack:
                streams.emit("L-tree", {"event": "skeleton_complete", "skeleton_id": sid})
                state["skeletons_closed"] += 1
                state["active"] = None
            else:
                frame = stack[-1]
                if frame["next"] == len(frame["candidates"]):
                    streams.emit("L-tree", {"event": "close", "node": frame["node"]})
                    stack.pop()
                else:
                    pi = frame["candidates"][frame["next"]]
                    frame["next"] += 1
                    pattern = active["patterns"][pi]
                    b_counts = frame["B_counts"][:]
                    for block in pattern["B_blocks"]:
                        b_counts[block] += 1
                    child = enter(frame["node"], pi, frame["A_used"] | pattern["A_mask"],
                                  b_counts, frame["selected"] + [pi])
                    if child is not None:
                        stack.append(child)
        if time.monotonic() >= next_checkpoint:
            save("periodic")
            next_checkpoint = time.monotonic() + args.checkpoint_seconds
    reason = ("candidate_design" if state["solution_found"] else "L_complete" if state["complete"]
              else "signal_checkpoint" if STOP else "output_cap_not_exhausted"
              if streams.total_bytes() >= streams.max_bytes else "wall_checkpoint_not_exhausted")
    save(reason)
    streams.close()
    print(json.dumps({"saved_utc": state["saved_utc"], "reason": reason,
                      "skeletons_closed": state["skeletons_closed"], "L_nodes": state["next_node_id"],
                      "L_complete": state["complete"], "solution_found": state["solution_found"],
                      "active_skeleton": None if state["active"] is None
                      else state["active"]["skeleton"]["skeleton_id"],
                      "stream_bytes": streams.total_bytes()}, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
