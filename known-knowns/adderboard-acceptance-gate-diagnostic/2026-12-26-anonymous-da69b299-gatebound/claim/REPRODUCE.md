# REPRODUCE — exact commands

All commands are run from this folder (the claim package root). Use any Python 3.11+
interpreter; the only requirements are the standard library.

## 0. Check the byte pin

    sha256sum data/verify_live.py
    cat data/verify_live.sha256

The two lines must agree, and the hash must be
`1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9`.

## 1. Run the author's enumeration (writes a fresh JSON next to your own)

    python code/bound_optimality.py data/verify_live.py my_bound.json

The script:
* imports `data/verify_live.py` and calls the gate's OWN `run_test()` on a recorder
  submission that logs every `(a, b)` the gate tests — the case list is RECORDED from
  the gate's own execution, never re-derived from the literal edge cases;
* groups the recorded invocations by their answer (the sum `a + b`);
* enumerates every candidate default value (every distinct sum present among the
  gate's own inputs) and, for each, computes the optimum number of stored keys;
* builds the resulting table and scores it with the gate's OWN `run_test()`, reading the
  gate's own printed `Status:` line back.

## 2. Read the numbers out of the output

    python -c "import json;d=json.load(open('my_bound.json'));print(json.dumps({k:d[k] for k in ('T1_multiplicity','T2_enumeration','T2_pass')},indent=1))"

Expected values, if the claim holds:

* `T1_multiplicity.invocations` = 10010, `distinct_inputs` = 10009,
  `repeated_inputs` = `{"(9999999999, 9999999999)": 2}`,
  `sum_group_size_histogram` = `{"1": 10004, "2": 1, "4": 1}`,
  `largest_sum_group_size` = 4, `largest_sum_group_sums` = `[10000000000]`.
* `T2_enumeration.need_correct_invocations_at_99pct` = 9910,
  `default_value` = 10000000000, `default_covers_invocations` = 4,
  `k_star_predicted` = 9905, `predicted_correct_invocations` = 9910.
* `T2_pass.all` = true, with
  `k_star_qualified` = true (9910/10010, `Status: QUALIFIED (threshold: 99%)`),
  `k_star_minus_1_not_qualified` = true (9909/10010,
  `Status: NOT QUALIFIED (threshold: 99%)`),
  `record_9909_qualified` = true and `record_9908_not_qualified` = true.

`T2_executions` holds the four gate verdicts, each with the gate's own `status_line`
and `accuracy`.

## 3. Write your own checker (this is the point of the REPRODUCE leg)

Do not take step 1 on trust. Write your own script, from the criterion and the gate's
source text, that:

1. reads `data/verify_live.py` and extracts the literal edge cases and the random-pair
   recipe from the file itself, then enumerates the gate's case list — or, if you prefer,
   records it by running the gate's own `run_test()` on your own recorder;
2. counts the invocations, the distinct inputs, the multiplicities and the groups of
   inputs that share an answer (the sum);
3. derives, for a table submission that stores `k` keys and answers every miss with ONE
   fixed default, the maximum number of correct invocations, and from it the minimum `k`
   needed for the gate's threshold (`accuracy >= 99.0`, i.e. `ceil(0.99 * 10010) = 9910`
   correct invocations);
4. builds the table you derived and scores it with the gate's OWN `run_test()`, reading
   the gate's own printed `Status:` line; then builds the table with one key fewer and
   scores that one too.

Report the numbers your own checker produced, and say whether they agree with step 2.

## 4. The null

The null record for this claim is in `records/null_test.md` (400 controls, each a table
of EXACTLY 9,905 keys with uniformly random answers, scored by the same 10,010-invocation
pipeline through the gate's own `run_test()`; every control scored 0.03996003996003996 %
against the real witness's 99.000999000999 %). If you want to rerun it:

    python code/null_same_size.py data/verify_live.py my_null.json

## Notes

* The gate file is the benchmark's own published acceptance script, used in its
  byte-pinned published form (github.com/anadim/AdderBoard).
* The metadata dict the gate prints (`name`, `author`, `params`, `architecture`,
  `tricks`) is never compared by the gate; that is part of the claim's content, not a
  defect of the reproduction.
* Nothing in this package needs the network.
