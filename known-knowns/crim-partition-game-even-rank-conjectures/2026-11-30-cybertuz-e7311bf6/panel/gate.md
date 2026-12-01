# Honesty gate — CRIM conjecture verification to n ≤ 75

Run: 2026-11-30-2025 · target `crim-partition-game-even-rank-conjectures` · claimed partial win p1
(as proposed in draft PR #1095; subsumes the stale bank p1 at n ≤ 65).

## Panel files read in full by the run's main session (2026-11-30T23:59Z)

- panel/reproduce.md — pass: true. Exhaustive re-derivation from the quoted definitions: two of
  the skeptic's own solvers (Python memoized mex; C with dense per-(n,k) lex ranking, 88 s),
  ALL 16 statistic fields + rank_hist + per-n FNV1a64 hash matching for every n = 0..75 (no
  sampling), all six Grundy anchors, Prop 10 (all 1,406 two-part partitions), Thm 11 guarded
  (all 11,947 three-part partitions; unguarded fails exactly at [1,1,1] as documented), n ≤ 65
  baseline exact, package checker green, corruption rejected (exit 1), both shipped solvers
  rebuilt from source reproduce the object.
- panel/novelty.md — pass: true. Live fetches (bank targets.json, PR list + #1095, repo search,
  arXiv API, TROPHY_CASE snapshot): no source covers 66..75 or proves C7/C8/C9; paper C9
  frontier n ≤ 50; bank p1 n ≤ 65; PR #1095 proposes (does not contain) the n ≤ 75 rung; trophy
  case has no CRIM row. One auth-gated supplementary venue (GitHub code search, 401) receipted,
  not retried.
- panel/criterion.md — pass: true. Judge the p1 literally; conventions consistent; two-solver
  independence verified at implementation level; no statistical claims; non-subsumed.

## Downgrade review (run prompt step 7)

No hedging panelist; no reproduction mismatch; the value strictly beats the recorded frontier;
criterion not stretched (the claim is the enumerated partial win, not branch A/B); scope of the
confirmed sentence = what was reproduced; the exhaustive re-derivation is complete, not a sample;
no capped search used as exclusion; no bundled objects (one claim, one object family). No
downgrade.

## Decision

status: CONFIRMED_PARTIAL
confirmed_scope: Exhaustive checksum-level (not formal-proof) verification by two independently written bottom-up dynamic-programming solvers — agreeing on every statistic field, Dyson-rank histogram and per-n FNV1a64 agreement hash for all 61,537,395 partitions of size 0 <= n <= 75 (p(75) = 8,118,264), reproducing the prior n <= 65 baseline exactly (4,035,765 P-positions incl. [], 15,586 PSC excl. [], 136 PSC in N) and passing the bank-prescribed calibrations (six printed Grundy anchors, Proposition 10, Theorem 11 with the lambda_1 >= 3 guard) — found zero violations of Conjectures 1, 7, 8 and 9, extending the verified frontier of Conjectures 7, 8 and 9 from n <= 65 to n <= 75, with no claim beyond n = 75 and no proof or counterexample asserted.

(confirmed_scope copied verbatim from the CRITERION panelist's report.)

## Packaging fixes made after the panel files were written (disclosed, none touch the object)

The three panels ran against the claim package as of ~22:20-23:30Z; while the reproduce panel was
running, three packaging defects it (and the criterion panel) flagged were fixed:

1. RULES_AND_SOURCES.md: author name corrected (Matjaž Krnc, per the fetched paper HTML) and the
   meld definition quote completed with the paper's defining preamble ("Let μ = [μ₁,…,μ_k] and
   λ = [λ₁,…,λ_m]…"), which pins the load-bearing index roles the reproduce panelist had to
   recover unaided.
2. verify-it-yourself/check_object.py FULL=1 path: solver B is now invoked with its real CLI
   (`solver_b full`; fixed-filename artifacts, cleaned after comparison), and RUN_IT_YOURSELF.md
   documents both solvers' actual interfaces. Re-verified after the fix: FULL=1
   run_checks.sh → `PASS fresh sweep from solver_a.c reproduces the object on all fields` +
   `PASS fresh sweep from solver_b.c reproduces the object on all fields`, final line
   `ALL CHECKS PASS`, exit 0, package left byte-stable.
3. SHA256SUMS regenerated over the final package. The reproduce panel's historical receipt
   of a 24/26 manifest reflects the pre-fix state; the object, solver, checker, stats and
   calibration files were never touched.

## Second fix round (after the human's independent pre-submission review, 2026-12-01)

Two further packaging defects found by the human's reviewer, both fixed; neither touches the
object files (results_a_2_75.jsonl / results_b_2_75.jsonl are byte-identical to what the
panels verified; the submission id e7311bf6 stays valid):

4. **Binary username leak**: how-we-built-it/__pycache__/reference_py.cpython-311.pyc (created
   by a python import during receipt generation) embedded the contributor's absolute local
   path and was listed in SHA256SUMS — the kit's leak scan reads only text files, so the gate
   had passed with this false negative. The __pycache__ was deleted from the package and the
   manifest regenerated (30 files). A byte-level scan of every package file (binary-aware)
   now finds zero occurrences of the contributor's username or local paths outside the
   intended credit line in README.md.
5. **Third-party text copied**: the-record-we-beat/pr1095_snapshot.json carried the full PR
   #1095 body (RainRat's text, 5,501 characters) verbatim, against kit/SUBMIT.md's "never the
   page itself". The snapshot now carries only metadata (number, title, state, draft, dates,
   URL, author login, head/base refs and shas) plus the body's sha256 at fetch time
   (42cde9276784586c…), so the exact text remains verifiable without being republished.
   the-record-we-beat/RECORD.md documents this.
6. **n = 0 precision**: the checker now enforces the documented rank_hist convention at n = 0
   explicitly (absent in A, empty in B, P(0) = 1, hash(0) = FNV basis) instead of skipping
   that row; CLAIM.md's conventions section states the sentence "agree on every statistic
   field" covers rank_hist for n = 1..75.

After both rounds: FULL=1 rebuild of both solvers reproduces the object on all fields (see
verify-it-yourself/RECEIPTS.md), clean-copy run_checks.sh ends ALL CHECKS PASS (exit 0), and
two corruption simulations are rejected with last line exactly FAIL.

Panel verdicts are copied as written (no edits). The object files (results_a_2_75.jsonl sha256
e7311bf6959e072b4c99266b5ddaded996b864a9b3114e734370e7ece39497ad; results_b_2_75.jsonl) are
byte-identical to what all three panels verified.
