#!/usr/bin/env python3
"""Criterion panel check for bank target minimum-broadcast-graphs-23-25 (Python standard library only).

Usage, from the package folder:  python3 panel/criterion_check.py [PACKAGE_DIR]
(PACKAGE_DIR defaults to the parent of the folder holding this script.)

Written by the criterion panel member from the bank's published verification method. It shares no code with
the package. It never writes a file.

Part A  replays object/bcast_n23_e33.json against the bank rule: exactly n labelled vertices, no loops or
        parallel edges, the claimed edge count; for each source start with only that source informed; in each
        round every listed pair is an edge, the pairs form a matching, one endpoint is informed at the start of
        the round and the other is not; updates are simultaneous; all n vertices are informed after at most
        five rounds. It also checks the README's description of the object (caller/callee order, exactly five
        rounds, vertex range, degree sequence).
Part B  checks the packaging: INDEX.csv against the object and README, README sections, the HOW_WE_FOUND_IT
        marker, one object, file sizes, no copied third-party pages, no compiled artifacts, no leaked absolute
        paths (outside panel/).
Part C  negative controls: mutated copies of the object (in memory) must be rejected by the Part A replay.
Part D  composition probe for the README's "not a composition" statement. B(22) = 31 and B(21) = 28 are
        published, so if deleting one vertex left a 31-edge broadcast graph on 22 vertices, or deleting two
        vertices left a 28-edge broadcast graph on 21 vertices, the object would be a published-size minimum
        broadcast graph plus added vertices. A complete search (all maximal matchings each round, which suffices
        because informing more vertices never hurts) must find no such subgraph. Deleting a vertex of degree 3
        or more leaves at most 30 edges, below B(22), so only degree-two vertices need trying for one deletion.

Last line: CRITERION-CHECK PASS or CRITERION-CHECK FAIL.
"""
import csv
import hashlib
import itertools
import json
import os
import re
import sys
from functools import lru_cache

TARGET = "minimum-broadcast-graphs-23-25"
OBJECT = "object/bcast_n23_e33.json"
CASES = {23: 33, 24: 35, 25: 39}          # the bank's three cases: n -> largest allowed edge count
CLAIMED_N, CLAIMED_M, MAX_ROUNDS = 23, 33, 5
README_SECTIONS = ["What", "Check it yourself", "Compared to", "Not claimed", "Credits"]
SIZE_LIMIT = 1000000                       # "at most 1 MB", read in the strictest (decimal) way

problems = []


def report(ok, message):
    print(("ok:      " if ok else "PROBLEM: ") + message)
    if not ok:
        problems.append(message)


def strict_json(text):
    def pairs_hook(pairs):
        keys = [key for key, _ in pairs]
        if len(keys) != len(set(keys)):
            raise ValueError("duplicate key in a JSON object: %r" % keys)
        return dict(pairs)
    return json.loads(text, object_pairs_hook=pairs_hook)


def is_int(value):
    return type(value) is int           # rejects bool and float


# ---------------------------------------------------------------------------------------------- Part A

def graph_errors(data, n_claim, m_claim):
    """Return (errors, n, edge_set) for the graph part of the object."""
    if not isinstance(data, dict):
        return ["the top level is not a JSON object"], None, None
    n = data.get("n")
    if not is_int(n) or n != n_claim:
        return ["n is %r, expected %d" % (n, n_claim)], None, None
    raw = data.get("edges")
    if not isinstance(raw, list):
        return ["edges is not a list"], None, None
    errors, edge_set = [], set()
    for edge in raw:
        if not (isinstance(edge, list) and len(edge) == 2 and all(is_int(v) for v in edge)):
            errors.append("malformed edge %r" % (edge,))
            continue
        a, b = edge
        if not (0 <= a < n and 0 <= b < n):
            errors.append("edge %r has an endpoint outside 0..%d" % (edge, n - 1))
        elif a == b:
            errors.append("loop at %d" % a)
        elif frozenset(edge) in edge_set:
            errors.append("parallel edge %r" % (edge,))
        else:
            edge_set.add(frozenset(edge))
    if len(raw) != m_claim or len(edge_set) != m_claim:
        errors.append("%d listed edges, %d distinct, expected exactly %d" % (len(raw), len(edge_set), m_claim))
    return errors, n, edge_set


def replay(n, edge_set, source, schedule, max_rounds):
    """Replay one schedule under the bank rule. Returns (error or None, details)."""
    details = {"rounds": None, "calls": 0, "caller_first": True}
    if not isinstance(schedule, list):
        return "schedule is not a list", details
    details["rounds"] = len(schedule)
    if len(schedule) > max_rounds:
        return "%d rounds, at most %d allowed" % (len(schedule), max_rounds), details
    informed = {source}                                   # only the source is informed at the start
    for number, calls in enumerate(schedule, 1):
        if not isinstance(calls, list):
            return "round %d is not a list of calls" % number, details
        in_round, newly = set(), set()
        for call in calls:
            if not (isinstance(call, list) and len(call) == 2 and all(is_int(v) for v in call)):
                return "round %d: malformed call %r" % (number, call), details
            u, v = call
            if frozenset((u, v)) not in edge_set or u == v:
                return "round %d: %r is not an edge" % (number, call), details
            if u in in_round or v in in_round:
                return "round %d: the pairs do not form a matching (%r)" % (number, call), details
            in_round.update((u, v))
            u_known, v_known = u in informed, v in informed   # state at the START of the round
            if u_known == v_known:
                return "round %d: %r does not join an informed and an uninformed vertex" % (number, call), details
            if not u_known:
                details["caller_first"] = False
            newly.add(v if u_known else u)
            details["calls"] += 1
        informed |= newly                                   # simultaneous update at the end of the round
    if informed != set(range(n)):
        return "only %d of %d vertices informed after %d rounds" % (len(informed), n, len(schedule)), details
    return None, details


def object_errors(data, n_claim=CLAIMED_N, m_claim=CLAIMED_M, max_rounds=MAX_ROUNDS):
    """All criterion errors of an object (empty list when it meets the bank rule)."""
    errors, n, edge_set = graph_errors(data, n_claim, m_claim)
    if errors:
        return errors
    if n not in CASES or m_claim > CASES[n]:
        return ["(n, edges) = (%d, %d) is not one of the bank's cases" % (n, m_claim)]
    schedules = data.get("schedules")
    if not isinstance(schedules, list) or len(schedules) != n:
        return ["expected exactly one schedule for each of the %d sources" % n]
    for source, schedule in enumerate(schedules):
        error, _ = replay(n, edge_set, source, schedule, max_rounds)
        if error:
            errors.append("source %d: %s" % (source, error))
    return errors


def part_a(root):
    print("== Part A: the object against the bank rule")
    path = os.path.join(root, OBJECT)
    with open(path, "rb") as handle:
        raw = handle.read()
    try:
        data = strict_json(raw.decode("utf-8"))
    except ValueError as error:
        report(False, "object is not strict JSON: %s" % error)
        return None, raw
    errors = object_errors(data)
    report(not errors, "bank rule: n=23, 33 distinct edges, no loops or parallel edges, 23 schedules, "
           "each at most 5 rounds, every round a matching of edges joining informed to uninformed, "
           "all 23 informed" + ("" if not errors else ": " + "; ".join(errors[:5])))
    if errors:
        return data, raw
    _, n, edge_set = graph_errors(data, CLAIMED_N, CLAIMED_M)
    used = set().union(*edge_set)
    report(used == set(range(n)), "every one of the labels 0..22 is an endpoint of some edge")
    report(data.get("rounds") == MAX_ROUNDS, "field rounds is %r (README: five rounds)" % data.get("rounds"))
    round_counts, call_counts, caller_first, first_caller_ok = set(), set(), True, True
    for source, schedule in enumerate(data["schedules"]):
        _, details = replay(n, edge_set, source, schedule, MAX_ROUNDS)
        round_counts.add(details["rounds"])
        call_counts.add(details["calls"])
        caller_first &= details["caller_first"]
        first_caller_ok &= bool(schedule and schedule[0] and schedule[0][0][0] == source)
    report(round_counts == {5}, "every schedule has exactly five rounds (round counts %s)" % sorted(round_counts))
    report(call_counts == {n - 1}, "every schedule makes exactly n-1 = 22 calls (counts %s)" % sorted(call_counts))
    report(caller_first, "every call is written [caller, callee] with the caller informed, as the README says")
    report(first_caller_ok, "schedule i starts with a call made by vertex i (one schedule per source, in order)")
    degree = [0] * n
    for edge in edge_set:
        for v in edge:
            degree[v] += 1
    histogram = {}
    for d in degree:
        histogram[d] = histogram.get(d, 0) + 1
    text = " ".join("%d^%d" % (d, histogram[d]) for d in sorted(histogram))
    report(text == "2^10 3^7 4^5 5^1", "degree sequence %s (README: 2^10 3^7 4^5 5^1)" % text)
    report(sum(degree) == 2 * CLAIMED_M, "degree sum %d = 2 x 33" % sum(degree))
    return data, raw


# ---------------------------------------------------------------------------------------------- Part B

def package_files(root):
    for folder, subfolders, files in os.walk(root):
        relative = os.path.relpath(folder, root)
        if relative == "panel" or relative.startswith("panel" + os.sep):
            continue
        for name in subfolders:
            yield os.path.join(relative, name), True
        for name in files:
            yield os.path.normpath(os.path.join(relative, name)), False


def part_b(root, raw_object):
    print("== Part B: packaging")
    digest = hashlib.sha256(raw_object).hexdigest()
    with open(os.path.join(root, "README.md"), encoding="utf-8") as handle:
        readme = handle.read()
    with open(os.path.join(root, "INDEX.csv"), encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    record_path = os.path.join(root, "the-record-we-beat", "record.md")
    record = open(record_path, encoding="utf-8").read() if os.path.exists(record_path) else ""

    report(len(rows) == 1, "INDEX.csv has exactly one data row (%d)" % len(rows))
    row = rows[0] if rows else {}
    report(row.get("target_id") == TARGET, "INDEX target_id is %r" % row.get("target_id"))
    report(row.get("cell") == "B(23)", "INDEX cell is %r" % row.get("cell"))
    report(row.get("value") == str(CLAIMED_M), "INDEX value %r equals the object's edge count 33" % row.get("value"))
    try:
        improves = int(row.get("value")) < int(row.get("table_value"))
    except (TypeError, ValueError):
        improves = False
    report(improves and row.get("table_value") == "34",
           "INDEX table_value %r is the published bound 34 and value < table_value" % row.get("table_value"))
    report(row.get("file") == OBJECT and os.path.isfile(os.path.join(root, OBJECT)),
           "INDEX file %r is the object file" % row.get("file"))
    report(row.get("sha256") == digest, "INDEX sha256 matches the object (%s)" % digest)
    fetched = row.get("table_fetched_utc") or "missing"
    report(fetched in readme and fetched in record,
           "INDEX table_fetched_utc %s appears in README and the-record-we-beat/record.md" % fetched)

    sections = [line[3:].strip() for line in readme.splitlines() if line.startswith("## ")]
    report(sections == README_SECTIONS, "README sections %s" % sections)
    for phrase, why in (("B(23) <= 33", "states the upper bound proved here"),
                        ("best published upper bound 34", "states the bar"),
                        ("not re-proved", "says the lower bound is not proved here"),
                        ("Lü and Zhang (2000)", "attributes the lower bound to its published source"),
                        ("not a composition", "states whether the object is a composition"),
                        (OBJECT, "names the object file")):
        report(phrase in readme, "README contains %r (%s)" % (phrase, why))
    report("B(23) = 33 or 34" in record and "34" in record, "record.md quotes the table cell 'B(23) = 33 or 34'")

    how = open(os.path.join(root, "HOW_WE_FOUND_IT.md"), encoding="utf-8").read()
    report("contributor text, unverified" in how.lower(), "HOW_WE_FOUND_IT.md is marked 'contributor text, unverified'")

    objects = sorted(os.listdir(os.path.join(root, "object")))
    report(objects == [os.path.basename(OBJECT)], "object/ holds exactly one object: %s" % objects)

    leak_patterns = [re.compile(p.encode()) for p in (
        "/" + "home/[A-Za-z0-9._-]+", "/" + "Users/[A-Za-z0-9._-]+", "/" + "tmp/",
        "-" + "home-[A-Za-z0-9._-]+", "[A-Za-z]:\\\\" + "Users")]
    largest, leaks, compiled, pages = 0, [], [], []
    for relative, is_folder in package_files(root):
        if is_folder:
            if os.path.basename(relative) == "__pycache__":
                compiled.append(relative + "/")
            continue
        with open(os.path.join(root, relative), "rb") as handle:
            content = handle.read()
        largest = max(largest, len(content))
        if len(content) > SIZE_LIMIT:
            report(False, "%s is %d bytes, over 1 MB" % (relative, len(content)))
        for pattern in leak_patterns:
            for match in pattern.finditer(content):
                leaks.append("%s: %r" % (relative, match.group(0)[:40]))
        if relative.endswith((".pyc", ".pyo", ".so", ".o", ".exe")):
            compiled.append(relative)
        head = content[:512].lstrip().lower()
        if relative.lower().endswith((".pdf", ".html", ".htm", ".xhtml", ".mht")) or head.startswith(
                (b"%pdf", b"<!doctype html", b"<html")):
            pages.append(relative)
    report(largest <= SIZE_LIMIT, "every file is at most 1 MB (largest %d bytes)" % largest)
    report(not leaks, "no absolute paths under /home, /Users or /tmp outside panel/" +
           ("" if not leaks else ": " + "; ".join(leaks[:6])))
    report(not compiled, "no compiled artifacts or __pycache__ folders" + ("" if not compiled else ": %s" % compiled))
    report(not pages, "no copied PDF or HTML pages" + ("" if not pages else ": %s" % pages))


# ---------------------------------------------------------------------------------------------- Part C

def part_c(data):
    print("== Part C: negative controls (each mutated object must be rejected)")
    def mutated(change):
        copy = json.loads(json.dumps(data))
        change(copy)
        return copy

    def swap_edge(d):          # replace edge {0,1} (used by source 0 in round 1) by the non-edge {0,22}
        d["edges"][d["edges"].index([0, 1])] = [0, 22]

    def both_informed(d):      # source 0, round 3: 1 calls the already informed 0 instead of 4
        d["schedules"][0][2][0] = [1, 0]

    def not_matching(d):       # source 0, round 4: 1 makes a second call in the same round
        d["schedules"][0][3].append([1, 0])

    def same_round_relay(d):   # source 0, round 2: 3 is informed in round 2 and relays in the same round
        d["schedules"][0][1].append([3, 9])

    def sixth_round(d):        # source 0: the last call is moved to a sixth round
        d["schedules"][0].append([d["schedules"][0][4].pop()])

    def drop_round(d):         # source 5: the last round is dropped
        d["schedules"][5].pop()

    def swap_sources(d):       # sources 1 and 2 exchange schedules
        d["schedules"][1], d["schedules"][2] = d["schedules"][2], d["schedules"][1]

    def missing_source(d):     # only 22 schedules
        d["schedules"].pop()

    def parallel_edge(d):      # edge {0,1} listed twice in place of another edge
        d["edges"][-1] = [1, 0]

    def loop(d):
        d["edges"][-1] = [7, 7]

    def bool_label(d):         # true is not a vertex label
        d["edges"][d["edges"].index([0, 1])] = [0, True]

    def thirty_four(d):        # an extra edge
        d["edges"].append([0, 22])

    controls = [swap_edge, both_informed, not_matching, same_round_relay, sixth_round, drop_round,
                swap_sources, missing_source, parallel_edge, loop, bool_label, thirty_four]
    for change in controls:
        errors = object_errors(mutated(change))
        report(bool(errors), "%-16s rejected: %s" % (change.__name__, errors[0] if errors else "NOT REJECTED"))


# ---------------------------------------------------------------------------------------------- Part D

def first_failing_source(n, edges, rounds=MAX_ROUNDS):
    """Complete search: None if every vertex informs all n within `rounds` rounds, else a failing source."""
    neighbours = [0] * n
    for a, b in edges:
        neighbours[a] |= 1 << b
        neighbours[b] |= 1 << a
    full = (1 << n) - 1

    @lru_cache(maxsize=None)
    def finishes(informed, left):
        if informed == full:
            return True
        if left == 0 or bin(informed).count("1") << left < n:
            return False
        callers = [v for v in range(n) if informed >> v & 1 and neighbours[v] & ~informed]
        maximal = set()

        def extend(index, called, idle):
            if index == len(callers):
                if all(not (neighbours[c] & ~informed & ~called) for c in idle):
                    maximal.add(called)
                return
            caller = callers[index]
            extend(index + 1, called, idle + (caller,))
            options = neighbours[caller] & ~informed & ~called
            while options:
                bit = options & -options
                options ^= bit
                extend(index + 1, called | bit, idle)

        extend(0, 0, ())
        return any(finishes(informed | called, left - 1) for called in maximal)

    for source in range(n):
        if not finishes(1 << source, rounds):
            return source
    return None


def part_d(data):
    print("== Part D: composition probe (published-size minimum broadcast graph plus added vertices)")
    edges = [tuple(edge) for edge in data["edges"]]
    n = data["n"]
    report(first_failing_source(n, edges) is None, "complete search confirms the object itself (control)")
    # Known negative: without edge {0,1}, vertex 0 has degree one and reaches at most 1 + 2^4 = 17 < 23.
    report(first_failing_source(n, [e for e in edges if set(e) != {0, 1}]) is not None,
           "complete search rejects the object minus edge {0,1} (control: vertex 0 then has degree one)")

    def induced(removed):
        keep = [v for v in range(n) if v not in removed]
        label = {v: i for i, v in enumerate(keep)}
        return len(keep), [(label[a], label[b]) for a, b in edges if a not in removed and b not in removed]

    degree = [sum(v in edge for edge in edges) for v in range(n)]
    single = [v for v in range(n) if degree[v] == 2]
    found = [v for v in single if first_failing_source(*induced({v})) is None]
    report(not found, "none of the %d one-vertex deletions with 31 edges left is a broadcast graph on 22 vertices%s"
           % (len(single), "" if not found else ": %s" % found))
    pairs = [p for p in itertools.combinations(range(n), 2) if len(induced(set(p))[1]) == 28]
    found = [p for p in pairs if first_failing_source(*induced(set(p))) is None]
    report(not found, "none of the %d two-vertex deletions with 28 edges left is a broadcast graph on 21 vertices%s"
           % (len(pairs), "" if not found else ": %s" % found))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(here)
    data, raw = part_a(root)
    part_b(root, raw)
    if data is not None and not object_errors(data):
        part_c(data)
        part_d(data)
    print("problems: %d" % len(problems))
    print("CRITERION-CHECK " + ("PASS" if not problems else "FAIL"))
    sys.exit(0 if not problems else 1)


if __name__ == "__main__":
    main()
