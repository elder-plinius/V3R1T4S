# How We Found It

*contributor text, unverified*

## The Brief
The monomer-dimer entropy $h_2$ on the 2D square lattice represents the asymptotic growth rate of matchings per site (Hosoya index growth rate, OEIS A028420). Rodney Baxter provided a heuristic estimate $e^{h_2} \approx 1.940215351$ in 1968, Shmuel Friedland and Uri Peled certified 8 decimals in 2005, and Yong Kong (2006, Phys. Rev. E 74, 061102) published 11-12 digits ($h_2 = 0.662798972834$, bracket $[0.662798972831, 0.662798972845]$). At unit monomer activity, the model has no phase transition (Heilmann-Lieb theorem) and correlations decay exponentially.

## What Failed
1. **Naive Tensor Contraction**: Attempting to contract 9 vertex tensors simultaneously led to exponential blowup; factoring into $M_{n,w} = T[n]^T C T[w]$ reduced complexity to $O(\chi^3)$.
2. **Early Step-34 `log(norm_t)` Plateau**: Our initial `ctmrg_monomer_dimer.py` run stopped at step 34 using the non-gauge-invariant `log(norm_t)` proxy, producing a false plateau at decimal place 29 (`...2343893...`) stored in the frozen file `object/h2_monomer_dimer_certified_digits.txt`. Re-running with the gauge-invariant CTMRG free-energy ratio to full fixed-point convergence ($|\Delta h_2| < 10^{-75}$) and cross-checking with independent reflection-symmetric VUMPS exposed this exact discrepancy: the true thermodynamic value is `0.66279897283374591515519623439772556609329...` (`9` at decimal place 29). We keep `object/` byte-identical to preserve the submission hash `0d679695` and narrow the claim on the frozen object to the **28** exact matching fractional digits (`0.6627989728337459151551962343`).
3. **Finite-Width Enclosure Below `p1`**: Width-15 odd (`2192` cyclic orbits) and width-16 even (`4116` cyclic orbits) periodic transfer matrices rigorously bracket $h_2$ within $[0.6627989727893191, 0.6627989728449089]$, which shares 9 decimal places — below the 12-decimal `p1` threshold. We drop `p1` rather than overstating the enclosure width.

## What Worked
1. **Method 1 — Gauge-Invariant Symmetric CTMRG (332-bit MPFR)**: Iterating the rank-4 vertex tensor $W_{n,e,s,w} = [n+e+s+w \le 1]$ to full fixed-point convergence across $\chi \in \{8, 12, 16, 20, 24, 28, 32, 36\}$ converges monotonically to `h2 = 0.662798972833745915155196234397725566093293...`.
2. **Method 2 — Reflection-Symmetric VUMPS (192-bit MPFR)**: Solving the infinite row-to-row transfer MPO directly via variational uniform Matrix Product States across $D \in \{12, 16, 20, 24, 28, 32\}$ (no corner matrices) agrees identically with Method 1 across all 33+ fractional digits over the last three truncation increases (`20 -> 24 -> 28 -> 32`).
3. **Independent Full-Vector Collatz-Wielandt Verification**: Exporting complete ordered cyclic orbit vectors for $W \in \{12, 13, 14, 15, 16\}$ inside `verify-it-yourself/` and applying the periodic transfer operator directly from vertex definition in exact integer arithmetic establishes rigorous outward-rounded bounds without trusting reported gaps.
