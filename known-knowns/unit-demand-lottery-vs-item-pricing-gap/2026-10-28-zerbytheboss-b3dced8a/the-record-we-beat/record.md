# Record We Beat — `unit-demand-lottery-vs-item-pricing-gap`

target_id: unit-demand-lottery-vs-item-pricing-gap
table_url: https://arxiv.org/abs/2606.10169
fetch_time: 2026-11-29T00:52:42Z
http_status: 200
page_sha256: 2d9982d28c0c167e2a54a6a46cc9bba466e070fca93e7944a3f1001a406d4071

## Published Incumbent Status
- Literature Benchmark: Shuchi Chawla, David L. Malec, and Balasubramanian Sivan, "The power of randomness in Bayesian optimal mechanism design", `arXiv:1002.3893`; EC 2010.
- Recent Confirmation / Open Problem: Yaonan Jin and Pinyan Lu, "Benchmark-Tight Approximation Ratio of Simple Mechanism for a Unit-Demand Buyer", `arXiv:2606.10169` (Corollary 2(ii)).
- Stated Incumbent Lower Bound: Chawla, Malec, and Sivan established a lower-bound gap of $1 + \frac{\ln 2}{5} \approx 1.1386294361$ on 2-item capped equal-revenue distributions using a 3-entry menu with menu threshold $S = 5$. Jin and Lu established an upper bound of 3 and retained $1 + \frac{\ln 2}{5}$ as the literature lower bound.
- Resolution: By optimizing the menu threshold parameter $S$, the continuous equal-revenue revenue curve is $\operatorname{Rev}(S) = 2 + \frac{\ln(S-1)}{S}$, maximized at $\ln(S-1) = 1 + \frac{1}{S-1}$ ($S^* \approx 4.59112$). Exact closed-form evaluation of the rational menu choice $S = 23/5 = 4.6$ ($p_1 = 23/10$, $p_2 = 18750 = 3n/8$ at $n = 50000$) yields $R = 2.2781399836552$, $D = 2.0$, and $R/D = 1.1390699918276$, strictly beating the CMS lower bound $1 + \frac{\ln 2}{5}$ by surplus $4.40555716 \times 10^{-4} > 10^{-4}$ under conservative lowest-price tie-breaking.
