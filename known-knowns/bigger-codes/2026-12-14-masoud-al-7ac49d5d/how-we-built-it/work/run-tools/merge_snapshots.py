"""Reoptimize compatible subsets of cells' independently reached plateaus."""
import argparse
import os
from collections import Counter
from itertools import combinations
from pathlib import Path

from repair_d4_regions import bits, get_words, repair, save_words


def faces(word, deleted_bits):
    for removed in combinations(bits(word), deleted_bits):
        yield word ^ sum(removed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', type=int)
    parser.add_argument('distance', type=int)
    parser.add_argument('incumbent', type=Path)
    parser.add_argument('prefix', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--limit', type=int, default=3500)
    parser.add_argument('--seconds', type=float, default=45)
    parser.add_argument('--seed', type=int, default=683)
    args = parser.parse_args()
    incumbent = get_words(args.incumbent)
    snapshots = sorted(args.prefix.parent.glob(args.prefix.name + '.worker.*.snapshot.*'))
    frequency = Counter()
    distinct = set()
    for path in snapshots:
        words = frozenset(get_words(path))
        if words in distinct:
            continue
        distinct.add(words)
        frequency.update(words - incumbent)
    if not frequency:
        print(f'{len(snapshots)} snapshots, {len(distinct)} distinct, no new alternatives.', flush=True)
        return
    deleted_bits = args.distance // 2 - 1
    owner = {face: word for word in incumbent for face in faces(word, deleted_bits)}
    blockers = {
        word: {owner[face] for face in faces(word, deleted_bits) if face in owner}
        for word in frequency
    }
    chosen = sorted(frequency, key=lambda word: (len(blockers[word]), -frequency[word], word))
    chosen = chosen[:args.limit]
    movable = set().union(*(blockers[word] for word in chosen))
    print(f'{len(snapshots)} snapshots, {len(distinct)} distinct, {len(frequency)} total alternatives, '
          f'{len(chosen)} selected alternatives, {len(movable)} movable seed words.', flush=True)
    substitute = repair(args.n, sorted(movable), chosen, args.seconds, int(os.environ.get("CWC_REPAIR_WORKERS", "12")), args.seed,
                        distance=args.distance)
    if substitute is not None:
        save_words(args.output, (incumbent - movable) | substitute)


if __name__ == '__main__':
    main()
