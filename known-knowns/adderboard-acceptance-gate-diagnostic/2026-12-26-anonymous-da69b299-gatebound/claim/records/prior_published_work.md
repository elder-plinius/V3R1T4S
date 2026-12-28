# Prior published work on this gap (disclosed so the novelty check is not run blind)

This file lists work already known to be published on the GENERAL CLASS that this claim
touches: "a public acceptance script whose only predicate is output correctness, so a
submission that does not compute the function can pass it". The claim under judgement is
NOT the class claim — it is the narrow bound on ONE byte-pinned script, stated in
`CLAIM.md`. This file is disclosed so that a reviewer can see the bar and check it
independently rather than being surprised by it.

Known publications (recorded in this workspace's own dossier
`dossiers/diagnostic-adderboard-verifier-not-architecture-gate-v1.md` and in the panel
files of earlier cycles):

* `github.com/benedictbrady/addition-challenge` (2026-02-25) — names the gap and ships
  an anti-cheat for this very benchmark.
* `github.com/chi-binh-ta/adc-bench` — `anti_cheat.py`.
* arXiv:2604.15149, arXiv:2511.21654, arXiv:2605.12673, arXiv:2611.05590.
* `github.com/anas0099/agent-task-lint`.
* The benchmark's own known-unknowns page already states that `verify.py` checks accuracy
  only.

Consequence already accepted by the author of this package: the CLASS is published, and
the novelty of the class is NOT claimed. What is claimed here is a different object — the
exact minimum size of the smallest passing memorisation table for the byte-pinned script
`data/verify_live.py` (sha256
`1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9`), together with the
null control at that size. The minimum recorded before this claim was 9,909 distinct
entries; the claim under judgement is that the true minimum is 9,905.

Nothing above is a leaderboard record for the AdderBoard table; the benchmark's own
leaderboard was NOT re-fetched for this package, and no claim is made about the current
leaderboard standing.
