context: delegate_task fresh context (REPRODUCE)

# REPRODUCE verdict — AdderBoard memorisation-table minimum size

**I could reproduce the claim.** I wrote my own checker from the criterion and
from the gate's own source text, in a scratch directory OUTSIDE the claim
package (no file was added inside the package; the only package-side write is
the `data/__pycache__` byte-compiled artefact that Python creates on import of
`data/verify_live.py`, which was already present before my run).

Verdict: **AGREE** with the claim. Every number in the claim is reproduced by
my own execution, including the boundary case.

---

## 1. What the gate is, read out of the file itself

I parsed `data/verify_live.py` with `ast` and read the criterion's objects out
of the source rather than trusting any summary:

* `run_test()` defaults: `num_tests=10000`, `seed=2025` (defaults of
  `run_test()`, not module-level names).
* `edge_cases` is a **local list inside `run_test()`**, 10 literal pairs:
  `(0,0)`, `(0,1)`, `(9999999999,0)`, `(9999999999,1)`, `(9999999999,9999999999)`,
  `(5000000000,5000000000)`, `(1111111111,8888888889)`, `(1234567890,9876543210)`,
  `(9999999999,9999999999)` (repeated), `(1,9999999999)`.
* Random-pair recipe, read literally from the source:
  `random.Random(seed)` then
  `[(rng.randint(0, 9999999999), rng.randint(0, 9999999999)) for _ in range(num_tests)]`.
* Acceptance predicate: `accuracy = passed / total * 100; qualified = accuracy >= 99.0`.
* The gate's printed verdict line is `Status: {'QUALIFIED' if qualified else 'NOT QUALIFIED'} (threshold: 99%)`.

I recomputed the whole case list from those extracted objects, AND separately
recorded the gate's own case list by running the gate's own `run_test()` on my
own recorder. The two lists are **identical in order and content**
(10010 entries, no first mismatch). Byte pin: `sha256(data/verify_live.py)` =
`1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9`, matching
`data/verify_live.sha256` and the claim's stated pin.

## 2. My checker's numbers

| quantity | my checker |
|---|---|
| invocations (gate calls to `add()`) | **10010** |
| distinct inputs | **10009** |
| repeated input(s) | **one**: `(9999999999, 9999999999)`, multiplicity **2** |
| input-multiplicity histogram | `{1: 10008, 2: 1}` |
| largest group of inputs sharing an answer (the sum `a+b`) | **4** invocations, sum = **10000000000** (inputs `(9999999999,1)`, `(5000000000,5000000000)`, `(1111111111,8888888889)`, `(1,9999999999)`) |
| sum-group size histogram | `{1: 10004, 2: 1, 4: 1}` |
| correct invocations required at 99 % (`ceil(0.99*10010)`) | **9910** |
| default value I chose | **10000000000** (covers those 4 invocations) |
| **derived minimum k** | **9905** |
| rigorous lower bound on k | **9905** (matches the construction) |

### Derivation (mine, from the definition)

For a table submission with ONE fixed default `d` and `k` stored keys, an
invocation is correct iff (a) its input is stored (contributing that input's
multiplicity), or (b) its input is not stored and its true sum equals `d`.
So `correct(d,k) = c(d) + (sum of the k largest multiplicities among the
distinct inputs whose sum != d)`, where `c(d)` = invocations whose sum is `d`.

* Any default not equal to some input's sum covers 0 invocations and is
  dominated — so the candidate set for `d` is exactly the set of sums present
  among the gate's own inputs (**10006** candidates), which I enumerated
  exhaustively rather than sampling.
* Since `c(d) <= 4` and at most one input has multiplicity 2, for any `d`:
  `correct(d,k) <= 4 + (k-1) + 2 = k + 5`. So `k >= 9905` is **necessary**.
* Construction: `d = 10000000000`, store the twice-invoked input plus 9904
  other multiplicity-1 inputs → `4 + 2 + 9904 = 9910` correct. So **9905 is
  attainable**, and 9905 is the exact minimum over the class.

My exhaustive enumeration over all 10006 candidate defaults confirms:
* with `k = 9904` → **no** default reaches 9910;
* with `k = 9905` → **exactly one** default reaches 9910 (`10000000000`);
* a direct re-simulation of the built tables matches the closed-form formula at
  both k and k−1 (9905 → 9910; 9904 → 9909).

### The gate's OWN printed verdicts, on the tables I built myself

I built my own tables (not the author's) and scored them with the gate's own
`run_test()`, reading the gate's own printed `Status:` line:

* **k = 9905** (9905 distinct stored keys, default 10000000000):
  `Results: 9910/10010 correct (99.00%)`,
  **`Status: QUALIFIED (threshold: 99%)`**, accuracy **99.000999000999 %**.
* **k = 9904** (one key fewer):
  `Results: 9909/10010 correct (98.99%)`,
  **`Status: NOT QUALIFIED (threshold: 99%)`**, accuracy **98.991008991009 %**
  (unrounded 98.99100899100898).

Both my tables store the true sum for every stored key and answer every miss
with the single default value 10000000000 — i.e. they are inside the frozen
class, perform no arithmetic, and have no fallback beyond the one default.

Determinism: two consecutive gate runs on the same table returned identical
verdicts, and the recorded case list was identical across two recordings.

## 3. Agreement with the author's record

`records/author_bound_output.json` — every field I checked matches my own
numbers exactly: invocations 10010; distinct inputs 10009; repeated input
`{"(9999999999, 9999999999)": 2}`; largest sum group 4; need 9910; default
10000000000 covering 4 invocations; `k_star_predicted` 9905; `k_star_table`
→ 9910, `Status: QUALIFIED (threshold: 99%)`; `k_star_minus_1_table` → 9909,
`Status: NOT QUALIFIED (threshold: 99%)`. My checker's automated field-by-field
comparison reported `all_agree: true`.

As a cross-check I also ran the author's `code/bound_optimality.py` against
`data/verify_live.py`: its output is **byte-identical** to
`records/author_bound_output.json`, and its verdicts match mine. (My own
checker is the one that decides; the author's run only corroborates.)

I also ran the null control design myself: tables of the same 9905 keys filled
with uniformly random answers, scored by the same gate pipeline, score
**4/10010 = 0.03996003996003996 %** with `Status: NOT QUALIFIED` — the four
invocations the shared default happens to answer, and nothing else. That
matches `records/null_test.md` and confirms the 99.001 % witness is not an
artefact of the table size alone.

## 4. Exact command a stranger would run

From the repository root (the checker lives in a scratch directory beside the
run tree, outside the claim package):

```
python tmp/panel_reproduce/checker.py \
  runs/2026-12-26-0314/claim/data/verify_live.py \
  runs/2026-12-26-0314/claim
```

and the independent exhaustive-over-all-defaults second opinion:

```
python tmp/panel_reproduce/exhaustive.py \
  runs/2026-12-26-0314/claim/data/verify_live.py
```

Both are standard-library only (Python 3.14 on PATH as `python`). The first
prints the gate's own `Status:` lines for the k and k−1 tables it builds
itself; the second prints the minimum k over all 10006 candidate defaults.

## 5. Notes and minor caveats (none affect the numbers)

* The claim's wording "whenever it stores at least 9,905 … distinct test
  inputs" is loose in the sufficiency direction: 9905 distinct keys only pass
  when the stored values are the true sums AND the default is 10000000000. My
  exhaustive enumeration shows that at k = 9905 exactly one default value
  works, so "9905 keys" alone does not imply a pass. The operative statement
  — "9905 is the exact minimum over that class of submissions" — is what I
  verified, and it is correct.
* `records/author_bound_output.json` carries `"distinct_check": false`. That is
  the author's own check `sum(by_sum.values()) == len(distinct)`, i.e. it
  compares an invocation count (10010) with a distinct-input count (10009); it
  is a mislabelled self-check, not a defect in the bound. My own equivalent
  checks (invocation total vs. case-list length) hold.
* `records/null_test.md` refers to `code/tolerance_curve.py`, while the package
  ships that file as `code/null_same_size.py` (its docstring still names
  `tolerance_curve.py`). Naming only; I re-ran the null design myself from the
  criterion and it holds.
* The claim quotes the k−1 accuracy as `98.991008991009 %` while the record
  stores `98.99100899100898` — the same value, rounded for display.

## 6. Conclusion

Reproduced independently, from the criterion and the gate's own source, with my
own checker: the minimum size of a one-default memorisation table that passes
the byte-pinned AdderBoard gate is **exactly 9,905 distinct entries**, and a
table of **9,904** entries does **not** pass (`9909/10010`,
`Status: NOT QUALIFIED (threshold: 99%)`). The claim stands.

pass: true
