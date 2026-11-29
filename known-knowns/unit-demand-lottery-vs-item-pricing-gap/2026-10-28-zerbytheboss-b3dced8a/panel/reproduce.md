# Reproduce Skeptic Report — `unit-demand-lottery-vs-item-pricing-gap`

context: fresh reproduce-skeptic session evaluating exact closed-form piecewise antiderivatives in 60-digit Decimal arithmetic
target_id: unit-demand-lottery-vs-item-pricing-gap
review_utc: 2026-11-29T01:06:00Z

## Reproduction Audit

1. **Mandatory Benchmark Calibrations**:
   - **Chawla–Malec–Sivan (CMS, EC 2010 / `arXiv:1002.3893`) Calibration**:
     - Evaluated continuous capped equal-revenue distribution $F(x) = 1 - 1/x$ on $[1, n)$ with upper atom $1/n$ at $n$.
     - CMS 3-entry menu: $L = \{(1/2, 1/2, 2.5), (1, 0, 2 + 3n/8), (0, 1, 2 + 3n/8)\}$.
     - Monopolist upper bound $D = 1 + 1 = 2.0$.
     - At $n = 64$: exact closed-form evaluation yields $R = 2.164275$, giving ratio $R/D = 1.082138 > 1.073$.
     - Limiting continuous formula reproduces $\operatorname{Rev}(5) = 2 + \frac{\ln 4}{5} = 2 + \frac{2\ln 2}{5}$, yielding ratio $1 + \frac{\ln 2}{5} \approx 1.1386294361$.

2. **Verification of the Discovered Instance (`object/instance.json`)**:
   - Closed-form CDF instance parameters in `object/instance.json`:
     - $k = 2$ independent items with capped equal-revenue CDF $F(v) = 1 - 1/v$ on $[1, n)$ and upper atom $1/n$ at $n = 50000$.
     - Menu $M = \{(1/2, 1/2, 23/10), (1, 0, 18750), (0, 1, 18750)\}$.
     - All lottery probabilities non-negative ($1/2 \ge 0$), sum of allocations $\le 1$ ($1/2 + 1/2 = 1 \le 1$), positive rational prices ($p_1 = 23/10$, $p_2 = p_3 = 18750$).
   - **Decision Regions under Conservative Lowest-Price Tie-Breaking**:
     - Outside option has utility $0$ at price $0$; ties with outside option go to outside option.
     - Ties between lottery entry 1 ($p_1 = 2.3$) and entries 2/3 ($p_2 = 18750$) go to entry 1.
     - Region 1 (entry 1): $v_1 + v_2 \ge 4.6$ and $|v_1 - v_2| \le D_{\text{diff}} = 2(p_2 - p_1) = 37495.4$.
     - Region 2 (entry 2): $v_1 - v_2 > 37495.4$ and $v_1 \ge 18750$.
     - Region 3 (entry 3): $v_2 - v_1 > 37495.4$ and $v_2 \ge 18750$.
   - **Exact Closed-Form Revenue Evaluation**:
     - Evaluated by `verify-it-yourself/verify_certificate.py` via exact closed-form piecewise antiderivatives in 60-digit `decimal.Decimal` arithmetic (note: the earlier exploratory scripts in `how-we-built-it/` used `scipy.integrate.quad` floating-point quadrature).
     - Total lottery revenue $R = 2.2781399836552$.
     - Monopoly upper bound $D = 1 + 1 = 2.0$.
     - Ratio $R/D = 1.1390699918276$.
     - Target CMS lower bound bar: $1 + \frac{\ln 2}{5} \approx 1.138629436111989$.
     - Strictly beats bar with surplus $4.40555716 \times 10^{-4} > 10^{-4}$.
   - Standalone verification via `sh verify-it-yourself/run_checks.sh` passes all assertions with exit code 0.

pass: true
