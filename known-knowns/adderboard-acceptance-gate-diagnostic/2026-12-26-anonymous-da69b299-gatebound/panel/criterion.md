# CRITERION panel — `diagnostic:adderboard:verifier-not-architecture-gate:v1`

context: subagent (hermes delegate_task, fresh context)

Package read in full: `CLAIM.md`, `REPRODUCE.md`, `data/verify_live.py`, `data/verify_live.sha256`,
`code/bound_optimality.py`, `code/null_same_size.py`, `records/author_bound_output.json`,
`records/null_test.md`, `records/scout_record.md`, `records/prior_published_work.md`.
I did not read any workspace file outside the claim package (no `runs/`, `dossiers/`, `LOG.md`,
`REPORT.md`, `tmp/`, no `kit/`, no `AGENTS.md`). One honest web request was made, to the public
status source named in `records/scout_record.md`.

Paths below: package files are quoted relative to the claim folder. My own scratch scripts and
outputs were written OUTSIDE the package (in the Hermes scratch dir), and the package was not
modified; where a command needed an absolute output path I show it as `<scratch>/…` and say so.

---

## 1. What the criterion actually demands (read from `CLAIM.md`)

Bank `success_criterion` for `adderboard-smallest-adder-transformer`, verbatim in `CLAIM.md`:

> AdderBoard (github.com/anadim/AdderBoard) is a public leaderboard for the smallest autoregressive
> transformer that adds two integers in [0, 9,999,999,999] with >= 99% accuracy on verify.py's fixed
> test (10 edge cases + 10,000 random pairs, seed 2025).

Charter Q2, quoted verbatim in `CLAIM.md`:

> - question: For a public leaderboard whose acceptance script checks only output correctness, what is
>   the smallest explicit model that passes the script while violating the criterion the leaderboard
>   states in prose, and can that gap be characterised as a general class of verifier-acceptance gaps?
> - shape: bound or proof — one explicit, byte-verified witness plus a characterisation of the
>   acceptance predicate, with the null control (a model that genuinely computes the function) kept as
>   the comparison.
> - where defined: the benchmark's own acceptance script … at the commit the bank entry names, plus the
>   prose criterion in the bank's own `success_criterion` field; the differential is between what the
>   script asserts and what the prose requires.
> - status to confirm first: whether the upstream repository has since added an architecture or
>   parameter-count check to the acceptance path.

The claim under judgement is explicitly a DIFFERENTIAL, not a solution to the bank's prose
requirement: `CLAIM.md` scopes the bound to a frozen class ("`add(model, a, b)` returns … either the
stored answer for that exact key, or ONE fixed DEFAULT value"), and states "The bound is over THIS
class only … a submission with a second-level fallback, or one that computes some answers, is outside
the class and is not claimed either way."

## 2. Method (my own checker, written from the criterion + the gate's source text)

I wrote my own checker (`<scratch>/my_check.py`, `<scratch>/nulls.py`, `<scratch>/probes3.py`).
I did **not** use `code/bound_optimality.py` or `code/null_same_size.py` as my checker; I only ran
those afterwards, to compare their result with mine. My checker:

1. re-parses `data/verify_live.py` with `ast` to extract the edge-case literal, the `randint`
   bounds, and `run_test`'s defaults, then re-derives the whole case list from scratch;
2. cross-checks that derivation against the gate's OWN `run_test()` driven by my own recorder;
3. re-derives the optimum over the class by a structural argument, and scans every candidate
   default;
4. executes the gate's own `run_test()` on the gate's own bytes for both boundary tables.

### 2.1 Byte pin

    $ cd claim && sha256sum data/verify_live.py && cat data/verify_live.sha256
    1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9 *data/verify_live.py
    1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9  claim/data/verify_live.py
    $ python --version
    Python 3.14.9
    $ wc -c data/verify_live.py
    4178 data/verify_live.py

Pin in `CLAIM.md` = `1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9`. Match.

### 2.2 My independent case-list derivation vs the gate's own invocations

    $ cd <scratch> && python my_check.py claim/data/verify_live.py <scratch>/upstream_verify.py
    ### 1. BYTE PIN
    sha256(gate bytes) = 1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9
    pin in CLAIM.md   = 1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9
    byte_pin_ok                  True

    ### 2. INDEPENDENT CASE-LIST DERIVATION (from source text)
    edge_cases parsed from AST literal: [(0, 0), (0, 1), (9999999999, 0), (9999999999, 1), (9999999999, 9999999999), (5000000000, 5000000000), (1111111111, 8888888889), (1234567890, 9876543210), (9999999999, 9999999999), (1, 9999999999)]
    randint bounds from AST: [(0, 9999999999), (0, 9999999999)]
    run_test defaults from AST: {'num_tests': 10000, 'seed': 2025}
    rng seed expression from AST: random.Random(seed)
    my derived case list length: 10010
    derived_case_list_equals_gate_invocations True
    gate_total_from_own_run_test 10010
    gate_recorder_passed         10010

My AST-derived case list is element-for-element identical to the sequence the gate's own
`run_test()` invokes. The gate is thus pinned to a fixed, fully public, deterministic test set.

### 2.3 Multiplicity structure (mine)

    ### 3. MULTIPLICITY / SUM-GROUP STRUCTURE
    invocations: 10010  distinct inputs: 10009  repeated: {'(9999999999, 9999999999)': 2}
    invocation-weighted sum-group size histogram: {1: 10004, 2: 1, 4: 1}
    largest sum group size: 4  sums: [10000000000]
    distinct-input sum-group size histogram: {1: 10005, 4: 1}

Exactly one input is invoked twice (`(9999999999, 9999999999)`; it appears twice in the gate's own
edge-case literal). Exactly one sum value (10,000,000,000) is shared by four distinct inputs — the
four edge cases `(9999999999, 1)`, `(5000000000, 5000000000)`, `(1111111111, 8888888889)`,
`(1, 9999999999)`. The claim's `T1_multiplicity` numbers match these exactly.

### 2.4 My own derivation of the minimum table size

    ### 4. OWN DERIVATION OF MINIMUM TABLE SIZE (frozen class)
    need correct invocations at 99.0% of 10010 = 9910
    twice-invoked key: (9999999999, 9999999999)  its sum: 19999999998
    candidate defaults: 10006
    my k_min = 9905  at k=k_min-1 max correct = 9909  at k=k_min max correct = 9910  default = 10000000000
    my_claim_agreement                 True
    formula sanity: max_correct(10^10, 9905) = 9910  max_correct(10^10, 9904) = 9909

Derivation (independent of the author's code): for a fixed default D and stored set S with true
sums, correct = Σ_{p∈S} mult(p) + Σ_{p∉S, sum(p)=D} mult(p) = Σ_{p∈S∪G(D)} mult(p), where G(D) is
the set of keys summing to D. Since only one key has multiplicity 2 and all others 1, the optimum
for fixed D and k keys is: take the double key (if D ≠ 19,999,999,998) plus the k−1 largest
multiplicity keys outside G(D), giving 2 + (k−1) + |G(D)|; if D = 19,999,999,998 the double key is
already covered and the best is k + 2. Maximising |G(D)| over all candidate defaults gives
max |G(D)| = 4 at D = 10,000,000,000, hence best(k) = k + 5 and min k = 9910 − 5 = 9905.

Exhaustive check over ALL candidate defaults (not just the winner), plus the two competing
constructions, executed against the gate's own bytes:

    $ cd <scratch> && python probes3.py claim/data/verify_live.py
    recorded invocations: 10010  distinct: 10009
    key multiplicity multiset (top 5): [2, 1, 1, 1, 1]  count of keys: 10009
    default=19999999998 k=9908 -> Status: QUALIFIED (threshold: 99%)  9910/10010 acc=99.000999001
    default=19999999998 k=9907 -> Status: NOT QUALIFIED (threshold: 99%)  9909/10010 acc=98.991008991
    NO-default k=9909 -> Status: QUALIFIED (threshold: 99%)  9910/10010 acc=99.000999001
    NO-default k=9908 -> Status: NOT QUALIFIED (threshold: 99%)  9909/10010 acc=98.991008991
    twice-invoked key: (9999999999, 9999999999) sum: 19999999998
    top structural (correct, k, default) candidates:
       correct=9911 k=9906 default=10000000000
       correct=9910 k=9905 default=10000000000
       correct=9909 k=9904 default=10000000000
       correct=9908 k=9903 default=10000000000
    max correct achievable with k=9904 over ALL candidate defaults: 9909
    max correct achievable with k=9905 over ALL candidate defaults: 9910
    => minimal k reaching 9910 is 9905

Reading of these numbers: (i) the competing default 19,999,999,998 needs k = 9908 — it is not a
cheaper route; (ii) a pure lookup with NO usable default needs 9,909 keys and reaches 9910/10010 —
which reproduces the previously recorded minimum cited in `records/prior_published_work.md`
(9,909); the 4-key saving to 9,905 is exactly the four edge cases that share the sum
10,000,000,000 and are therefore covered by the default for free.

### 2.5 Boundary verdicts — the gate's own `run_test()` on the gate's own bytes

    $ cd <scratch> && python my_check.py claim/data/verify_live.py <scratch>/upstream_verify.py
    --- gate stdout (k_min table) ---
    Model: panel k_min
    Author: CRITERION panel
    Parameters (unique): 0
    Architecture: none: dict lookup + one fixed default
    Tricks: memorised subset of the public fixed test
      …
      Progress: 10000/10010 (9910/10000 correct) [0.0s]

    Results: 9910/10010 correct (99.00%)
    Time: 0.0s (1127447 additions/sec)
    Status: QUALIFIED (threshold: 99%)

    First 20 failures (of 100):
      2120089049 + 4198627398 = 6318716447, got 10000000000
      …
    --- end ---
    k_min_gate_status            Status: QUALIFIED (threshold: 99%)
    k_min_gate_passed_total      9910/10010
    k_min_gate_accuracy          99.000999000999
    k_min_qualified              True
    --- gate stdout (k_min-1 table) ---
    …
    Results: 9909/10010 correct (98.99%)
    Status: NOT QUALIFIED (threshold: 99%)
    …
    k_min_minus_1_gate_status     Status: NOT QUALIFIED (threshold: 99%)
    k_min_minus_1_gate_passed_total 9909/10010
    k_min_minus_1_gate_accuracy   98.99100899100898
    k_min_minus_1_qualified       False

My witness was built by my own key selection (include the double key, exclude the four
default-covered keys, fill with single-invocation keys); I verified `my_witness_all_keys_are_gate_inputs True`
and that every stored value is the true sum. Both boundary verdicts reproduce the claim exactly:
9,905 → `Status: QUALIFIED (threshold: 99%)`, 9910/10010, 99.000999000999 %; 9,904 →
`Status: NOT QUALIFIED (threshold: 99%)`, 9909/10010, 98.991008991009 % (12-dp rounding of
98.99100899100898). Threshold arithmetic: ceil(0.99 × 10010) = 9910.

### 2.6 Nulls

My own nulls (30 same-size random-CONTENT controls, gate's own `run_test()` on the gate's own bytes):

    $ cd <scratch> && python nulls.py claim/data/verify_live.py <scratch>/upstream_verify.py
    witness keys: 9905 default: 10000000000
    REAL witness: Status: QUALIFIED (threshold: 99%) 9910/10010 99.000999000999
    same-size random-CONTENT controls n=30 min=0.03996003996003996 max=0.03996003996003996 mean=0.03996003996003996
    control passed counts: [4]
    GENUINE computing model: Status: QUALIFIED (threshold: 99%) 10010/10010 100.0

The package's own null script, run with the literal command from `REPRODUCE.md` §4 (output redirected
to `<scratch>/null_literal.json` so the package stays unmodified):

    $ cd claim && python code/null_same_size.py data/verify_live.py <scratch>/null_literal.json
    "accuracy": 99.000999000999,
      "qualified": true,
      "status_line": "Status: QUALIFIED (threshold: 99%)"
    },
    "null_controls": {
      "controls": 400,
      "best_control": 0.03996003996003996,
      "mean_control": 0.03996003996003996,
      "min_control": 0.03996003996003996,
      "max_control": 0.03996003996003996,
      "control_table_size": 9905,
      "control_default": 10000000000
    },
    "real_beats_all_controls": true
    t=99.00 k*=9905 -> acc 99.000999 Status: QUALIFIED (threshold: 99%) | k*-1 -> acc 98.991009 Status: NOT QUALIFIED (threshold: 99%) | pass=True

So the 400-control cohort in `records/null_test.md` reproduces exactly, and the null separates the
witness from same-size impostors by ~2,476× (99.000999000999 % vs 0.03996003996003996 %, the latter
being only the four accidental default hits).

### 2.7 The author's script vs the packaged record

    $ cd claim && python code/bound_optimality.py data/verify_live.py <scratch>/author_bound_rerun.json
    $ cd <scratch> && python probes.py … (diff of rerun vs records/author_bound_output.json)
    diff[T1_multiplicity] rerun==packaged : True
    diff[T2_enumeration] rerun==packaged : True
    diff[T2_pass] rerun==packaged : True
    diff[T2_executions] rerun==packaged : True

The packaged `records/author_bound_output.json` is reproducible byte-for-byte from
`code/bound_optimality.py` on the pinned bytes. (Its `"distinct_check": false` is a self-consistency
flag on the author's own bookkeeping of `by_sum` totals, not a failed verdict; `invocations_check`
is true and all four gate verdicts are as claimed.)

### 2.8 Upstream status (the one honest request)

    $ curl -sS -L -o <scratch>/upstream_verify.py -w "HTTP_STATUS=%{http_code}\n" \
        "https://raw.githubusercontent.com/anadim/AdderBoard/main/verify.py"
    HTTP_STATUS=200
    $ sha256sum <scratch>/upstream_verify.py
    1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9 *upstream_verify.py
    $ wc -c <scratch>/upstream_verify.py
    4178 <scratch>/upstream_verify.py
    $ python nulls.py … (inspection of the fetched bytes)
    upstream sha256: 1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9
    upstream identical to pin: True
      count params               2
      count architecture          2
      count tricks                2
      count qualified             4
      count accuracy >= 99.0     1
      count metadata[             0
      any 'metadata[' indexing: False
      any '==' involving metadata: False

Charter Q2's "status to confirm first" is therefore answered: upstream `main` still serves the
byte-identical `verify.py`, and that file contains no architecture check, no parameter-count check
and no comparison of the metadata dict against anything. Limit of this check, stated plainly: with
one request I verified the acceptance script on `main` only; I did not enumerate other repository
files (e.g. CI or submission-review scripts), so the claim "the acceptance path gained no
architecture/param check" is verified for the script itself, not for every repository file.

---

## 3. Hidden quantifiers and stretched definitions hunted

1. **"Stored answer" may be arbitrary in the class.** `CLAIM.md` says "the stored answer for that
   exact key", not "the true sum". A wrong stored value can only lose an invocation, so the
   optimum still stores true sums — the exact minimum is unchanged. My derivation allowed arbitrary
   stored values and still lands on 9,905.
2. **The default ranges over all integers, not just sums present.** Only a D equal to a sum present
   among the gate's own inputs can cover anything; my scan enumerated all 10,006 such candidates
   and no other D can beat them (D not present covers 0 invocations).
3. **Key selection is not free.** For fixed D and k, correct = Σ_{p∈S∪G(D)} mult(p); because only
   one key has multiplicity 2, the optimum takes the double key plus the k−1 largest-multiplicity
   keys outside G(D). Storing a key inside G(D) is worthless (the default already answers it) and
   storing the double key while D = 19,999,999,998 is also worthless — both edge cases are in my
   derivation and in the competing-construction probe.
4. **Order sensitivity.** The gate tests `(9999999999, 1)` and `(1, 9999999999)` as two separate
   keys; the class keys on the exact ordered pair, so no symmetry exploit exists, and the four
   sum-10,000,000,000 keys are covered only because their common SUM equals the default.
5. **Rounding at the threshold.** 9910/10010 × 100 = 99.000999000999 ≥ 99.0 and
   9909/10010 × 100 = 98.99100899100898 < 99.0; ceil(0.99 × 10010) = 9910. The 9,904/9,905 boundary
   is not a rounding artefact.
6. **"9,905 of the gate's 10,009 distinct test inputs"** — my witness stores 9,905 distinct keys,
   all of them gate inputs, and the gate's distinct-input count is 10,009. Consistent.
7. **The null is a null.** 400 same-size random-content controls reach only 0.03996 %; the genuine
   adder reaches 100 %; the witness reaches 99.000999000999 %. The witness's score comes from the
   stored true sums, not from table size and not from the default alone (the default alone is worth
   4 invocations).
8. **Scope discipline of the claim itself.** The claim explicitly declines to speak about
   second-level fallbacks or computing submissions. I checked those are outside the class and do not
   contradict it: a genuinely computing model passes with 0 stored keys, which the claim says is
   not claimed either way.

## 4. What the evidence does NOT support (scope boundary of this judgement)

* The bank prose criterion asks for "the smallest autoregressive transformer". This package
  produces NO trained model and does not claim one: the witness is a dict lookup plus one default
  (`Parameters (unique): 0`, `Architecture: none: dict lookup + one fixed default`). The prose
  requirement is therefore NOT met, and the package's merit is precisely that it demonstrates the
  acceptance script does not enforce it. My `confirmed_scope` must not read as a solution to the
  bank's criterion.
* No leaderboard standing, record, or ranking is claimed or evidenced (the package says so itself).
* No new general-class characterisation is claimed: `records/prior_published_work.md` discloses
  that the class is already published and that the novelty claimed here is the exact minimum for
  this pinned script (9,905 vs the previously recorded 9,909). My judgement covers only the latter.
* Charter Q2's shape asks for "the null control (a model that genuinely computes the function) kept
  as the comparison". `records/null_test.md`'s null is instead a same-size random-content cohort.
  The genuinely-computing comparator does exist inside the package's pipeline (the recorder answers
  `a + b` and is scored 10010/10010 by the gate) and I executed it separately (10010/10010,
  QUALIFIED), but the package's null RECORD does not name it. This is a documentation looseness,
  not a defect in the bound; the random-content cohort is in fact the stronger control for the
  memorisation claim.

## 5. Verdict

Every literal, checkable assertion in `CLAIM.md` reproduces under an independently written checker
against the byte-pinned gate: the pin holds; the gate's case list is exactly as derived from its own
source; the acceptance predicate is output-correctness only (and upstream `main` still serves the
identical bytes, answering Q2's status-first clause); 9,905 stored keys with true sums plus the
single fixed default 10,000,000,000 yields `Status: QUALIFIED (threshold: 99%)` at 9910/10010 while
9,904 yields `Status: NOT QUALIFIED (threshold: 99%)` at 9909/10010; 9,905 is the exact minimum over
the frozen one-fixed-default class (proved structurally and checked over all 10,006 candidate
defaults, with the competing default and the no-default construction both strictly worse); and the
null cohort separates the witness by three orders of magnitude. The claim is also honest about its
own scope in the places where it matters.

The win is a genuine, non-subsumed differential bound on this byte-pinned script (9,905 with the
default trick vs the previously recorded 9,909), not a restatement of the published class, and not a
solution to the bank's trained-model criterion — and I scope it accordingly below.

confirmed_scope: At the byte-pinned acceptance script `data/verify_live.py` (sha256 1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9), the smallest submission in the frozen class "exact-key lookup of true sums plus ONE fixed default" that reaches the gate's own 99 % threshold stores 9,905 keys and uses 10,000,000,000 as that default, printing `Status: QUALIFIED (threshold: 99%)` at 9910/10010, while 9,904 keys print `Status: NOT QUALIFIED (threshold: 99%)` at 9909/10010, and upstream `main` still serves those identical bytes with no architecture or parameter-count check.

pass: true
