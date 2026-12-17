# PREREG: brainfuck-constants-shorter, step-unbounded strengthening

run: 2026-12-10-1629
target: brainfuck-constants-shorter

## Why this run exists

The 2026-12-10-0717 panel returned NOVELTY false because the Crunchfuck subpage already lists these
bars as the shortest under 5000 steps. The one surviving difference is that this enumeration decides
the whole length <= 10 space at any step count, including 10 cap hitters proven non-halting. This run
tests that strengthening as its own claim, and nothing wider.

## Claim, fixed before measurement

For each of the 22 cells whose page bar is 1 to 11, no canonical wrapping Brainfuck program of length
strictly below the bar halts with that value at any step count, and a program of exactly bar length
does halt with it.

## Prediction

- `enum_sound 10 wrap 2000000` yields 2,067,601 programs, 815,209 halts, 10 cap hitters, and
  `maxreal_halt 10`, `left_unavail 0`.
- `exact_t wrap 50000000` on the 10 cap hitters returns LOOP for all 10, none HALT, none UNRES.
- The L<=10 table reaches 25 values, 0 of them strictly shorter than their bar.
- Each of the 22 witnesses halts at exactly its bar length under `bf_check.py`.

## Decision rule

The claim stands only if all four predictions hold and a three-skeptic panel passes it. Any HALT or
UNRES among the 10 cap hitters kills the step-unbounded argument for this class.

null_test: not needed because the search is exhaustive and deterministic over the complete canonical class of length <= 10, and every cap hitter is decided by exact cycle detection rather than sampled.

## Provenance, stated honestly

This run was launched after the 0717 panel verdict. A first L<=10 enumeration ran at 21:29:28Z as part
of sizing the test; the frozen prediction above was then fixed at 21:29:56Z, and every measurement
file used by the claim is regenerated after that freeze.

freeze: 2026-12-10T21:29:56Z
