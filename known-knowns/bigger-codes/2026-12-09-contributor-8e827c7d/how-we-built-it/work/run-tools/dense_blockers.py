"""Build exact frozen-incumbent conflict incidence with a shared dense face table."""
from ctypes import CDLL, c_size_t, c_uint
from math import comb
from pathlib import Path

import numpy as np

_U32 = np.ctypeslib.ndpointer(dtype=np.uint32, ndim=1, flags="C_CONTIGUOUS")
_U16 = np.ctypeslib.ndpointer(dtype=np.uint16, flags="C_CONTIGUOUS")


def blocker_table(n, w, distance, frozen, candidates, workers=12):
    """Return rows of 1-based frozen word IDs and the number of IDs per row."""
    deleted = distance // 2 - 1
    stride = comb(w, deleted)
    if not 0 <= deleted <= 3 or not 1 <= workers <= 64:
        raise ValueError("Expected distance 2–8 and 1–64 workers")
    frozen = np.asarray(frozen, dtype=np.uint32, order="C")
    candidates = np.asarray(candidates, dtype=np.uint32, order="C")
    ids = np.empty((len(candidates), stride), dtype=np.uint16)
    counts = np.empty(len(candidates), dtype=np.uint16)
    library = CDLL(str(Path(__file__).with_name("libdense_blockers.so")))
    fill = library.fill_blockers
    fill.argtypes = [c_uint, c_uint, c_uint, _U32, c_size_t, _U32, c_size_t,
                     _U16, _U16, c_uint]
    status = fill(n, deleted, workers, frozen, len(frozen), candidates, len(candidates),
                  ids, counts, stride)
    if status:
        raise ValueError(f"Dense blocker construction failed with status {status}")
    return ids, counts


class DenseBlockerIndex:
    """Maintain exact blocker counts as frozen words are released."""

    def __init__(self, n, w, distance, incumbent, frozen, workers=12):
        from itertools import combinations

        coordinates = tuple(1 << bit for bit in range(n))
        all_words = np.fromiter(map(sum, combinations(coordinates, w)), dtype=np.uint32,
                                count=comb(n, w))
        self.candidates = all_words[~np.isin(all_words, sorted(incumbent))]
        self.words = [0, *sorted(frozen)]
        self.word_id = {word: i for i, word in enumerate(self.words[1:], 1)}
        self.ids, self.initial = blocker_table(n, w, distance, self.words[1:],
                                               self.candidates, workers)
        self.pending = self.initial.copy()
        self.slots = np.arange(self.ids.shape[1])
        rows, columns = np.nonzero(self.slots < self.initial[:, None])
        owner = self.ids[rows, columns]
        self.by_owner = rows[np.argsort(owner, kind="stable")]
        self.offset = np.concatenate(([0], np.cumsum(np.bincount(owner, minlength=len(self.words)))))
        maximum = int(self.pending.max(initial=0))
        self.weights = [0, *(4 ** (maximum - count) for count in range(1, maximum + 1))]

    def initial_scores(self):
        scores = {}
        for word, owner in self.word_id.items():
            counts = np.bincount(self.pending[self.incident(owner)])
            scores[word] = sum(int(count) * weight for count, weight in zip(counts, self.weights))
        return scores

    def incident(self, owner):
        return self.by_owner[self.offset[owner]:self.offset[owner + 1]]

    def release(self, word, frozen):
        affected = self.incident(self.word_id[word])
        old_counts = self.pending[affected]
        self.pending[affected] -= 1
        updates = {}
        for old in np.unique(old_counts[old_counts > 1]):
            rows = affected[old_counts == old]
            valid = self.slots < self.initial[rows, None]
            counts = np.bincount(self.ids[rows][valid], minlength=len(self.words))
            delta = self.weights[old - 1] - self.weights[old]
            for owner in np.flatnonzero(counts):
                blocker = self.words[owner]
                if blocker in frozen:
                    updates[blocker] = updates.get(blocker, 0) + int(counts[owner]) * delta
        return updates

    def alternatives(self):
        return self.candidates[self.pending == 0].tolist()
