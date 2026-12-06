frozen_at: 2026-12-06T12:36:07Z
target: queens-graph-domatic-numbers p1; only tdom(Q_11).
criterion: 121 distinct squares assigned once to exactly 17 nonempty classes; check all 2057 square/class pairs for an attacker distinct from the tested square, using common row, column, or diagonal.
metric: count unsatisfied requirements; success only at zero, plus strict improvement on the current published lower bound.
threshold: 17 valid total-dominating classes; published Lauri corrected lower 16; do not broaden to an improved upper bound.
null_test: not needed because the target is an explicit finite combinatorial object checked exactly; exercise a swapped-square control expected to fail.
provenance: this is a fresh regeneration of a candidate found in an exploratory run before this date. Prior search methods and seed numbers were known; the previous resulting boards are not used as input.
construct: regenerate exact seven-square classes, use the earlier fifteen-class starting packing, then run local windows with seeds 82 and 181, up to 20000 windows each; choose the valid seed 82 output first, otherwise 181.
repair: run a separate annealer from the fifteen-class starting packing (seed 31, 1500 restarts, size shape 8) and exact defective-cell repair, without reading the first lens output. Failure does not negate an independently verified construction.
budget: light one-off, no overlap, max 50 minutes, no network on claim checker, no submission.
