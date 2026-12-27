"""Use CP-SAT to reoptimize full feasible pools in several seeded Johnson balls."""
import argparse
from collections import defaultdict, deque
from itertools import combinations
from pathlib import Path
from random import Random

import numpy as np
from ortools.sat.python import cp_model


def bits(word):
    while word:
        bit = word & -word
        yield bit
        word ^= bit


def get_words(path):
    return {int(line, 16) for line in path.read_text().splitlines()
            if line and not line.startswith(("#", "$"))}


def save_words(path, words):
    pending = path.with_suffix(".tmp")
    pending.write_text("".join(f"{word:08X}\n" for word in sorted(words)))
    pending.replace(path)


def choose_regions(n, w, seed, radius, tries, rng):
    occupied = {word ^ bit: index for index, word in enumerate(seed) for bit in bits(word)}
    options = []
    centers = []
    base = set(seed)
    for support in combinations(range(n), w):
        word = sum(1 << coordinate for coordinate in support)
        if word in base:
            continue
        blockers = tuple(occupied[face] for bit in bits(word) if (face := word ^ bit) in occupied)
        options.append((word, blockers))
        if len(blockers) <= 2:
            centers.append(word)
    if not centers:
        centers = [word for word, _ in options]
    start_array = np.array(seed, dtype=np.uint32)
    estimates = []
    for center in rng.sample(centers, min(tries, len(centers))):
        nearby = np.bitwise_count(start_array ^ np.uint32(center)) <= 2 * radius
        # Use Python booleans for the inner loop over prospective candidates.
        nearby = nearby.tolist()
        movable = [word for word, included in zip(seed, nearby) if included]
        if not movable:
            continue
        allowed = [word for word, blockers in options if all(nearby[i] for i in blockers)]
        estimates.append((len(allowed) / len(movable), center, movable, allowed))
    return sorted(estimates, key=lambda region: (-region[0], region[1]))


def alternatives_reachable_from_unmatched(blockers):
    # A maximum matching allows every chosen unreachable alternative to be
    # replaced by its own matched incumbent. Reachable alternatives never
    # conflict with those incumbents.
    alternative_match, incumbent_match = {}, {}
    while True:
        roots = [word for word in blockers if word not in alternative_match]
        level = dict.fromkeys(roots, 0)
        queue = deque(roots)
        shortest = None
        while queue:
            word = queue.popleft()
            if shortest is not None and level[word] >= shortest:
                continue
            for incumbent in blockers[word]:
                partner = incumbent_match.get(incumbent)
                if partner is None:
                    shortest = level[word]
                elif partner not in level:
                    level[partner] = level[word] + 1
                    queue.append(partner)
        if shortest is None:
            return set(level)

        for root in roots:
            if root not in level:
                continue
            path = [(root, iter(blockers[root]))]
            links = []
            while path:
                word, neighbors = path[-1]
                incumbent = next(neighbors, None)
                if incumbent is None:
                    level.pop(word)
                    path.pop()
                    if path:
                        links.pop()
                    continue
                partner = incumbent_match.get(incumbent)
                if partner is None and level[word] == shortest:
                    for (chosen, _), replacement in zip(path, [*links, incumbent]):
                        alternative_match[chosen] = replacement
                        incumbent_match[replacement] = chosen
                    break
                if partner in level and level[partner] == level[word] + 1:
                    links.append(incumbent)
                    path.append((partner, iter(blockers[partner])))


def peel_private_blockers(region_seed, alternatives, deleted):
    # A candidate with a private incumbent blocker can be dropped safely.
    # Any solution using it can swap it for that incumbent at equal size.
    owner = {word ^ sum(removed): word for word in region_seed
             for removed in combinations(bits(word), deleted)}
    blockers = {
        word: {owner[face] for removed in combinations(bits(word), deleted)
               if (face := word ^ sum(removed)) in owner}
        for word in alternatives
    }
    incidence = defaultdict(set)
    for word, parents in blockers.items():
        for blocker in parents:
            incidence[blocker].add(word)
    queue = [next(iter(words)) for words in incidence.values() if len(words) == 1]
    while queue:
        word = queue.pop()
        parents = blockers.pop(word, None)
        if parents is None:
            continue
        for blocker in parents:
            remaining = incidence[blocker]
            remaining.remove(word)
            if len(remaining) == 1:
                queue.append(next(iter(remaining)))
    reachable = alternatives_reachable_from_unmatched(blockers)
    used = set().union(*(blockers[word] for word in reachable))
    fixed = set(region_seed) - used
    return [word for word in alternatives if word in reachable], fixed


def repair(n, region_seed, alternatives, seconds, workers, random_seed, distance=4,
           improvement_only=False, label='', peel=False):
    fixed = set()
    if peel:
        remaining, fixed = peel_private_blockers(region_seed, alternatives, distance // 2 - 1)
        print(f"{label}Peeled {len(alternatives) - len(remaining)} alternatives; "
              f"fixed {len(fixed)} incumbents.", flush=True)
        if not remaining:
            print(f"{label}INFEASIBLE after peeling" if improvement_only else
                  f"{label}OPTIMAL after peeling; repair bound {len(region_seed)}", flush=True)
            return None
        alternatives = remaining
        region_seed = [word for word in region_seed if word not in fixed]
    model = cp_model.CpModel()
    variables = {}
    lower, upper = defaultdict(list), defaultdict(list)
    universe = (1 << n) - 1
    seed_set = set(region_seed)
    for word in [*region_seed, *alternatives]:
        var = model.new_bool_var(f"x{word:x}")
        variables[word] = var
        for removed in combinations(bits(word), distance // 2 - 1):
            lower[word ^ sum(removed)].append(var)
        if distance == 4:
            for bit in bits(universe ^ word):
                upper[word | bit].append(var)
        if not improvement_only:
            model.add_hint(var, int(word in seed_set))
    for mapping in (lower, upper):
        for group in mapping.values():
            if len(group) > 1:
                model.add_at_most_one(group)
    total = sum(variables.values())
    model.add(total >= len(region_seed) + int(improvement_only))
    if not improvement_only:
        model.maximize(total)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = seconds
    solver.parameters.num_workers = workers
    solver.parameters.random_seed = random_seed
    solver.parameters.symmetry_level = 0
    result = solver.solve(model)
    status = solver.status_name(result)
    bound = "" if improvement_only else f"; repair bound {solver.best_objective_bound + len(fixed):g}"
    print(f"{label}{status} in {solver.wall_time:.2f}s{bound}", flush=True)
    if result in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        if improvement_only or solver.objective_value > len(region_seed):
            return fixed | {word for word, var in variables.items() if solver.value(var)}
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("w", type=int)
    parser.add_argument("start", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--radius", type=int, default=3)
    parser.add_argument("--samples", type=int, default=30)
    parser.add_argument("--attempts", type=int, default=5)
    parser.add_argument("--seconds-per-attempt", type=float, default=12)
    parser.add_argument("--workers", type=int, default=12)
    parser.add_argument("--seed", type=int, default=19)
    args = parser.parse_args()
    seed = get_words(args.start)
    regions = choose_regions(args.n, args.w, sorted(seed), args.radius, args.samples, Random(args.seed))
    print(f"Scored {len(regions)} candidate regions. Each solve can use {args.workers} workers.", flush=True)
    for attempt, (_, center, movable, allowed) in enumerate(regions[:args.attempts], 1):
        print(f"Region {attempt}: center {center:08X}, {len(movable)} movable words, "
              f"{len(allowed)} available alternatives.", flush=True)
        substitute = repair(args.n, movable, allowed, args.seconds_per_attempt, args.workers,
                            args.seed + attempt)
        if substitute is not None:
            result = (seed - set(movable)) | substitute
            assert len(result) > len(seed)
            save_words(args.output, result)
            return
    print("No improving region repair found.", flush=True)


if __name__ == "__main__":
    main()
