# Novelty Skeptic Report — `unit-demand-lottery-vs-item-pricing-gap`

context: fresh novelty-skeptic session verifying arXiv:2606.10169 metadata and CMS lower-bound literature
target_id: unit-demand-lottery-vs-item-pricing-gap
review_utc: 2026-11-29T01:06:00Z

## Novelty & Prior Art Audit

1. **Status Source and Literature Baseline**:
   - Status Source: `https://arxiv.org/abs/2606.10169` (Yaonan Jin and Pinyan Lu, *"Benchmark-Tight Approximation Ratio of Simple Mechanism for a Unit-Demand Buyer"*, June 2026).
   - Fetched: `2026-11-29T00:52:42Z`, HTTP 200, SHA-256 `2d9982d28c0c167e2a54a6a46cc9bba466e070fca93e7944a3f1001a406d4071`.
   - In Corollary 2(ii), Jin and Lu prove an upper bound of 3 on the ratio of optimal randomized (lottery) revenue to deterministic item-pricing revenue for independent unit-demand buyers.
   - For the lower bound, Jin and Lu cite Chawla, Malec, and Sivan (EC 2010, `arXiv:1002.3893`, *"The power of randomness in Bayesian optimal mechanism design"*):
     $$\frac{\operatorname{Rev}(\text{Lottery})}{\operatorname{Rev}(\text{Item Pricing})} \ge 1 + \frac{\ln 2}{5} \approx 1.1386294361$$

2. **Analysis of the CMS Lower-Bound Construction and Improvement**:
   - CMS constructed a 2-item equal-revenue capped instance with support $[1, n]$ and 3-entry menu with $S = 5$ ($p_1 = 2.5$), giving asymptotic revenue $2 + \frac{\ln 4}{5}$ and $R/D = 1 + \frac{\ln 2}{5}$.
   - Optimizing threshold $S$ yields $\operatorname{Rev}(S) = 2 + \frac{\ln(S-1)}{S}$, maximized at $\ln(S-1) = 1 + \frac{1}{S-1}$ ($S^* \approx 4.59112$).
   - Evaluating the exact rational choice $S = 23/5 = 4.6$ ($p_1 = 23/10$):
     $$\operatorname{Rev}\left(\frac{23}{5}\right) = 2 + \frac{5}{23} \ln\left(\frac{18}{5}\right) \approx 2.278463879, \quad \frac{R}{D} = 1 + \frac{5}{46} \ln\left(\frac{18}{5}\right) \approx 1.139231940.$$
   - On the finite instance $n = 50000$ ($p_2 = 18750$), exact closed-form evaluation yields $R = 2.2781399836552$, $D = 2.0$, and $R/D = 1.1390699918276$, exceeding $1 + \frac{\ln 2}{5}$ by $4.40555716 \times 10^{-4} > 10^{-4}$.

3. **Novelty Confirmation**:
   - No competing claims exist in `TROPHY_CASE.md` or merged pull requests on `elder-plinius/V3R1T4S`.
   - Scope is cleanly focused on the single solution instance (`object/instance.json`); the earlier exploratory `n=8` discrete LP note has been removed so every claim in the package is fully certified.

pass: true
