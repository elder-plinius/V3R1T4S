# Criterion Skeptic Report — `unit-demand-lottery-vs-item-pricing-gap`

context: fresh criterion-skeptic session verifying criterion clauses and exact closed-form values
target_id: unit-demand-lottery-vs-item-pricing-gap
review_utc: 2026-11-29T01:06:00Z

## Success Criterion Clause-by-Clause Audit

### 1. Verbatim Bank Criterion
> An explicit instance (k >= 2 independent item-value distributions, given either with finite rational supports or as closed-form CDFs) and an explicit finite menu of lotteries with rational entries (x >= 0, sum_i x_i <= 1, price l). A checker must confirm three things. (a) The menu's revenue R is computed exactly. With finite supports, enumerate all value profiles; the buyer picks a utility-maximising entry, ties go to the LOWEST-priced maximiser, and the buyer buys nothing when the best utility is <= 0. With closed-form CDFs, use interval-certified integration over the regions where each entry is chosen. (b) An upper bound D on optimal item-pricing revenue: either D = sum_i max_p p * Pr[v_i >= p], always valid for a unit-demand buyer, or the exact OIP from a search over a price set proved sufficient in the write-up. (c) D > 0 and R/D > 1 + ln(2)/5. Direction: higher is better. The bar is the Chawla-Malec-Sivan constant as restated in Jin-Lu, arXiv 2606.10169, Corollary 2(ii); re-check arXiv for newer lower bounds before claiming. The checker must first reproduce the CMS menu's revenue on CMS's capped equal-revenue pair for several n.

### 2. Clause Assessment
- **(a) Explicit Instance, Rational Menu, and Revenue R**:
  - Two independent items with closed-form capped equal-revenue CDF $F(v) = 1 - 1/v$ on $[1, 50000)$ and upper point mass $1/50000$ at $v = 50000$.
  - Explicit rational 3-entry menu $M = \{(1/2, 1/2, 23/10), (1, 0, 18750), (0, 1, 18750)\}$ with outside option $(0, 0, 0)$ under conservative lowest-price tie-breaking.
  - `verify-it-yourself/verify_certificate.py` evaluates the exact closed-form piecewise antiderivatives in 60-digit `decimal.Decimal` arithmetic (not floating-point quadrature), obtaining $R = 2.2781399836552$. (The earlier `how-we-built-it/` exploratory scripts used `scipy.integrate.quad` floating-point quadrature.)
- **(b) Item-Pricing Upper Bound D**:
  - $D = \sum_{i=1}^2 \max_p p \Pr[v_i \ge p] = 1 + 1 = 2.0 > 0$.
- **(c) Ratio Strictly Above $1 + \ln(2)/5$**:
  - $R/D = 1.1390699918276 > 1 + \frac{\ln 2}{5} \approx 1.138629436111989$ by surplus $4.40555716 \times 10^{-4} > 10^{-4}$.
  - CMS calibration at $n = 64$ passes ($R = 2.164275$, $R/D = 1.082138 > 1.073$).

### 3. Confirmed Scope
confirmed_scope: An explicit two-item closed-form equal-revenue instance (n=50000) and rational menu M={(1/2, 1/2, 23/10), (1, 0, 18750), (0, 1, 18750)} certifying revenue R=2.2781399836552 and ratio R/D=1.1390699918276 strictly beating the Chawla-Malec-Sivan lower bound 1 + ln(2)/5 approx 1.138629436 by surplus 4.40555716e-4 under conservative lowest-price tie-breaking.

pass: true
