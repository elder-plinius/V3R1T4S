# Honesty Gate — `coin-basket-adversarial-games`

status: CONFIRMED_PARTIAL
confirmed_scope: CONFIRMED_PARTIAL: The exact minimax values of OEIS A392305 (Compensation points to be given to the presenter such that the game "Fill your basket" with n coins is fair.) for n = 17 and n = 18 are 7 and 7 under optimal play, confirmed by independent exhaustive decision-bracket minimax solvers while reproducing A392305 for n = 1..16 and A391538 for n = 1..14 bit-for-bit; serialized strategy-table files for n = 17..20 are not shipped in this package, and A392305(19..20) = (8, 8) and A391538(15..21) = (50, 56, 62, 69, 76, 83, 91) are reported as compiled-solver outputs without strategy-table certificates.

## Gate Audit Summary
- **REPRODUCE (`panel/reproduce.md`)**: `pass: true` (Two independently compiled exact Rust minimax solvers reproduce published calibration sequences A392305 n=1..16 and A391538 n=1..14 bit-for-bit, match on A392305(17)=7 and A392305(18)=7, and reject negative mutation controls; serialized strategy-table files are not included due to multi-million-state size).
- **NOVELTY (`panel/novelty.md`)**: `pass: true` (Checked against live OEIS entries A392305 and A391538; terms beyond n=16 for A392305 and n=14 for A391538 do not appear in the literature, b-files, or edit history; TROPHY_CASE.md and open PRs contain zero prior claims).
- **CRITERION (`panel/criterion.md`)**: `pass: true` (Claim narrowed to the independently confirmed terms A392305(17)=7 and A392305(18)=7 without serialized strategy-table certificates; p1 and p2 claims removed because strategy tables are not shipped and A391538 stops at n=21).
- **Downgrade Checks**: Narrowed from `CONFIRMED_SOLUTION` to `CONFIRMED_PARTIAL` because serialized strategy tables for n=17..20 are not shipped in the package and independent confirmation covers n=17, 18.
