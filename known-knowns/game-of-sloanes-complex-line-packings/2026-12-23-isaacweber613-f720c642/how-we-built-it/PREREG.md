# Preregistration for (7, 22)
This is the text of run 2026-12-23-1604's PREREG.v2.md, unchanged. It was written at the time below, before any search on this
cell. The cell was split into its own folder afterwards, when its value was already known; no threshold was changed.

# Preregistration, version 2
Change from version 1: more cells added, before any search on them in this run. Nothing else changed.
time: 2026-12-23T16:10:08Z
criterion (verbatim): Success means n unit vectors in C^d, 3 <= d <= 7, for a (d,n) row of the live leaderboard (https://github.com/gnikylime/GameofSloanes README table, re-fetched live immediately before claiming) whose coherence mu = max_{j<k} |<phi_j,phi_k>|, computed in mpmath at 40 digits after normalising each vector, is STRICTLY LOWER (direction: min) than the listed 'Best Coherence' by at least 1e-8 (the table's resolution and the maintainers' stated acceptance threshold), the row is not marked provably optimal, mu is at least the listed lower bound (a value below it means a bug), and the vectors are given to >= 16 significant digits in the repository's file format (real parts of all vectors vector-by-vector, then imaginary parts).

Judge: an mpmath checker at 40 digits written from the definition (normalise each vector, take the largest
|<phi_j,phi_k>| over all pairs), run on the saved text file in the table's layout.

Added cells (main grid, no result or open pull request here): (7, 22), (7, 21), (7, 18), (7, 17), (6, 43), (6, 39), (6, 23), (6, 21), (5, 37), (5, 35), (5, 31), (7, 27).

Cells: (4, 41), (4, 42), (4, 43), (4, 44), (4, 46), (4, 47), (4, 48), (4, 49), (5, 46), (5, 48), and (16, 80) if these stall.
Each cell is judged on its own; one object and one cell per claim. For (16, 80) the bar is this project's own 0.23423467743337.

Thresholds, all required for a win claim:
1. mu <= listed Best Coherence - 1e-8, and mu >= the listed lower bound, row not marked provably optimal.
2. Stricter novelty bar of this run: mu <= (best public packing found for the row) - 1e-8. That covers the live table,
   every open upstream pull request, the public objects of this project, and the linked third-party collections.
3. mu is also at least 1e-8 below any packing obtained by deleting vectors from a public packing with more vectors
   and polishing it locally.
4. Kicks of the best public files of the row, relaxed and polished, do not reach the value (control.py).
5. The row has no accepted result and no open pull request in this project. Earlier closed, unmerged claims are
   compared by value.

null_test: not needed because an explicit object is checked by a deterministic checker against a table value
