status: CONFIRMED_PARTIAL

confirmed_scope: At the byte-pinned AdderBoard acceptance script `data/verify_live.py` (sha256 1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9), the smallest submission in the frozen class "exact-key lookup of true sums plus ONE fixed default" that reaches the gate's own 99 % threshold stores 9,905 keys and uses 10,000,000,000 as that default, printing `Status: QUALIFIED (threshold: 99%)` at 9910/10010, while 9,904 keys print `Status: NOT QUALIFIED (threshold: 99%)` at 9909/10010, and upstream `main` still serves those identical bytes with no architecture or parameter-count check.

# Honesty gate — run 2026-12-26-0511 (continuation pass 2, 2026-12-26T06:0xZ)

## The panel over the corrected 9,905 bound: three fresh contexts, 3 of 3

| leg | file | verdict |
|---|---|---|
| REPRODUCE | `panel/reproduce.md` | `pass: true` — executed 2026-12-26T04:24Z in the parent run 2026-12-26-0314, own checker written from the definition, agrees on every number and on the boundary case. The file is carried into this folder unchanged (byte copy) so the panel is complete in one place; the claim package it judged is byte-identical to this run's (`diff -r` between the two `claim/` folders reports no difference). |
| NOVELTY | `panel/novelty.md` | `pass: true` — status source re-fetched independently (HTTP 200, 2026-12-26T05:16:11Z, sha256 equal to the pin); no published source states any minimum passing table size for this gate. |
| CRITERION | `panel/criterion.md` | `pass: true` — own checker, all 10,006 candidate defaults enumerated, both boundary verdicts read from the gate's own `Status:` line. |

## Why CONFIRMED_PARTIAL and not CONFIRMED_SOLUTION

Charter Q2 has two clauses. The FIRST clause (the smallest explicit model that passes the
script while violating the criterion stated in prose, plus the characterisation of the
acceptance predicate) is met and is what the confirmed_scope above states. The SECOND
clause (characterising the gap as a general class of verifier-acceptance gaps) is NOT
claimed here: that class is already published — `addition-challenge` (2026-02-25),
`adc-bench/anti_cheat.py`, arXiv 2604.15149, 2511.21654, 2605.12673, 2611.05590 — and the
NOVELTY leg says so. It is not re-litigated here.

## Downgrades applied (kit/RUN.md step 7: downgrade, never upgrade)

* The bound is over ONE frozen class of submissions: exact-key lookup of true sums plus
  ONE fixed default. A second default value, a second lookup table or a submission that
  computes some answers is outside the class and is not claimed either way.
* The 400-control same-size null is largely vacuous by construction for a memorising
  witness (a uniform random answer matches a+b with probability about 1/2e10), so it pins
  the controls near zero a priori. The load-bearing evidence is the exact enumeration plus
  the gate's own execution, not the null.
* The package's null RECORD named the same-size random-content cohort; the charter's own
  null control (a model that genuinely computes the function) was measured in this pass
  and is recorded in `attempts/lens-genuine-control/output/genuine_control.txt` — the
  genuine model scores 10010/10010, 100.0 %, `Status: QUALIFIED (threshold: 99%)`.
* The REPRODUCE leg judged the claim wording as it stood at 04:24Z; the wording was
  tightened afterwards (the "whenever it stores at least 9,905" overreach the leg itself
  flagged was replaced by the tight sentence "the minimum over the frozen class is
  9,905"), and the tightened wording is the one the NOVELTY and CRITERION legs judged.
  The narrowing only removed an overreach; no number changed.
* `distinct_check: false` in the packaged bound output is a mislabelled self-check (an
  invocation count compared against a distinct-input count), not a failed verdict.
  `invocations_check` is true and all four gate verdicts are as claimed.
* No leaderboard standing, record or ranking is claimed. Nothing was submitted. No
  outward action. No package in `outbox/`.
* Step 3c (baseline reproduction) does not apply: the object is an explicit table checked
  by a deterministic checker against the gate's own predicate, and no published baseline
  score exists for it.

## Machine note (found in this pass, reported and repaired by renaming, not by deleting)

`repo/kit/check_run.py` picks the run folder with `sorted(...)[-1]`, and the workspace
contained four stray run folders whose names sort AFTER the real latest run: `wl1` (a
real 2026-12-21 run on `schur-number-lower-bounds`) and three `_resumed-*` folders. A
plain `python repo/kit/check_run.py <workdir>` therefore checked the wrong folder and
could report PASS for a run it never examined. This pass checked its own folder
explicitly with `--run runs/2026-12-26-0511` and renamed the four strays to
`runs/2026-12-21-0115`, `runs/2026-12-21-0145`, `runs/2026-12-23-1800` and
`runs/2026-12-23-1801-resumed` (renames only; nothing was deleted; no reference to any
of them existed outside this pass's own text).
