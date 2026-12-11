# Pre-registration: arch-comp-ainncs-docking-full-initial-set

Frozen (UTC, from `date -u`): 2026-12-10T01:29:28Z
Target id: `arch-comp-ainncs-docking-full-initial-set`
Benchmark files (sha256):
- `data/model.onnx`: `cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7`
- `data/dynamics.m`: `fdfa1cad73e34e056cba033d25d01da2ada42b1f0f03f842ed8033971f4327a1`
- `data/specification.txt`: `3542ea2d5cb6a61c4162b4520a61ca141e136f187e441acd7b6bf84bd0070fdf`

## Verbatim success criterion (from bank)

> Success means ONE of the following for the unmodified benchmark (model.onnx, dynamics.m and specification.txt from https://github.com/Kiguli/ARCH-COMP2026, sha256 of all three recorded; zero-order hold with a 1 s period: at each instant k = 0,...,39 the force u_k = N(x(k)) is computed from the state at time k and held constant on [k, k+1)). (F) FALSIFICATION: an initial state x0 = (sx, sy, vx, vy) written as exact decimals, with x0 in the closed box X0 checked exactly in rational arithmetic, and a time t* in [0, 40], such that g(x(t*)) = sqrt(vx^2 + vy^2) - 0.2 - 2*0.001027*sqrt(sx^2 + sy^2) >= 1e-6, where the trajectory is computed by the skeptic with the plant integrated exactly between instants (closed-form matrix-exponential solution of the linear ODE in at least 50-digit arithmetic) and N evaluated (i) by onnxruntime CPUExecutionProvider in float32 on the float32-rounded state and (ii) in float64 by a second runtime that is not onnxruntime (onnx.reference.ReferenceEvaluator or a torch re-implementation of the same weights); the violation g >= 1e-6 must hold at some t in [0, 40] in both runs. (V) VERIFICATION of the whole X0: a finite list of axis-aligned boxes whose union contains X0 (checked exactly in rational arithmetic) such that every box is proven safe for all t in [0, 40] (the continuous interval, not only the 41 instants) either (V-a) by a pinned public release of a sound set-based reachability tool (JuliaReach/ClosedLoopReachability.jl, CORA, CROWN-Reach, POLAR-Express, or immrax run in zero-order-hold mode), re-run by the skeptic with the claimant's stated parameters on the unmodified network, returning a verified/satisfied verdict twice in a row; statistical tools (GoTube), sampling and non-validated integration never count; or (V-b) by an explicit interval certificate that the skeptic's own code re-checks: per box and step k, state enclosures B_k (B_0 containing the box) and force enclosures U_k with N(B_k) inside U_k proven by the skeptic's float64 interval or CROWN bound computation, exact-flow images of B_k x U_k at time k+1 inside B_{k+1} (or inside a listed union of boxes that are themselves certified onward), and property (14) proven for all t in [k, k+1] from B_k x U_k by interval arithmetic with outward rounding; the whole re-run of (V-a) or (V-b) must finish within 24 CPU-hours on a laptop. In both cases the live ARCH-COMP AINNCS report and benchmark repository, re-checked immediately before claiming (a newer ARCH-COMP27 AINNCS report supersedes the 2026 one), must not already list the instance as verified or falsified, and a live web search must find no earlier published sound verification or falsification of the full X0 (if one exists, the result is a replication).

## Verbatim partial wins (from bank)

- `p1`: A sound verification (same rules and re-run checks as (V-a) or (V-b), continuous time t in [0, 40]) of the sub-box `[70,106] x [70,106] x [-0.21,0.21] x [-0.21,0.21]`, or of any sub-box of X0 containing it: velocity half-width 0.21 (75% of the original radius) against the largest published sound result, JuliaReach's `[-0.14,0.14]^2` (ARCH-COMP24, 25 and 26).
- `p2`: A sound verification of the full X0 for the sampled-time version of property (14) only, i.e. at the 41 instants `t = 0, 1, ..., 40`, with every sampled state enclosed by a validated method and re-checked as in (V-a) or (V-b); reported as sampled-time and never as settling the benchmark.

## Frozen scoring rules and acceptance thresholds

1. **Outcome (F) Falsification**:
   - Exact decimal `x0 = (sx, sy, vx, vy)` with rational check `x0 in [70, 106]^2 x [-0.28, 0.28]^2` and exact decimal `t* in [0, 40]`.
   - Exact 80-digit Clohessy-Wiltshire zero-order-hold rollout produces `g(x(t*)) >= 1e-6` under BOTH `onnxruntime` CPUExecutionProvider (float32) AND float64 independent evaluation (cross-checked with `onnx.reference.ReferenceEvaluator`).
2. **Outcome (V-b) Full Verification (or `p1` / `p2`)**:
   - Exact rational box-cover verification (`fractions.Fraction`, zero gaps) proving the union of certified initial boxes contains `X0` (for `(V-b)` and `p2`) or `[70, 106]^2 x [-0.21, 0.21]^2` (for `p1`).
   - Every transition and safety bound verified using outward-rounded float64 interval arithmetic (IEEE-754 `nextafter` / directed rounding with explicit outward slack):
     - `N(B_k) subseteq U_k` proven by sound outward-rounded CROWN or IBP bounds in float64 on the exact float32-cast ONNX weights (note: any float32-vs-float64 rounding gap must also be documented or bounded if relevant, while float64 exact arithmetic on the exact float32 weight values satisfies the literal `(V-b)` requirement).
     - Exact-flow image `Phi(1)*B_k + Gamma(1)*U_k subseteq B_{k+1}` (or `subseteq union` of listed certified boxes for step `k+1`, or absorbed into a certified step-invariant safe box cover).
     - For continuous time (`(V-b)` and `p1`): for every step `k in {0, ..., 39}` and a partition `0 = tau_0 < tau_1 < ... < tau_M = 1`, outward-rounded `g(Phi([tau_r, tau_{r+1}])*B_k + Gamma([tau_r, tau_{r+1}])*U_k) <= 0` for all `r`, AND at `t = 40`, `g(B_40) <= 0`. (For `p2`: `g(B_k) <= 0` at `k = 0, ..., 40`.)
   - Independent re-check time on this laptop strictly under 24 CPU-hours (target: under 10 minutes for fast skeptic verification!).
3. **Priority order**: If `(F)` succeeds, claim `(F)` (full solution). Otherwise, pursue full `(V-b)` first; only fall back to `p1` or `p2` if full `(V-b)` cannot be completed within the run budget.

## Null test

null_test: not needed because both falsification (F) and verification (V-b / p1 / p2) are deterministic mathematical certificates (an explicit counterexample checked by exact 80-digit ODE integration and two runtimes, or an exact rational box cover plus outward-rounded interval-arithmetic proof checked deterministically by an independent verifier), not statistical or search-vs-chance claims.

## Baseline

No empirical benchmark baseline applies (`kit/RUN.md` step 3c: explicit object / certificate checked deterministically). As a calibration check, our verifier will first confirm JuliaReach's published verified sub-box `[70, 106]^2 x [-0.14, 0.14]^2`.
