# The charter passage this claim answers

Published part of the workspace charter, restricted to the quarry this package answers.
The remaining quarries of the charter are not published here.

### Q2 — Verifier-blindness of public benchmark gates

- id: `diagnostic:adderboard:verifier-not-architecture-gate:v1`
- question: For a public leaderboard whose acceptance script checks only output
  correctness, what is the smallest explicit model that passes the script while
  violating the criterion the leaderboard states in prose, and can that gap be
  characterised as a general class of verifier-acceptance gaps?
- shape: bound or proof — one explicit, byte-verified witness plus a characterisation of
  the acceptance predicate, with the null control (a model that genuinely computes the
  function) kept as the comparison.
- where defined: the benchmark's own acceptance script, plus the prose criterion in the
  bank's own `success_criterion` field; the differential is between what the script
  asserts and what the prose requires.
- status to confirm first: whether the upstream repository has since added an
  architecture or parameter-count check to the acceptance path.
- why us: the class of failure here — a benchmark whose gate is weaker than its stated
  criterion — recurs across every leaderboard in the themes, and one well-characterised
  instance with a reusable null control is worth more than a hundred leaderboard entries.
- weight: 4
- wild: yes

This package answers the FIRST clause of that question and the `shape` requirement. It
does not answer the second clause (the general class), which is already published.
