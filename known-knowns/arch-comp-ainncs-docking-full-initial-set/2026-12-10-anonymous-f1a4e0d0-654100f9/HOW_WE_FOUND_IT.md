# How We Found It

*(contributor text, unverified)*

## The Brief

The ARCH-COMP AINNCS 2D Spacecraft Docking benchmark models a deputy spacecraft approaching a target under linear Clohessy–Wiltshire relative motion ($m = 12\text{ kg}$, $n = 0.001027\text{ rad/s}$) driven by a 2×256 `tanh` neural thruster controller with a 1 s zero-order hold over $t \in [0, 40]\text{ s}$. Every trajectory starting in $X_0 = [70, 106]^2 \times [-0.28, 0.28]^2$ must obey the nonlinear speed-vs-distance property (14), $\sqrt{v_x^2 + v_y^2} \le 0.2 + 2n\sqrt{s_x^2 + s_y^2}$, for all continuous $t \in [0, 40]\text{ s}$. From ARCH-COMP22 through ARCH-COMP26 (and in Sep–Dec 2026 papers CLIPPER and ReachECO), no tool had either verified or falsified the unmodified full initial set $X_0$.

## What Failed First

1. **Falsification search (`evaluator-first` and `optimizer`):**
   - Exhaustive corner/grid/random scanning (`131,153` trajectories at $\Delta\tau = 0.05\text{ s}$) found zero violations, with global maximum $g = -0.0073558285$ right at the $t = 0$ corners $(70, 70, \pm 0.28, \pm 0.28)$, dropping to $-0.0256$ by $k = 1$ and staying $\le -0.0437$ for $k \in [5, 40]$.
   - Exact JAX float64 PGD across 52 time instants (`399,360` gradient evaluations) plus L-BFGS-B, CMA-ES, Differential Evolution, and a 20,001-point continuous scan also found zero violations (`max g = -0.0073558285` at $t = 0$; `-0.0255815` for $t \ge 1\text{ s}$). This strongly indicated the benchmark is genuinely **safe** rather than falsifiable.
2. **Why single-box / per-tile flowpipe tools fail (`evaluator-first` and `search-engineer`):**
   - Single-box reachability mixes fast-far trajectories near $(106, 106)$ with slow-near trajectories near $(66, 66)$, creating a spurious `+0.09 m/s` violation in property (14).
   - Even splitting $X_0$ into $1\text{ m} \times 1\text{ m}$ spatial tiles and re-gridding velocity onto $\Delta v = 0.01\text{ m/s}$ while keeping an un-snapped per-tile position hull $S_k$ failed at $k = 9\text{–}28$ (`max_g = +0.000045` to `+0.000580`) because $S_k$ expanded to `2.4–3.6 m`, re-introducing position-velocity wrapping.
3. **Early certificate bugs caught by our own audit (`contrarian` and `far-import`):**
   - A saturated-neuron slope clamp in an early `tanh` relaxation caused 4–10× CROWN bloat until fixed via a tail check at $|z| \ge 16$.
   - Coarse `tier 0` corner boxes at $k = 0$ spilled into unsafe velocity cells at $k = 1$ until backward-aware image-safety refinement was added.
   - An initial multi-tier certificate allowed a cell refined at $k = 0$ to be re-inserted at $k = 7$, masking its `min_k = 0` children; caught immediately by our independent verifier and eliminated with a `refined` set.

## What Worked

1. **Mathematical lemmas (`formalist`):**
   - Proved all 24 entries of $\Phi(\tau), \Gamma(\tau)$ are strictly monotone or constant on $\tau \in [0, 1]$, reducing continuous-time enclosures on $[k, k+1]$ to $M = 8$ endpoint-exact matrix slices.
   - Proved a universal 3-point outward-rounded `tanh` linear-bound lemma and BLAS-vectorized parallel-slope CROWN achieving `1.03x–1.11x` box tightness at `> 20,000 boxes/s`.
   - Measured strong closed-loop velocity contraction eigenvalues (`0.393`, `0.659`) toward a smooth 2D position-velocity manifold for $k \ge 8$.
2. **5-tier exact-rational global 4D cell DAG (`far-import`):**
   - Imported Conley-index / GAIO symbolic cell mapping so both position and velocity snap onto a shared 5-tier dyadic exact-rational grid (Tier 0: $2\text{ m} \times 0.04\text{ m/s}$ down to Tier 4: $1\text{ m} \times 0.005\text{ m/s}$), merging neighboring tiles instead of duplicating flowpipes.
   - Padded every certified force box by `u_pad = 1e-3 N` (quantized outward to `1e-4 N`) so both standard asymmetric CROWN and parallel-slope CROWN independently verify $N(B) \subseteq U_{\text{cert}}$ with `>= +1.266e-4` slack.
   - Closed the entire benchmark $X_0$ over continuous $t \in [0, 40]\text{ s}$ in `1,739,318` unique cells (`100.5 s` build; `20.80 MB` across 35 chunks `< 660 KB` each; `global max continuous-time g = -0.00193039 <= 0`; independently re-verified in `0.048 CPU-hours`).
