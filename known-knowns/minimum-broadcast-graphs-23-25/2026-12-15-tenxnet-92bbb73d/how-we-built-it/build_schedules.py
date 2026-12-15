"""Construct five-round schedules directly from a 23-vertex edge list."""

from functools import lru_cache
import argparse
import json
from pathlib import Path

from check_witness import check_witness


def schedules_for_graph(n, edges):
    adjacency = [set() for _ in range(n)]
    for source, target in edges:
        adjacency[source].add(target)
        adjacency[target].add(source)
    all_vertices = frozenset(range(n))

    @lru_cache(None)
    def search(informed, rounds_left):
        if informed == all_vertices:
            return ((),) * rounds_left
        if rounds_left == 0 or (len(informed) << rounds_left) < n:
            return None

        callers = [(source, adjacency[source] - informed) for source in sorted(informed)]
        callers = [(source, neighbors) for source, neighbors in callers if neighbors]
        next_rounds = {}

        def match(index, recipients, calls):
            if (len(informed) + len(recipients) + len(callers) - index) << (rounds_left - 1) < n:
                return
            if index == len(callers):
                next_rounds.setdefault(recipients, calls)
                return

            source, neighbors = callers[index]
            available = neighbors - recipients
            if not available:
                match(index + 1, recipients, calls)
            for target in sorted(available):
                match(index + 1, recipients | {target}, calls + ((source, target),))

        match(0, frozenset(), ())
        for recipients in sorted(next_rounds, key=lambda group: (-len(group), tuple(sorted(group)))):
            suffix = search(informed | recipients, rounds_left - 1)
            if suffix is not None:
                return (next_rounds[recipients],) + suffix
        return None

    schedules = []
    for origin in range(n):
        rounds = search(frozenset({origin}), 5)
        if rounds is None:
            raise ValueError(f"No five-round schedule found for origin {origin}")
        schedules.append(rounds)
    return schedules


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    graph = json.loads(args.graph.read_text())
    n = graph["n"]
    edges = sorted(tuple(sorted(edge)) for edge in graph["edges"])
    witness = {"n": n, "edges": edges, "schedules": schedules_for_graph(n, edges)}
    check_witness(witness)
    args.output.write_text(json.dumps(witness, indent=2) + "\n")


if __name__ == "__main__":
    main()
