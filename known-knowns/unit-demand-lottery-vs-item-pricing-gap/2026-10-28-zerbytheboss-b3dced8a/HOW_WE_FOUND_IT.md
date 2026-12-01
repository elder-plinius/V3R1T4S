# How We Found It — `unit-demand-lottery-vs-item-pricing-gap`

*contributor text, unverified*

## Background & Problem
For a unit-demand buyer valuing multiple independent items, a central question in algorithmic mechanism design is the maximum possible revenue gap between an optimal randomized lottery menu and optimal deterministic item pricing:
- Chawla, Malec, and Sivan (CMS, EC 2010, `arXiv:1002.3893`, *"The power of randomness in Bayesian optimal mechanism design"*) established a lower bound of $1 + \frac{\ln 2}{5} \approx 1.138629436$ on two independent capped equal-revenue items using a 3-entry menu.
- Yaonan Jin and Pinyan Lu (`arXiv:2606.10169`, *"Benchmark-Tight Approximation Ratio of Simple Mechanism for a Unit-Demand Buyer"*, Corollary 2(ii)) established an upper bound of 3 and retained $1 + \frac{\ln 2}{5}$ as the literature lower bound.
The open challenge was to construct an explicit instance and menu certifying a ratio strictly larger than this constant under conservative lowest-price tie-breaking.

## What Failed
1. **Coarse Discrete Grids**: Discretizing the equal-revenue distribution on small $n$ ($n \le 64$) under-represents the heavy tail, achieving ratios only up to $R/D \approx 1.0821$, well below the $1.1386$ bar.
2. **Naive Monte Carlo Sampling**: Direct Monte Carlo sampling over $1/x^2$ densities with upper atoms suffered from high tail variance.
3. **Multi-Item Lazy IC LP Scaling**: Solving exact rational LPs for $k \ge 3$ items with large support sizes exceeded memory limits, while small supports failed to capture sufficient tail mass.

## What Worked
1. **Analytical 1D Reduction and Exact Piecewise Antiderivatives**:
   - For two items with independent capped equal-revenue CDF $F(x) = 1 - 1/x$ on $[1, n)$ with atom $1/n$ at $n$, we reduced the 2D revenue integral over decision regions to closed-form piecewise 1D integrals across breakpoints $1 < S - 1 < n - D < D + 1 < n$ (where $D = 2(p_2 - p_1)$).
   - Initial discovery scripts in `how-we-built-it/` used `scipy.integrate.quad` floating-point quadrature, whereas `verify-it-yourself/verify_certificate.py` evaluates the exact closed-form piecewise antiderivatives directly in 60-digit `decimal.Decimal` arithmetic.
2. **Menu Threshold Optimization**:
   - We analyzed the 3-entry menu parameterized by threshold $S$: lottery $(1/2, 1/2)$ at price $p_1 = S/2$, and single items at price $p_2 = \alpha n$.
   - In the asymptotic limit $n \to \infty$, the total revenue simplifies to:
     $$\operatorname{Rev}(S) = 2 + \frac{\ln(S-1)}{S}$$
   - Maximizing this function yields $\frac{d}{dS}\left[\frac{\ln(S-1)}{S}\right] = 0 \iff \ln(S-1) = 1 + \frac{1}{S-1}$, giving optimal threshold $S^* \approx 4.59112$.
   - CMS set $S = 5$, giving $2 + \frac{\ln 4}{5} = 2 + \frac{2\ln 2}{5}$, ratio $1 + \frac{\ln 2}{5} \approx 1.138629436$.
3. **Exact Rational Instance & Finite Closed-Form Evaluation**:
   - Choosing the exact rational parameter $S = 23/5 = 4.6$ ($p_1 = 23/10 = 2.3$, $\alpha = 3/8$):
     $$\lim_{n \to \infty} \frac{R}{D} = 1 + \frac{5}{46} \ln\left(\frac{18}{5}\right) \approx 1.139231940$$
   - Evaluating the exact closed-form antiderivatives on the finite instance $n = 50000$ and $p_2 = 18750$ establishes $R = 2.2781399836552$, $D = 2.0$, and ratio $R/D = 1.1390699918276$, beating the CMS bar by surplus $4.40555716 \times 10^{-4} > 10^{-4}$ under conservative lowest-price tie-breaking.
