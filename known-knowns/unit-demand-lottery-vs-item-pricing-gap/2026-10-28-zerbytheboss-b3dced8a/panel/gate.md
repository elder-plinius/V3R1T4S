# Honesty Gate: `unit-demand-lottery-vs-item-pricing-gap`

status: CONFIRMED_SOLUTION
confirmed_scope: An explicit two-item closed-form equal-revenue instance (n=50000) and rational menu M={(1/2, 1/2, 23/10), (1, 0, 18750), (0, 1, 18750)} certifying revenue R=2.2781399836552 and ratio R/D=1.1390699918276 strictly beating the Chawla-Malec-Sivan lower bound 1 + ln(2)/5 approx 1.138629436 by surplus 4.40555716e-4 under conservative lowest-price tie-breaking.

## Gate Summary
- **REPRODUCE (`panel/reproduce.md`)**: `pass: true` (Exact closed-form piecewise antiderivative evaluation in 60-digit `Decimal` arithmetic yields $R = 2.2781399836552$, $D = 2.0$, $R/D = 1.1390699918276$, surplus $4.40555716 \times 10^{-4}$; CMS $n=64$ calibration $R/D = 1.082138 > 1.073$).
- **NOVELTY (`panel/novelty.md`)**: `pass: true` (Verified against `arXiv:2606.10169` by Yaonan Jin and Pinyan Lu and `arXiv:1002.3893` by Chawla, Malec, and Sivan; `n=8` side claim removed).
- **CRITERION (`panel/criterion.md`)**: `pass: true` (All clauses satisfied with $4.40555716 \times 10^{-4} > 10^{-4}$ margin).
- **Final Verdict**: CONFIRMED_SOLUTION.
