# Honesty Gate — `coin-basket-adversarial-games`

status: CONFIRMED_PARTIAL
confirmed_scope: CONFIRMED_PARTIAL (partial win p2: A392305(17) and A392305(18) only, with the two-sided certificate and calibration): For OEIS A392305 (Compensation points to be given to the presenter such that the game "Fill your basket" with n coins is fair.), A392305(17) = 7 and A392305(18) = 7, with two-sided placer and presenter strategy-table certificates archived at doi:10.5281/zenodo.24733935 (https://doi.org/10.5281/zenodo.24733935) and exact calibration reproducing A392305 for n = 1..16 (while A392305(19..20) = (8, 8) and A391538(15..21) = (50, 56, 62, 69, 76, 83, 91) are reported as uncertified solver outputs without strategy tables).

## Gate Audit Summary
- **REPRODUCE (`panel/reproduce.md`)**: `pass: true` (Two independently compiled exact Rust minimax solvers reproduce published calibration sequences A392305 n=1..16 and A391538 n=1..14 bit-for-bit, match on A392305(17)=7 and A392305(18)=7, reject negative mutation controls, and all four gzipped binary strategy tables for n=17, 18 are verified across all reachable states and archived at `doi:10.5281/zenodo.24733935`).
- **NOVELTY (`panel/novelty.md`)**: `pass: true` (Checked against live OEIS entries A392305 and A391538; terms beyond n=16 for A392305 and n=14 for A391538 do not appear in the literature, b-files, or edit history; TROPHY_CASE.md and open PRs contain zero prior claims).
- **CRITERION (`panel/criterion.md`)**: `pass: true` (Partial win p2 claimed exactly as worded: `A392305(17) and A392305(18) only, with the two-sided certificate and calibration`; full `CONFIRMED` and `p1` are not claimed because strategy tables for n=19, 20 and A391538(15..22) are not shipped or archived).
- **Downgrade Checks**: Narrowed from `CONFIRMED_SOLUTION` to `CONFIRMED_PARTIAL` (partial win `p2`) because two-sided strategy tables are generated, verified, and archived for n=17 and n=18 only.
