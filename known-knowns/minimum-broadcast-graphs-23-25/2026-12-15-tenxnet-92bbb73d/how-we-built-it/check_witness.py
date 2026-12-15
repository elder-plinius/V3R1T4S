#!/usr/bin/env python3
"""Check a 23-vertex broadcast witness with 33 or 34 edges and five rounds."""

import argparse
import json
from pathlib import Path


def check_witness(witness):
    n = witness["n"]
    edges = [tuple(edge) for edge in witness["edges"]]
    if n != 23 or len(edges) not in (33, 34) or len(set(edges)) != len(edges):
        raise ValueError("Expected 23 vertices and 33 or 34 distinct edges")
    if any(not 0 <= source < target < n for source, target in edges):
        raise ValueError("An edge has invalid endpoints or ordering")
    edge_set = set(edges)
    schedules = witness["schedules"]
    if len(schedules) != n:
        raise ValueError("Expected one schedule per origin")

    for origin, schedule in enumerate(schedules):
        if len(schedule) != 5:
            raise ValueError(f"Origin {origin} must have exactly five rounds")
        informed = {origin}
        for round_number, calls in enumerate(schedule, 1):
            callers, recipients = set(), set()
            for source, target in calls:
                if (source not in informed or source in callers
                        or target in informed or target in recipients
                        or tuple(sorted((source, target))) not in edge_set):
                    raise ValueError(f"Invalid call {source}→{target} in "
                                     f"round {round_number} from origin {origin}")
                callers.add(source)
                recipients.add(target)
            informed.update(recipients)
        if len(informed) != n:
            raise ValueError(f"Origin {origin} did not reach all vertices")
    return len(edges)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("witness", type=Path)
    arguments = parser.parse_args()
    edge_count = check_witness(json.loads(arguments.witness.read_text()))
    print(f"VERIFIED: all 23 origins broadcast in five rounds using {edge_count} edges.")


if __name__ == "__main__":
    main()
