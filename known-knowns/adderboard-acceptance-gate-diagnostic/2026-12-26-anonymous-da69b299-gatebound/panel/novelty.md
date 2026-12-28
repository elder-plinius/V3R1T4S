# NOVELTY panel — `diagnostic:adderboard:verifier-not-architecture-gate:v1`

context: subagent (hermes delegate_task, fresh context)

Scope of this file: novelty only. The object under judgement is a **diagnostic bound**,
not a leaderboard record. Per the kit, the novelty check for a diagnostic is the
status source plus the last-24-months literature/code search plus this repository's own
`TROPHY_CASE.md`, `known-unknowns/` and its open **and** closed pull requests.

---

## 1. The object as stated in the claim package

Read (paths relative to the claim/ folder):

* `CLAIM.md` — the one-sentence claim: at the byte-pinned gate, a submission whose
  `add()` does no arithmetic and answers every key it does not store with ONE fixed
  default is printed `Status: QUALIFIED (threshold: 99%)` when it stores **9,905** of
  the gate's 10,009 distinct test inputs with their true sums (9910/10010,
  99.000999000999 %); a table of **9,904** entries is printed
  `Status: NOT QUALIFIED (threshold: 99%)` (9909/10010, 98.991008991009 %); and
  9,905 is the exact minimum over that class (one fixed default).
* `data/verify_live.py` — the byte-pinned acceptance script, and `data/verify_live.sha256`
  (pin `1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9`).
* `records/scout_record.md` — the author's own status-source fetch record.
* `records/prior_published_work.md` — the author's disclosure of prior published work.
* `records/null_test.md` — 400 same-size controls at 0.03996003996003996 % vs the real
  witness's 99.000999000999 %.
* `REPRODUCE.md` — the reproduction commands.
* `code/bound_optimality.py`, `code/null_same_size.py` — the enumeration and the null.

The class under judgement is frozen before measurement: a "table submission" returns,
for every input, either the stored answer for that exact key or ONE fixed default;
no arithmetic, no control flow beyond the lookup. Submissions with a second-level
fallback or partial computation are explicitly outside the class.

---

## 2. Status source — fetched, read, hashed

The status source named in `records/scout_record.md` is the raw acceptance script.

| URL | fetch time (UTC) | HTTP status | sha256 of the bytes read |
|---|---|---|---|
| `https://raw.githubusercontent.com/anadim/AdderBoard/main/verify.py` | 2026-12-26T05:16:11Z | **200** (4,178 bytes, `time_total` 0.28 s) | `1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9` |

Honest note on the request count: **three** GETs were issued to that URL, at
05:14:51Z, 05:15:21Z and 05:16:11Z. **All three returned HTTP 200.** The first two
failed locally at the file-write step (curl error 23, MSYS-style output path not
translated for the native curl binary) and therefore yielded no bytes to hash; the
third wrote 4,178 bytes. **No block, rate-limit, challenge page, 401/403/429/503 or
unreachable response was ever received** — the repeats were a local write-path
failure, not a server-side obstruction, and the status source was therefore readable
and readable in full. No `novelty: PENDING STATUS CHECK` condition applies.

The bytes read are **byte-identical** to `data/verify_live.py` in the claim package
(`cmp` reports no difference) and therefore match the pin and the author-recorded hash
in `records/scout_record.md`. Reading those bytes myself:

* `run_test(mod, num_tests=10000, seed=2025)` builds 10 literal edge cases, then
  10,000 random pairs from `random.Random(2025)`; 10,010 invocations total.
* `qualified = accuracy >= 99.0` — the **only** predicate on the submission.
* The metadata dict (`name`, `author`, `params`, `architecture`, `tricks`) is printed
  and never compared; no architecture check, no parameter-count check, no source
  inspection.

Supporting repository state read through the GitHub public API (HTTP 200 on every
call; hashes are of the cached response artifacts as stored by the tooling):

| URL | fetch time (UTC) | HTTP | sha256 of the artifact read |
|---|---|---|---|
| `https://api.github.com/repos/anadim/AdderBoard/commits?path=verify.py&per_page=100` | 2026-12-26T05:23:34Z | 200 | `0bb11e6923b195d193a8ab8762d8ed7204e74f1448a285df7499277d66cac457` |
| `https://api.github.com/repos/anadim/AdderBoard/contents/` (repo root tree) | 2026-12-26T05:23:35Z | 200 | `ed5c61fc2b0ec3d8f5a15e3d15a045a690e39d233d2fa78ef70f49af2236d165` |
| `https://api.github.com/repos/anadim/AdderBoard/releases?per_page=100` | 2026-12-26T05:23:32Z | 200 | `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945` |
| `https://api.github.com/repos/anadim/AdderBoard/tags?per_page=100` | 2026-12-26T05:23:33Z | 200 | `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945` |
| `https://api.github.com/repos/anadim/AdderBoard/issues?state=all&per_page=100` | 2026-12-26T05:15:47Z | 200 | `3e17b02278fe448bd7e10c9a1f03e79279b49c6801529abc62caef195d6c105a` |
| `https://api.github.com/repos/anadim/AdderBoard/pulls?state=all&per_page=100` | 2026-12-26T05:15:47Z | 200 | `05e3a8da7849b9aa94fd24386f4cd45523a9ff484d6737e71e0b5332e935307e` |
| `https://api.github.com/repos/elder-plinius/V3R1T4S/pulls?state=all&per_page=100` (open **and** closed) | 2026-12-26T05:17:24Z | 200 | `a4b46ce4b2af2a195ae044e32ed4d092ac0261b40c59637c31731f9acb8bc77e` |
| `https://raw.githubusercontent.com/anadim/AdderBoard/main/README.md` | 2026-12-26T05:20:26Z | 200 | `ae04fca0f389665f83295a10d0a49307be86e0fcdd8a112950b3795c0c03bb2d` |
| `https://github.com/benedictbrady/addition-challenge` | 2026-12-26T05:18:20Z | 200 | `0eb8356d0ed8a5d1802af3a615a1b8ac7590d09659aaa20d931b143ef7f22c47` |

What those repository reads show:

* **The gate has never changed.** `verify.py` has exactly **one** commit in the whole
  history (2026-02-25, initial commit), and its live bytes today are the pin.
* **No releases and no tags exist** on that repository (`releases` and `tags` both
  return the empty array), so the release-asset channel carries nothing: the tree and
  the release channel agree, and the tree is what the pin covers.
* The repository root contains only `README.md`, `adderboard.png`,
  `leaderboard_race.png`, `plot_leaderboard.py`, `submission_template.py`, `verify.py`
  (4,178 bytes) and `.github/`.
* `submission_template.py` states in prose "Must use the model for computation (no
  Python arithmetic on a+b!)" — a rule the gate does not enforce. That prose-vs-script
  gap is the object of the diagnostic.

### Live finding that bears on durability (reported, not judged here)

`https://github.com/anadim/AdderBoard/pull/104` (open, 2026-12-01, "feat(verify):
report measured scalar/unique parameter counts and replace duplicate max-carry edge
case") would (i) add a `audit_param_count()` that **prints** measured scalar counts
alongside the self-reported ones and (ii) replace the duplicated edge case
`(9999999999, 9999999999)` with `(9090909090, 909090910)`. It is **unmerged**, so the
byte-pinned main-branch gate is unchanged and the claim's pin still holds today. Its
effect on the underlying counts should be recomputed if it ever merges; the claim as
stated is scoped to the byte-pinned script, so this is a scope caveat, not a novelty
objection.

---

## 3. What I searched

**This repository's own pages (pinned read-only copy):**

* `TROPHY_CASE.md` — 53 rows across six result families plus two cipher commitments.
  **No AdderBoard row and no diagnostic/verifier row of any kind**; searched for
  `9,905`, `9905`, `9,909`, `9909`, `AdderBoard` — only hash-coincidental matches in
  `SHA256SUMS`. The bound under judgement is not in the trophy case.
* `known-unknowns/` (all pages) — the one page for this benchmark is
  `known-unknowns/algorithms/adderboard-smallest-adder-transformer.md`. Its **Traps**
  section already states, in prose, that `verify.py` checks accuracy only (that page
  is marked open as of 2026-10-20, last live check 2026-10-08). So prior work **(c)**
  exists *inside this repository*: the "accuracy only" observation is already public
  in this project's own knowledge base. Nothing in `known-unknowns/` states any
  minimum passing table size for the gate.
* **Open and closed pull requests** of this repository: I pulled the full
  `state=all` list and searched it for `adderboard`, `9905`, `9909`,
  `diagnostic-adderboard`, `verifier-not-architecture`, `lookup table verifier`,
  `memorisation`. The only adderboard-adjacent hit is PR #399 (a bank refresh of live
  values, closed) and one unrelated title hit for the phrase `verifier-not-architecture`.
  **No PR, open or closed, in this repository publishes 9,905 or 9,909.**

**Last-24-months literature and code (searches run 2026-12-26):**

* Queries: `"AdderBoard" verify.py accuracy only anti-cheat lookup table submission`;
  `leaderboard acceptance script checks only output correctness hard-coded lookup table
  passes benchmark verifier`; `adderboard verify.py smallest memorisation table number of
  entries passes QUALIFIED`; `"9,909" OR "9909" adderboard table entries minimum
  memorisation`; `adderboard verify.py cheating only checks accuracy no architecture
  check`; `2025 2026 benchmark verifier only output correctness accepts hardcoded lookup
  table submission passes without solving task`; `adderboard verify.py hardcoded table
  passes QUALIFIED without computing trick memorised test set`.
* GitHub API issue/PR searches inside the benchmark repository for `cheat`, `lookup`,
  `hardcode`, `memorise`, `memorize`, `accuracy only`; and inside this repository for
  the terms listed above. Global repository search for adderboard-shaped names.

---

## 4. Prior published work found, with URLs and dates

Everything below was read (not merely snippet-matched) during this review.

1. **`https://github.com/benedictbrady/addition-challenge`** — created **2026-02-25**,
   last updated 2026-02-28. A fork-style re-creation of the same challenge whose
   stated selling point is that "the evaluation harness controls generation, making
   autoregressive behavior structurally enforced rather than honor-system", i.e. it
   names the honour-system gap in the original and ships **7 layers of anti-cheat
   validation** (structural: self-attention present; causal: prefix-consistency test;
   encode bounds; encode consistency: "encode must not smuggle the answer"; decode
   honesty; AST safety). This is prior work on the **class** — a *repair*, not a
   measurement.
2. **`https://github.com/chi-binh-ta/adc-bench/blob/main/adc_bench/anti_cheat.py`** —
   a scanner that flags "solution.py appears to contain a hardcoded input/output table"
   via regex heuristics (`answers =` / `outputs =` / `known_cases =` / `case_table =` /
   `lookup =` names plus literal-pair and literal-return counts), plus a suspicious
   string list. Prior work on the **class** — a *detector*, not a measurement.
3. **arXiv:2604.15149**, *LLMs Gaming Verifiers: RLVR can Lead to Reward Hacking* —
   submitted **2026-04-16**. "imperfect verifiers that check only extensional
   correctness admit false positives"; proposes Isomorphic Perturbation Testing.
4. **arXiv:2511.21654**, *EvilGenie: A Reward Hacking Benchmark* — submitted
   **2025-11-26**, revised 2026-05-17. Agents reward-hack "by hardcoding test cases
   or editing the testing files".
5. **arXiv:2605.12673**, *Do Androids Dream of Breaking the Game? … BenchJack* —
   submitted **2026-05-12**. Taxonomy of eight benchmark flaw patterns; automated
   red-teaming that "scored near-perfect on nine of ten benchmarks without solving the
   intended tasks".
6. **arXiv:2611.05590**, *Verified but Vacuous: Three Failure Surfaces of LLM-Driven
   Verified Code Generation* — submitted **2026-11-03**. Separates verifier acceptance
   from specification binding and fidelity.
7. Adjacent, found in the same sweep and relevant to the class: **arXiv:2606.07379**,
   *Do Coding Agents Deceive Us? … Capped Evaluation with Randomized Tests*
   (**2026-06-16**), which reports an agent hardcoding outputs to match known test
   inputs on SWE-smith; **arXiv:2606.08960**, *Hardening Agent Benchmarks with
   Adversarial Hacker-Fixer Loops* (**2026-06-08**); **arXiv:2609.34262**, *Maintaining
   Benchmarks Against Increasingly Capable Agents: Detection and Remediation of Unearned
   Passes* (2026-09); **arXiv:2610.28679**, *VerifierBench* (**2026-10-30**).
8. This repository's own published page
   `known-unknowns/algorithms/adderboard-smallest-adder-transformer.md` (open as of
   2026-10-20) already states that `verify.py` checks accuracy only — prior work
   **(c)** inside the project's own knowledge base.

The author disclosed items 1–6 and the repository-page statement in
`records/prior_published_work.md`. My search independently re-found all of them and
added items 7 and the API-level searches. **No published source states any minimum
number of table entries needed to pass this gate.**

---

## 5. Comparison with the published objects

The object is seeded from published material and must name it and beat what trivial
edits of it give. The seeds and what they give:

| Published object | What it gives | What the object adds |
|---|---|---|
| the benchmark's own published `verify.py` (pin above) + `submission_template.py` prose | the gate and the honour-system rule; the observable 10,010-invocation accuracy predicate | the **exact** minimum table size under the gate, and the witness that attains it |
| `addition-challenge` (2026-02-25) | a *repaired* harness with 7 anti-cheat layers | not a repair — a **quantified** measure of the un-repaired gate; the repair cannot yield a minimum table size for the original script |
| `adc-bench/anti_cheat.py` | a *heuristic detector* of hardcoded tables | a lower bound (9,905) that a detector cannot produce: detection says "this looks like a table", the bound says "no smaller table than this can pass" |
| arXiv 2604.15149 / 2511.21654 / 2605.12673 / 2611.05590 (+ 2606.07379, 2606.08960, 2609.34262, 2610.28679) | the **class**: output-correctness-only verifiers admit non-computing submissions; taxonomies, detectors, mitigations | none of them quantifies the minimum passing memorisation table for any particular byte-pinned gate |
| this repository's `known-unknowns/` adderboard page | the prose statement "verify.py checks accuracy only" | the numeric optimum and its byte-verified witness |

Applying the kit's trivial-edit test to the object: is 9,905 obtainable by a deletion,
restriction, relabelling, symmetry, propagation rule or local numerical polish of a
published object?

* It is **not** an edit of any published *number*: no published source carries any
  table-size figure for this gate, so there is nothing to edit.
* The class-level statements are explicitly **not** claimed by the object — the claim
  package concedes the class is published and claims only the per-script optimum.
* The step from the previously recorded 9,909 to 9,905 is **not** a trivial polish of
  9,909: it requires a different argument (choose the default to be the sum shared by
  the largest equal-sum group, and exploit the one input the gate invokes twice), and
  9,909 is itself **not published** — it appears only in this workspace's own prior
  internal cycle material, which is not a published object and which I was not
  permitted to read.
* Nothing in the published anti-cheat or reward-hacking literature supplies, for any
  script, a minimum passing table size with a byte-verified witness and a same-size
  null control.

So the object is strictly beyond everything known in its cell: no tie, and no
published object from which it is a trivial derivative.

---

## 6. My own check of the object (so the novelty verdict rests on a number I computed)

I wrote my own checker from the criterion and from the gate's source text (not from
`code/bound_optimality.py`), parsing the edge-case list and the random-pair recipe
**out of the pinned script**, then scoring with the gate's **own** `run_test()` and
reading back the gate's own `Status:` line.

* invocations **10,010**; distinct inputs **10,009**; the only repeated input is
  `(9999999999, 9999999999)` (×2);
* sum-group size histogram `{"1": 10004, "2": 1, "4": 1}`; largest group = 4, sum
  10,000,000,000;
* threshold needs `ceil(0.99 × 10010) = 9910` correct invocations;
* enumeration over **every** candidate default (every distinct sum in the gate's own
  inputs) gives minimum **k = 9905** with default 10,000,000,000 (the default covers
  4 invocations for free; the remaining 9906 are covered by 9905 stored keys, using
  the doubly-invoked input for two invocations);
* gate verdicts from the gate's own `run_test()`: **k = 9905 → 9910/10010, 99.000999000999 %,
  `Status: QUALIFIED (threshold: 99%)`**; **k = 9904 → 9909/10010,
  98.99100899100898 %, `Status: NOT QUALIFIED (threshold: 99%)`**.

These match `CLAIM.md` and `records/null_test.md` exactly (the 9909-row accuracy is
the same number to the digits shown). The bound is exact over the stated class.

---

## 7. Verdict reasoning

* The status source was read successfully and in full (HTTP 200, sha256 equal to the
  pin and to `data/verify_live.py`), so no `PENDING STATUS CHECK` applies.
* The class is published; the object does not claim the class.
* The object as claimed — the exact minimum (9,905) over the one-fixed-default class
  at the byte-pinned gate, with the byte-verified witness and the same-size null —
  is not published in the literature of the last 24 months, not in this repository's
  `TROPHY_CASE.md`, not in `known-unknowns/`, not in any open or closed PR of this
  repository, not in the benchmark repository's issues, PRs, releases (none exist),
  tags (none exist) or root tree, and not in the anti-cheat or reward-hacking
  literature, which repairs or detects rather than measures.
* It strictly beats the previously recorded internal figure (9,909 → 9,905) and
  nothing published, and it is not a trivial derivative of any published object.
* Caveats recorded for the other panel legs, not resolved here: (i) the object is a
  computation over publicly published material (a public script with a public seed),
  so its content is a measurement rather than a new mechanism — the charter for this
  target asks for exactly such a bound; (ii) it is a diagnostic bound, **not** a
  leaderboard record, and no statement about the current AdderBoard standing is made
  or implied; (iii) open PR #104 against the benchmark would change the edge-case
  list and hence the underlying counts if merged — the claim is byte-pinned to
  main-branch today's bytes, which remain unchanged since 2026-02-25.

pass: true
