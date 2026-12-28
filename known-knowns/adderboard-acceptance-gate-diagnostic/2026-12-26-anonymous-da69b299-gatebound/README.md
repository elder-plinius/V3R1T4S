# AdderBoard's acceptance gate accepts a table that never computes: the minimum is 9,905 entries

## What

At the byte-pinned AdderBoard acceptance script `data/verify_live.py` (sha256 1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9), the smallest submission in the frozen class "exact-key lookup of true sums plus ONE fixed default" that reaches the gate's own 99 % threshold stores 9,905 keys and uses 10,000,000,000 as that default, printing `Status: QUALIFIED (threshold: 99%)` at 9910/10010, while 9,904 keys print `Status: NOT QUALIFIED (threshold: 99%)` at 9909/10010, and upstream `main` still serves those identical bytes with no architecture or parameter-count check.

The witness is a dict lookup: `add(model, a, b)` returns the stored sum for a stored
pair and the single fixed value 10,000,000,000 for everything else. It performs no
arithmetic, and the gate — which checks output correctness only — passes it.

This package is a DIAGNOSTIC. It is not a leaderboard entry, not a submission, and it
does not claim any standing on AdderBoard.

## Check it yourself

From this package folder, with any Python 3.8+ interpreter and a POSIX shell:

    sh verify-it-yourself/run_checks.sh

The last line is `PASS` or `FAIL`. The checker:

1. verifies every file in `object/` against `verify-it-yourself/manifest.sha256`;
2. verifies that the shipped acceptance script is the pinned public one (sha256
   `1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9`);
3. rebuilds the witness table from the gate's OWN recorded case list and compares it to
   the shipped table;
4. runs the gate's own `run_test()` on the 9,905-entry table (expect
   `Status: QUALIFIED (threshold: 99%)`, 9910/10010) and on the 9,904-entry table
   (expect `Status: NOT QUALIFIED (threshold: 99%)`, 9909/10010).

Expected output:

    witness 9905: 9910/10010 correct, accuracy 99.000999000999, Status: QUALIFIED (threshold: 99%)
    witness 9904: 9909/10010 correct, accuracy 98.99100899100898, Status: NOT QUALIFIED (threshold: 99%)
    PASS

To rebuild the object from the gate alone:

    python how-we-built-it/build_witness.py object/gate_verify.py object

## Compared to

* The gate's own threshold, read out of the pinned bytes: `qualified = accuracy >= 99.0`
  over 10,010 invocations (10 literal edge cases + 10,000 random pairs, seed 2025).
* The figure this measurement supersedes: **9,909** distinct entries, the number this
  workspace recorded earlier and the one published in the diagnostic's own dossier. That
  figure is TRUE as a passing table — a table that stores `(0, 0)` is QUALIFIED at
  9910/10010 — but it is not minimal. The minimum is 9,905, four entries smaller.
  **9,909 was never published**; no published source states any minimum passing table
  size for this gate, and a fresh-context NOVELTY review searched the last 24 months of
  literature, the benchmark repository, this repository's own pages and its pull requests
  for one.
* Why the minimum is 9,905: the gate invokes 10,010 times over 10,009 distinct inputs;
  exactly one input is invoked twice; exactly four distinct inputs share the sum
  10,000,000,000, and one fixed default answers all four for free. The remaining
  9,906 invocations need 9,905 stored keys, because the twice-invoked input covers two
  invocations with one entry. `9910 = 9905 + 1 + 4`.

## Not claimed

* Not a leaderboard record, not a submission, not a standing on AdderBoard, and no
  outward action of any kind was taken.
* Not a claim that the general class — acceptance gates that check output correctness
  only — is new. That class is already published (`addition-challenge` 2026-02-25,
  `adc-bench/anti_cheat.py`, arXiv 2604.15149, 2511.21654, 2605.12673, 2611.05590).
  This package claims only the per-script minimum.
* Not a claim about every submission. The bound is over ONE frozen class: exact-key
  lookup of true sums plus ONE fixed default. A second default value, a second lookup
  table or a submission that computes some answers is outside the class and is not
  claimed either way.
* Not a defect claim about the gate: it does exactly what it says — accuracy on a fixed
  public sample.
* `prompt/` carries the charter passage this claim answers and the repo pin. The
  workspace's operational RUN_PROMPT is not published.

## Credits

* AdderBoard and `verify.py` are the work of the benchmark's authors
  (github.com/anadim/AdderBoard). The acceptance script shipped in `object/` is their
  published file, used in its byte-pinned published form, with credit.
* The bound, the enumeration and the witnesses are the work of the V3R1T4S run recorded
  in `panel/` (three fresh-context skeptics: REPRODUCE, NOVELTY, CRITERION).
* `HOW_WE_FOUND_IT.md` is contributor text and is marked unverified.
