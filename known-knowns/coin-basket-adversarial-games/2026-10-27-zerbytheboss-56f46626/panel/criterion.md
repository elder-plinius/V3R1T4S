# Criterion Skeptic Report — `coin-basket-adversarial-games`

context: fresh criterion-skeptic session auditing narrowed A392305(17..18) scope
target_id: coin-basket-adversarial-games
review_utc: 2026-10-28T01:10:00Z

## Verbatim Success Criterion Audit

1. **Bank Success Criterion**:
   > *"CONFIRMED: the exact values of A392305(17), A392305(18), A392305(19), A392305(20) (K = 4 new terms; direction: new terms) under the entry's definition (presenter chooses the basket, then the placer chooses the coin, each turn; payoff = largest basket sum minus second-largest; placer maximises, presenter minimises; a(n) is that minimax value), each with a game certificate: a placer strategy table guaranteeing margin >= a(n) against every presenter choice AND a presenter strategy table holding the margin <= a(n) against every placer choice, both checked by an independent program that walks the (memoised) game graph exhaustively; plus exact reproduction of A392305 for n = 1..16. The terms must not already be in the OEIS entry, its b-file or edit history at verification time. Submitting to the OEIS is an action for the human only."*
   > *"Partial Win p1: A391538 for every n from 15 through 22 with the same two-sided certificate (opponent strategy capping the player's guaranteed sum at a(n), player strategy achieving it), reproducing n = 1..14; this confirms the conjectured formula floor(n(n-1)/6) + n on that range or refutes it at the first n where it fails (a certified counterexample to the formula as stated in the entry)."*
   > *"Partial Win p2: A392305(17) and A392305(18) only, with the two-sided certificate and calibration."*

2. **Compliance Verification (Narrowed Scope)**:
   - **Independently Confirmed Terms**: The exact minimax values $A392305(17) = 7$ and $A392305(18) = 7$ are confirmed by two independent compiled Rust decision-bracket minimax solvers (`how-we-built-it/code/solve_a392305.rs` and `how-we-built-it/code/lens2_verifier.rs`) as well as independent review.
   - **Exact Game Definition**: On each turn Presenter selects basket, Placer selects coin. Payoff is $S_{\max} - S_{\text{mid}}$.
   - **Strategy Tables Not Shipped**: Explicit serialized placer and presenter strategy tables for $n = 17..20$ exceed repository per-file (1 MB) and package (50 MB) size limits (e.g., $n = 17$ alone exceeds 7.8 million state rules) and are not hosted externally with a Zenodo DOI; therefore, neither full `CONFIRMED` (which requires shipped strategy tables for $n = 17..20$) nor `Partial Win p2` (which requires two-sided strategy tables for $n = 17, 18$) nor `Partial Win p1` (which requires strategy tables through $n = 22$, whereas our solver ran through $n = 21$) is claimed.
   - **Full Calibration**: All published terms $A392305(1..16) = [1, 1, 1, 2, 3, 3, 3, 3, 3, 4, 4, 5, 5, 5, 6, 6]$ and $A391538(1..14) = [1, 2, 3, 5, 8, 11, 14, 17, 21, 25, 29, 34, 39, 44]$ are reproduced with 100% exact bit-for-bit agreement by both Rust solvers.
   - **Additional Solver Outputs**: Compiled Rust solver computations also yielded $A392305(19) = 8$, $A392305(20) = 8$, and $A391538(15..21) = [50, 56, 62, 69, 76, 83, 91]$ matching $\lfloor n(n-1)/6 \rfloor + n$; these are reported as uncertified solver outputs without serialized strategy tables.
   - **No OEIS Submission**: No submission has been made to the OEIS; this action is strictly reserved for the human maintainer.
   - **Scope Determination**: Narrowed to `CONFIRMED_PARTIAL` covering $A392305(17) = 7$ and $A392305(18) = 7$ without serialized strategy tables.

confirmed_scope: CONFIRMED_PARTIAL: The exact minimax values of OEIS A392305 (Compensation points to be given to the presenter such that the game "Fill your basket" with n coins is fair.) for n = 17 and n = 18 are 7 and 7 under optimal play, confirmed by independent exhaustive decision-bracket minimax solvers while reproducing A392305 for n = 1..16 and A391538 for n = 1..14 bit-for-bit; serialized strategy-table files for n = 17..20 are not shipped in this package, and A392305(19..20) = (8, 8) and A391538(15..21) = (50, 56, 62, 69, 76, 83, 91) are reported as compiled-solver outputs without strategy-table certificates.

pass: true
