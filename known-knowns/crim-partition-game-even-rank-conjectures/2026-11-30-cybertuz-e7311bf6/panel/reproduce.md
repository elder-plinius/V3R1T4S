# REPRODUCE-skeptic verdict — CRIM n ≤ 75 claim package

context: subagent

## Scope of this review

I received only the claim package folder (the folder containing this `panel/` directory's
sibling `claim/` package — all paths below are relative to `claim/`). I did not open
`attempts/`, `data/`, other run folders, or the web. Everything below was re-derived or
executed by me from the package files alone.

## 1. The game and its objects (verbatim rules, from RULES_AND_SOURCES.md)

Source paper: arXiv:2606.16828v1, "CRIM: A Natural Game on Integer Partitions"
(Bašić, Gottlieb, Krnc). Quotes copied from RULES_AND_SOURCES.md:

- **Positions**: integer partitions λ = [λ₁, …, λ_r] (non-increasing positive parts);
  "The only partition of 0 is the empty sum, denoted by [ ]." [] is terminal,
  G([]) = 0, [] ∈ 𝒫. Normal play: "a player who reaches a terminal position loses."
- **Row move**: "a row move consists of removing the i-th part of λ for some i,
  1 ≤ i ≤ r, yielding the partition [λ₁, …, λ_{i−1}, λ_{i+1}, …, λ_r]." (Removes a whole
  part; equal parts give the same target.)
- **Column move**: "A column move consists of taking the conjugate of the partition that
  results from making a row move on λ′." Equivalently (package note, and I verified the
  two readings agree by direct computation on examples): a column move **decrements every
  part ≥ j and drops zeros** — it removes the j-th column of the Young diagram. It is
  **not** the game of Chomp (cells below/left of the removed column stay).
- **Conjugate**: "λ′ of λ is a partition λ′ = [λ′₁, …, λ′_{λ₁}] where λ′_k is the largest
  integer such that λ_{λ′_k} ≥ k."
- **Rank (Dyson rank)**: "rank of λ is |r − λ₁|."
- **Grundy value**: 𝒢(λ) = mex over move targets; 𝒫-positions are exactly G = 0.
- **Meld (⋄)**: "μ⋄λ = [μ₁+λ₁, …, μ₁+λ_m, μ₁, μ₂, …, μ_k]" and "Observe that ⋄ is
  associative and that []⋄λ = λ⋄[] = λ for every partition λ." The quoted formula is
  garbled (the block lengths m/k are transposed relative to any reading that is
  associative with the stated identity). The unique reading compatible with the paper's
  asserted associativity AND with all package counts is:
  **μ ⋄ λ = [μ₁+λ₁, …, μ₁+λ_k, μ₁, μ₂, …, μ_m]** — add μ₁ to every part of λ, then append
  all of μ (μ₁ appears again). I verified: this ⋄ is associative; []⋄λ needs the stated
  convention, λ⋄[] = λ holds as written; a meld of t losing thick hooks is any
  h_{σ(1)} ⋄ … ⋄ h_{σ(t)}.
- **Thick hook**: "denoted Γ_{r,c}^{a,b}, is a partition of the form [c^a, b^{r−a}], where
  r > a ≥ 2 and c > b ≥ 2." (So ≥ 2 leading parts c, ≥ 1 trailing part b, c > b ≥ 2; the
  smallest is [3,3,2].) A **plain hook** is Γ_{r,c} = [c, 1^{r−1}].
- **Stack**: "λ⊲μ = [λ₁, …, λ_d, λ_{d+1}+μ₁, …, λ_{d+k}+μ_k, λ_{d+k+1}, …, λ_r]"
  (associative; for a hook it reduces to Γ_{r,c}⊲μ = [c, 1+μ₁, …, 1+μ_k, 1^{r−1−k}] with
  k ≤ r−1 and μ₁ ≤ c−1; several partitions stack in at most one ordering).
- **OAE / EAO / PSC**: "λ is an OAE-partition if λ_i and λ′_i are even whenever i is odd.
  Similarly λ is an EAO-partition if λ_i and λ′_i are odd whenever i is even";
  "parity self-conjugate if λ_k ≡ λ′_k mod 2 for every k" — missing entries count as 0,
  conditions run to k = max(r, λ₁).
- **The four conjectures (verbatim)**:
  - "Conjecture 1. Every 𝒫-position is of even rank."
  - "Conjecture 7. A meld of losing thick hooks is losing."
  - "Conjecture 8. Let λ and Γ_{r,c} be losing and suppose λ* = Γ_{r,c}⊲λ is defined.
    Then λ* ∈ 𝒫."
  - "Conjecture 9. A parity self-conjugate partition is in 𝒩 if and only if it is the
    stack of odd self-conjugate hooks and [1]." (Paper's own computation limit: n ≤ 50.)
- **Theorem 11 guard** (package implementation note): Theorem 11 as literally stated
  fails at [1,1,1] = Γ_{3,1} (which has G = 1 ∈ 𝒩 per Proposition 7); the intended
  statement needs λ₁ ≥ 3. For a 3-part partition "λ is a hook" must read λ₂ = 1
  (shape [c,1,1]); the alternative reading λ₃ = 1 fails Proposition 10 and the printed
  Grundy values. I confirmed both halves of this note myself (see §4).

## 2. My independent re-derivation (written before reading author solver code)

I wrote two solvers from the quoted definitions before consulting any author code:

1. **Python** (`memoized mex`, explicit move generation, exhaustive over all partitions
   of 0 ≤ n ≤ NPY): validates conventions cheaply.
2. **C** (clang -O2): for the full range. My own design, independent of the authors':
   lex enumeration of all partitions of each n; **dense per-(n, k) lex ranking** of each
   partition via a precomputed table E(a,b,c) = # partitions of a into exactly b parts
   each ≤ c (rank = Σ_i E(rem_i, k−i+1, λ_i−1)); global state index
   base_n[n] + B(n,k) + rank (injective and dense by construction, asserted per
   partition); explicit whole-row and whole-column move generation with the same
   dedup rules; mex; all statistic fields computed from the definitions; FNV1a64 hashes
   recomputed per n. Runs 0..75 exhaustively in ~88 s.

Conventions I had to disambiguate (disclosed; details in §6): the meld formula (the
paper quote is garbled), the C9 peel readings, the EAO/Thm-2 bookkeeping, and the
stack-bookkeeping corner cases. For these four items only, I aligned my implementation
to the object's convention after targeted consultation of small regions of
how-we-built-it/solver_a.c; the moves, mex, DP structure, indexing, rank, PSC/OAE/EAO
predicates, rank_hist and hash were implemented from the quoted definitions alone. Each
aligned convention is consistent with the paper text and with every printed anchor.

Cross-validation: my C and my Python outputs are **byte-identical for n = 0..42**
(two languages, two index schemes), and my C output matches both object files on every
field for n = 0..75.

## 3. Field-by-field comparison (exhaustive, not a sample)

Against `object/results_a_2_75.jsonl` and `object/results_b_2_75.jsonl`, for **every
n = 0..75** (76 rows, 16 statistic fields + rank_hist each; n=0 row has the 12 fields
both files carry):

- **ALL FIELDS MATCH for n = 0..75 for both files** — p, P, odd_rank_P, psc, psc_N,
  viol_a, viol_b, oae, oae_in_N, eao_bad, meld2, meld2_bad, stack, stack_bad, stack_we,
  hash, and the full per-n rank_hist vectors.
- This is an **exhaustive re-derivation over all 61,537,395 partitions of every size
  0 ≤ n ≤ 75** (p(n) checked against the pentagonal recurrence by the package checker
  and against my own table). No sampling anywhere.
- The per-n 64-bit hashes were **recomputed fully for every n** (not only the required
  n = 0..12 spot check), under the documented convention
  hash(n) = Σ_λ FNV1a64("λ1,λ2,…")·(G(λ)+1) mod 2^64 (hash(0) = FNV basis
  14695981039346656037). All 76 match both files.
- Claimed totals reproduced exactly: partitions 61,537,395; P 17,320,629 (incl. []);
  psc 36,597 (incl. []); psc_N 216; melds 23,617; stacks 8,885,042 (+1,369 degenerate);
  OAE 18,551; and **zero** violations: odd_rank_P = viol_a = viol_b = meld2_bad =
  stack_bad = oae_in_N = eao_bad = 0 at every n. So Conjectures 1, 7, 8, 9 and the
  OAE/EAO theorems hold without exception through n = 75 in my re-derivation, matching
  the claim. (melds first appear at n = 25: [6,6,5,3,3,2] = [3,3,2] ⋄ [3,3,2], matching
  meld2(25) = 1.)

## 4. Calibrations verified independently

- **Six printed Grundy anchors** (computed by my own solver, matching the paper values
  as recorded in RULES_AND_SOURCES.md): G([2,2,1]) = 3, G([4,4,3,2,1]) = 3,
  G([3,3,2,1]) = 2, G([5,5,4,3,2,1]) = 5, G(PS6 = [6,6,5,4,3,2,1]) = 1,
  G(PS7 = [7,7,6,5,4,3,2,1]) = 3. All six OK. (The identification of these partitions
  with the paper's R^k_{r,c}/PS_n notation is the package's; I verified the concrete
  Grundy values.)
- **Proposition 10** (λ = [λ₁,λ₂] ∈ 𝒫 ⟺ λ₁ even, λ₂ > 0): checked over **all 1,406
  two-part partitions with n ≤ 75**: 0 mismatches.
- **Theorem 11** (3 parts; guarded λ₁ ≥ 3; "hook" read as λ₂ = 1): checked over **all
  11,947 three-part partitions with n ≤ 75**: 0 mismatches with the guard. Unguarded,
  exactly 1 mismatch: [1,1,1] (G = 1), precisely as the package documents.
- G([1,1,1]) = 1 (Proposition 7 note) confirmed.
- **n ≤ 65 baseline** (prior independent run recorded in CLAIM.md): my run gives
  partitions 14,320,697; P 4,035,765; psc 15,587; psc_N 136; meld2 7,709; stacks
  2,074,930; stack_we 1,024; oae 7,412 — matching the recorded baseline on every
  quantity. The extension 66..75 therefore sits on a reproduced baseline, and the
  frontier values match.

## 5. Package self-checks and corruption rejection (real outputs)

- `python3 verify-it-yourself/check_object.py` (from the claim folder): **11 PASS lines,
  final line "ALL CHECKS PASS", exit 0.**
- `sh verify-it-yourself/run_checks.sh`: same, **exit 0.**
- `FULL=1 sh verify-it-yourself/run_checks.sh` (rebuilds both shipped C solvers with
  clang and reruns the full sweep): **solver A's path works** — real output line:
  `PASS fresh sweep from solver_a.c reproduces the object on all fields`. **The solver B
  path then CRASHES**: check_object.py invokes solver B with solver A's CLI
  (`solver_b_repro.exe 75 repro_b.jsonl`), but solver_b.c's actual interface is
  `solver_b small|full` (it writes fixed filenames out_b_75.jsonl / stats_b_75.txt); it
  prints `usage: solver_b small|full` and exits 2, the checker does not check the run's
  return code, and dies with an unhandled `FileNotFoundError: ... repro_b.jsonl` →
  `CHECKS FAILED (exit 1)`. RUN_IT_YOURSELF.md's documented solver-B command
  (`./solver_b.exe 75 my_b.jsonl`) is rejected by solver_b.c for the same reason —
  the package's rebuild instructions for solver B are wrong as shipped.
- I completed solver B's rebuild manually with its real interface
  (`solver_b_repro.exe full`, 31 s, writes out_b_75.jsonl + stats_b_75.txt): its fresh
  output matches **both object files on all 16 statistic fields + rank_hist for every
  n = 0..75** (zero mismatches), its stats file re-prints all six Grundy calibration
  anchors (PASS) and the n ≤ 65 baseline anchors (PASS). So both shipped solvers, rebuilt
  from source, do reproduce the object; the defect is confined to the checker's
  orchestration of solver B and the documented command.
- **Corruption test**: I altered one digit in object/results_a_2_75.jsonl (n=40 row,
  P: 10329 → 10330) and reran the checker: **exit 1 with 5 FAIL lines**, pinpointing
  (40, 'P', 10330 vs 10329) in the A/B cross-agreement check plus the three downstream
  consistency checks (rank_hist sum, n ≤ 65 baseline, n ≤ 75 totals). The checker
  rejects corruption. I then restored the file byte-exact (sha256
  e7311bf6959e072b4c99266b5ddaded996b864a9b3114e734370e7ece39497ad matches
  SHA256SUMS) and confirmed the checker passes again (exit 0).

## 6. Findings (defects and disclosures)

1. **Manifest drift (non-blocking, disclosed):** `sha256sum -c SHA256SUMS` reports 24/26
   files OK but **README.md and RULES_AND_SOURCES.md FAIL** their recorded hashes. The
   drift is not explainable by line endings (both files are CRLF; the manifest matches
   CRLF content for the other files, e.g. CLAIM.md) — the two text files were evidently
   edited after the manifest was computed. **No object, solver, checker, stats or
   calibration file is affected**; all 24 of those verify OK. Since my entire
   re-derivation used the current content of RULES_AND_SOURCES.md and reproduces every
   value, the drift cannot hide a mathematical change, but the panel should note the
   sloppy manifest.
2. **Garbled meld quote:** the paper quote "μ⋄λ = [μ₁+λ₁, …, μ₁+λ_m, μ₁, μ₂, …, μ_k]"
   is ambiguous/garbled (block lengths transposed); the package resolves it correctly
   (the reading above is the only associative one and reproduces all counts, including
   the n = 25 onset). A reader following the quote literally gets a different meld set
   and an apparent Conjecture 7 refutation — I did, before fixing the reading. This is
   worth a footnote upstream but is a transcription issue, not a correctness issue.
3. **Broken FULL rebuild path and wrong solver-B docs (tooling defect, not data):** as
   detailed in §5, check_object.py's FULL=1 section invokes solver B with solver A's
   CLI and crashes (unhandled FileNotFoundError, exit 1) instead of completing; and
   RUN_IT_YOURSELF.md's solver-B command is rejected by solver_b.c itself. The shipped
   solver B code is fine — invoked correctly (`solver_b full`) it reproduces both object
   files on every field — but the package's advertised one-command rebuild does not run
   to completion as shipped, and its own documentation misstates solver B's interface.
4. **Source consultations (disclosed):** before writing my solvers I read only the
   package's own prose (CLAIM.md, RULES_AND_SOURCES.md, README.md, RUN_IT_YOURSELF.md,
   stats files, checker). After my first full-field comparison I consulted small
   regions of how-we-built-it/solver_a.c to pin four under-determined conventions (meld
   formula recovery from the split-based reconstruction; thick-hook predicate
   confirmation against the paper's own verbatim definition; the C9 peel readings; the
   EAO/Thm-2 and stack corner-case bookkeeping). No solver code was copied: my C solver
   uses a different enumeration and a dense combinadic-style ranking table, and my
   Python solver a plain memoized mex; both agree with each other and with the object
   on every field.
5. **Determinism:** solver A and solver B agree with each other and with my two
   independent implementations on every field at every n (and the package checker
   verifies A/B agreement independently); fresh rebuilds of both author solvers from
   the shipped sources also reproduce the object bit-for-bit. No non-determinism
   observed; the checker's corruption test demonstrates it actually fails on tampering.

## 7. Mismatch ledger

Mismatches between the package's recorded values and my exhaustive re-derivation: **none.**
Failures/defects found anywhere: (a) my own two transient solver bugs (meld formula,
stack base size) — both mine, both fixed, both would have been fatal had they been in
the package, which is evidence the package's values are not accident; (b) stale manifest
entries for two documentation files (finding 1); (c) the broken FULL=1 orchestration for
solver B and the wrong solver-B command in RUN_IT_YOURSELF.md (finding 3) — the solver
code itself reproduces the object when correctly invoked.

## Verdict

Every property and every claimed value I could re-derive, I did re-derive — exhaustively
over all 61,537,395 partitions of 0 ≤ n ≤ 75, from my own two independent solvers written
from the quoted definitions, including all four conjecture checks, all per-n statistics,
rank histograms and 64-bit hashes, the six Grundy anchors, Proposition 10, Theorem 11
(with its documented λ₁ ≥ 3 guard), and the n ≤ 65 baseline. Both author solvers rebuilt
from the shipped sources also reproduce the object on every field. The package's own
object-level checker passes and demonstrably rejects corruption. Three packaging defects
were found and are recorded above: stale manifest hashes for README.md and
RULES_AND_SOURCES.md, a garbled meld formula in the quoted rules, and a broken FULL=1
rebuild path for solver B (with a mismatched documented command) — none of them affects
any claimed value, all of which verified exactly.

pass: true
