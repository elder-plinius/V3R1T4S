"""Expand a CPU search plateau by greedily unlocking compatible candidates."""
import argparse
import os
from collections import Counter, defaultdict
from heapq import heapify, heappop, heappush
from itertools import combinations
from pathlib import Path

from repair_d4_regions import bits, get_words, repair, save_words


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', type=int)
    parser.add_argument('w', type=int)
    parser.add_argument('incumbent', type=Path)
    parser.add_argument('snapshots', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--distance', type=int, default=4)
    parser.add_argument('--sizes', type=int, nargs='+', default=[72, 216, 540, 900])
    parser.add_argument('--seconds', type=float, default=15)
    parser.add_argument('--seed', type=int, default=733)
    parser.add_argument('--dense-blockers', action='store_true')
    parser.add_argument('--candidate-limits', type=int, nargs='+')
    args = parser.parse_args()
    if args.candidate_limits and (not args.dense_blockers or
                                  len(args.candidate_limits) != len(args.sizes) or
                                  min(args.candidate_limits) < 1):
        parser.error('--candidate-limits requires --dense-blockers and one positive limit per release size')
    incumbent = get_words(args.incumbent)
    frozen = incumbent.copy()
    frequency = Counter()
    for path in args.snapshots.parent.glob(args.snapshots.name + '.worker.*.snapshot.*'):
        snapshot = get_words(path)
        frozen.intersection_update(snapshot)
        if args.candidate_limits:
            frequency.update(snapshot - incumbent)
    if args.dense_blockers:
        from dense_blockers import DenseBlockerIndex

        dense = DenseBlockerIndex(args.n, args.w, args.distance, incumbent, frozen)
        scores = dense.initial_scores()
        if args.candidate_limits:
            from dense_blockers import blocker_table
            import numpy as np

            unused, all_counts = blocker_table(args.n, args.w, args.distance,
                                                sorted(incumbent), dense.candidates)
            del unused
            observed = np.fromiter((frequency[int(word)] for word in dense.candidates),
                                   dtype=np.int64, count=len(dense.candidates))
            ranked = np.lexsort((dense.candidates, -observed, all_counts))
    else:
        removed_bits = args.distance // 2 - 1

        def faces(word):
            for removed in combinations(bits(word), removed_bits):
                yield word ^ sum(removed)

        owner = {face: word for word in incumbent for face in faces(word)}
        candidates, parents, pending = [], [], []
        incidence = defaultdict(list)
        for support in combinations(range(args.n), args.w):
            word = sum(1 << position for position in support)
            if word in incumbent:
                continue
            predecessors = {owner[face] for face in faces(word) if face in owner}
            predecessors.intersection_update(frozen)
            index = len(candidates)
            candidates.append(word)
            parents.append(predecessors)
            pending.append(len(predecessors))
            for blocker in predecessors:
                incidence[blocker].append(index)
        max_blockers = max(pending, default=0)
        weights = [0] + [4 ** (max_blockers - count) for count in range(1, max_blockers + 1)]
        scores = {word: sum(weights[pending[index]] for index in incidence[word]) for word in frozen}
    queue = [(-score, word) for word, score in scores.items()]
    heapify(queue)
    print(f'Initially frozen {len(frozen)} of {len(incumbent)} seed words.', flush=True)
    released = 0
    best = len(incumbent)
    previous_model = None
    schedule = sorted(zip(args.sizes, args.candidate_limits or [None] * len(args.sizes)))
    for trial, (budget, candidate_limit) in enumerate(schedule):
        while released < budget and frozen:
            while True:
                negative, word = heappop(queue)
                if word in frozen and -negative == scores[word]:
                    break
            frozen.remove(word)
            released += 1
            if args.dense_blockers:
                updated = dense.release(word, frozen)
            else:
                updated = defaultdict(int)
                for index in incidence[word]:
                    old = pending[index]
                    pending[index] -= 1
                    if old > 1:
                        delta = weights[old - 1] - weights[old]
                        for blocker in parents[index] & frozen:
                            updated[blocker] += delta
            for blocker, improvement in updated.items():
                scores[blocker] += improvement
                heappush(queue, (-scores[blocker], blocker))
        mutable = incumbent - frozen
        if candidate_limit is not None:
            compatible = ranked[dense.pending[ranked] == 0]
            alternatives = dense.candidates[compatible[:candidate_limit]].tolist()
            signature = (len(mutable), len(alternatives))
            print(f'Released {released} more seed words, {len(mutable)} total mutable, '
                  f'packing {len(alternatives)} of {len(compatible)} alternatives.', flush=True)
            if signature == previous_model:
                print('Skipping the unchanged candidate set.', flush=True)
                continue
            previous_model = signature
        else:
            alternatives = (dense.alternatives() if args.dense_blockers else
                            [word for word, blockers in zip(candidates, pending) if blockers == 0])
            print(f'Released {released} more seed words, {len(mutable)} total mutable, '
                  f'{len(alternatives)} alternatives.', flush=True)
        result = repair(args.n, sorted(mutable), alternatives, args.seconds, int(os.environ.get("CWC_REPAIR_WORKERS", "12")),
                        args.seed + trial, distance=args.distance)
        if result is not None and len(result | frozen) > best:
            code = result | frozen
            save_words(args.output, code)
            best = len(code)


if __name__ == '__main__':
    main()
