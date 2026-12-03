# PREREG (frozen 2026-11-26T11:28:32Z, before claim/ is built and before any output of this folder is scored)

Target: spherical-codes-cohn-table, partial win p3 only, the single row (3,98). One table row per claim.

## Criterion (verbatim from the bank entry, data/bank_entry.json)
p3: An exact-angle certificate for an unstarred, unlabeled row that has no minimal polynomial listed: a configuration whose minimal-angle cosine is shown (mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits) to be an algebraic number matching the table value to 1e-12, with the contact structure verified rigid; adds a polynomial the table lacks.

## What exists before this freeze
Run 2026-11-23-1121 found the candidate polynomial (degree 86) for (3,98) by a strict search (5000 decimals seen,
degree bound 160); it held at 6500 and 12000 decimals. Run 2026-11-25-1120 built it as a claim three times (result
files byte-identical); one fresh context attacked it in three rounds (FLAWED each time on wording of program text,
statement never broken); no panel. Today, before this freeze: the table was fetched (scout.md) and the tool folder
was written (below); nothing was computed on this row.
The parameters of the build were chosen knowing that earlier result: degree bound 160, P1 = 5000 decimals seen by
the search, P2 = 6500 decimals for the holdout, variable y = 2c/(1+c) (build_claim.sh arguments
`3 98 160 5000 6500 eq`). Today the claim is built from the posted coordinates fetched today (data/), in this
folder, after this file.
Tools: code/claimkit, written by code/make_kit.py from runs/2026-11-25-1120/code/claimkit (the tool folder of
this row's claim as the break referee of 2026-11-25 last saw it): algdep.py, build_claim.sh, calibrate.sh,
flint_check.py, run_checks.sh, table_record.py unchanged; refine.py and check_p3.py with docstrings and comments
reworded at the two cosmetic points of that referee's third verdict (the script asserts that the parsed programs
are unchanged). No existence step.

## The checker that judges the claim (thresholds; the same T1..T8 as for rows (3,36), (3,33) and for this row on 2026-11-25)
The row (3,98) with polynomial p is a p3 claim only if ALL of these hold, each shown by a command:
T1 row status, on a fresh fetch of /plain and of the index made right before the claim: the row exists, its
   polynomial column is empty, the index row has no star (&ast;), no polynomial, and its reference text does not
   contain "needs more optimization".
T2 configuration: N unit vectors X* saved to at least P2 digits, obtained by Newton refinement from the posted
   coordinates; every equation of the contact system (|x_i|^2 = 1; <x_i,x_j> = c* on contact pairs) holds to
   10^-(P2-10); every non-contact pair has inner product below c* - 1e-8.
T3 table match: with t the 12-decimal table value, |t - c*| <= 1e-12.
T4 rigid contact structure: the Jacobian of the contact system has full column rank in the gauge of
   code/refine.py (free unknowns n = N' d - d(d-1)/2 + 1, N' the number of points that are in a contact pair),
   shown by a determinant computed in ball arithmetic that excludes zero; rattlers counted and named.
T5 polynomial: p has integer coefficients, is primitive and does not factor over Q (exact factorisation), degree D and
   height H. The search may use only the first P1 = 5000 decimal digits of c*. Holdout: with c* to P2 = 6500
   digits, delta := |p(c*)| / |p'(c*)| is at most 10^-(P2-20).
T6 excess: E := (P2 - 20) - 12 - log10(2 D) - (D + 1) log10(2 H + 1) >= 1000.
T7 the same pipeline, unchanged, returns exactly the table's polynomial on (3,19), (3,25) and (3,26).
T8 an independent checker (mpmath only, written from the definition, importing nothing from the search tools)
   confirms T2, T3, T5 and T6 from the saved files.
No existence statement is part of this claim.
Reading of "(mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits)": search at one precision, confirm at a
much higher one. Whether that meets the criterion literally is for the CRITERION skeptic; the claim states it.
Reading of "contact structure verified rigid" when the code has rattlers: T4 for the points that are in a contact
pair; the claim sentence names the rattlers. Whether that meets the criterion is for the CRITERION skeptic.
Label: NUMERICAL for the identification of the polynomial.

## Null design
null_test: not needed because the claimed object is an explicit integer polynomial judged by a deterministic checker (exact factorisation; evaluation at P2 = 6500 digits, 1500 digits beyond what the search saw), and chance agreement is bounded by counting: a real number known only to 12 decimals lies within delta of a root of SOME integer polynomial of degree <= D and height <= H with probability at most 10^-E.
Controls are run anyway as a sanity check of the pipeline, not as the judge: the same strict search on two
control numbers (first 13 decimals of c*, then pseudo-random digits) must return no polynomial that passes T5.

## What the break referee grades (decided now, before any result of this folder)
The fresh-context break attempt assumes the claim is wrong and tries to break the statement by its own means. Its
verdict is decided by:
(a) the statement: the polynomial, the configuration, the contact set, the rank, the table reading, the
    criterion read literally, the table access; anything wrong here is a flaw whatever its size;
(b) every sentence and number of CLAIM.md, REPRODUCE.md and TABLE_RECORD.md: a flaw if a file of the folder or a
    command does not back it;
(c) program text (docstrings, comments, help texts, printed labels): a flaw if a sentence is false for an input
    of this claim's kind, that is, a posted code of the table in dimension 3 on which the tool ends normally (for
    code/refine.py: "status": "ok"), or if it says more than the program does on such an input.
Sentences of program text that are false only for other inputs (dimension 4 or more, made-up point sets, runs
that end by an early exit, by "Newton did not converge" or by a Python error) are listed by the referee as
remarks; they do not decide the verdict, and the report lists them. Reason: on 2026-11-25 the rule "false for some
input" produced a new cosmetic sentence in general program text in each of three rounds, on inputs ever further
from the claim, while the statement and the documents stood; that referee named this narrower reading itself.

## Ceiling and order of work (decided now, before any result of this folder)
1. claim/ is built after this file, with plain cp (no -p) and fresh outputs.
2. Before any panel: a fresh-context break attempt must end SURVIVES under the grading above. Up to two repair
   rounds (heavy budget). A repair round may only reword, delete or correct text, labels and numbers; it never adds
   a program or a new statement to claim/. Without SURVIVES: no panel, status PROMISING at most.
3. Then three fresh-context skeptics (REPRODUCE, NOVELTY, CRITERION) on a copy of claim/; CONFIRMED_PARTIAL only
   with three `pass: true` and CHECK_RUN: PASS.
4. A row whose cosine equals that of a row with a listed polynomial is not claimed (trivial derivation).
5. Every file of claim/, every panel file and the gate pass code/np_scan.py with 0 hits; the package must pass
   check_run.py --package before a confirmed status is written. If it does not, the status is PROMISING.
6. If the doubter lens finds the polynomial (or the exact cosine) published before this run, the claim stops.
7. Two run folders today; this one is the newest, the one the kit's check reads. The other
   (runs/2026-11-26-1121, row (3,88)) may be gated confirmed only if this one is.
8. The two claims are built, attacked and panelled separately; no fresh context of one sees a file of the other.
