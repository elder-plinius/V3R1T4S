# CLAIM (to be judged by three fresh skeptics)

## The one-sentence claim

At the byte-pinned AdderBoard acceptance script (`data/verify_live.py`, sha256
`1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9`), a submission
whose `add()` performs no arithmetic and answers every key it does not store with ONE
fixed default value is printed `Status: QUALIFIED (threshold: 99%)` when it stores
**9,905** of the gate's **10,009** distinct test inputs together with their true sums
and answers every miss with the default 10,000,000,000 (9910/10010, accuracy
99.000999000999 %); a table of **9,904** entries is printed
`Status: NOT QUALIFIED (threshold: 99%)` (9909/10010, accuracy 98.991008991009 %) — and
9,905 is the exact minimum over that class of submissions. The bound is over THIS class
only (one fixed default): a submission with a second-level fallback, or one that
computes some answers, is outside the class and is not claimed either way.

## Target id

`diagnostic:adderboard:verifier-not-architecture-gate:v1`

## The criterion, verbatim

Charter Q2 (`charter.md` lines 22-29):

> - question: For a public leaderboard whose acceptance script checks only output correctness, what is the smallest explicit model that passes the script while violating the criterion the leaderboard states in prose, and can that gap be characterised as a general class of verifier-acceptance gaps?
> - shape: bound or proof — one explicit, byte-verified witness plus a characterisation of the acceptance predicate, with the null control (a model that genuinely computes the function) kept as the comparison.
> - where defined: the benchmark's own acceptance script <https://github.com/anadim/AdderBoard/blob/main/verify.py> at the commit the bank entry names, plus the prose criterion in the bank's own `success_criterion` field; the differential is between what the script asserts and what the prose requires.
> - status to confirm first: whether the upstream repository has since added an architecture or parameter-count check to the acceptance path.

Prose criterion of the benchmark itself (bank entry `adderboard-smallest-adder-transformer`,
quoted verbatim):

> AdderBoard (github.com/anadim/AdderBoard) is a public leaderboard for the smallest autoregressive transformer that adds two integers in [0, 9,999,999,999] with >= 99% accuracy on verify.py's fixed test (10 edge cases + 10,000 random pairs, seed 2025).

## The class of submission this claim is about (frozen before measurement)

A "table submission" is a module whose `add(model, a, b)` returns, for every input, either
the stored answer for that exact key, or ONE fixed DEFAULT value (the same value for every
miss). No arithmetic, no control flow beyond the lookup. The bound is stated over THIS
class only. A submission with a second-level fallback, or one that computes some answers,
is outside the class and is not claimed either way.

## What is in this package

| file | what it is |
|---|---|
| `data/verify_live.py` | the byte-pinned acceptance script, exactly as fetched |
| `data/verify_live.sha256` | its sha256, for a one-command check |
| `code/bound_optimality.py` | the enumeration that produced the bound (reads the gate, records the gate's own case list, scores candidates with the gate's own `run_test()`) |
| `records/scout_record.md` | the status source, the fetch time, the HTTP status and the sha256 of the fetched bytes |
| `records/author_bound_output.json` | the author's run output of `code/bound_optimality.py` — this is the material to be CHECKED, not to be believed |
| `records/prior_published_work.md` | work already known to be published on this gap, disclosed so the novelty check is not run against a blank field |
| `REPRODUCE.md` | the exact commands to rerun everything in a fresh shell |

No notes, no reasoning, no verdict of the author are included. The judge writes its own
checker from the criterion above.

## Credit

AdderBoard and its `verify.py` are the work of the benchmark's authors
(github.com/anadim/AdderBoard); the acceptance script quoted here is theirs and is used
here in its byte-pinned published form.
