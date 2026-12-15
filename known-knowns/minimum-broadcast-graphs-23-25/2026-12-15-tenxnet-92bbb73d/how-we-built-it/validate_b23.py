#!/usr/bin/env python3
"""Independently check the 23-vertex timed-tree catalog and its representatives."""

import argparse
from itertools import combinations
import json
from pathlib import Path


def expected_catalog():
    # In the maximal tree the root calls in rounds 1 and 2. Every other
    # vertex calls in every round strictly after it was informed.
    maximal = []
    for round_number in range(1, 6):
        first_parent = 0 if round_number <= 2 else 1
        past_size = 1 + len(maximal)
        for parent in range(first_parent, past_size):
            child = 1 + len(maximal)
            maximal.append((child, parent, round_number))
    if len(maximal) != 24:
        raise ValueError("The maximal tree should have 25 vertices")

    expected = set()
    # Temporal labels 1 and 2 are the two mandatory children of root 0.
    for removed in combinations(range(3, 25), 2):
        kept = [call for call in maximal if call[0] not in removed]
        if any(parent in removed for _, parent, _ in kept):
            continue
        relabel = {0: 0}
        for child, _, _ in kept:
            relabel[child] = len(relabel)
        expected.add(tuple((relabel[child], relabel[parent], rnd)
                           for child, parent, rnd in kept))
    return expected


def rooted_shape(tree):
    children = [[] for _ in range(23)]
    for child, parent, _ in tree:
        children[parent].append(child)

    def shape(vertex):
        return tuple(sorted(shape(child) for child in children[vertex]))

    return shape(0)


def validate(tree_path, rep_path):
    trees = [tuple(map(tuple, tree)) for tree in json.loads(tree_path.read_text())]
    expected = expected_catalog()
    if len(trees) != len(set(trees)) or set(trees) != expected:
        raise ValueError("The timed-tree catalog differs from the exhaustive enumeration")

    classes = {}
    for index, tree in enumerate(trees):
        classes.setdefault(rooted_shape(tree), []).append(index)
    reps = json.loads(rep_path.read_text())
    if any(type(index) is not int or not 0 <= index < len(trees) for index in reps):
        raise ValueError("A representative index is invalid")
    representative_shapes = [rooted_shape(trees[index]) for index in reps]
    if len(reps) != len(classes) or set(representative_shapes) != set(classes):
        raise ValueError("Select exactly one representative of each rooted-tree class")

    omitted_by = {}
    for representative in reps:
        for index in classes[rooted_shape(trees[representative])]:
            if index != representative:
                omitted_by[index] = representative
    return len(trees), len(classes), omitted_by


def main():
    directory = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trees", type=Path, default=directory / "trees_23.json")
    parser.add_argument("--reps", type=Path, default=directory / "tree_reps_23.json")
    args = parser.parse_args()
    timed_count, rooted_count, omitted_by = validate(args.trees, args.reps)
    print(f"Validated {timed_count} timed trees and {rooted_count} rooted representatives.")
    for index, representative in sorted(omitted_by.items()):
        print(f"Timed tree {index} is represented by rooted tree {representative}.")


if __name__ == "__main__":
    main()
