# Independent REPRODUCE Verification Report

context: subagent
role: REPRODUCE skeptic (V3R1T4S three-skeptic panel)
target_id: arch-comp-ainncs-docking-full-initial-set

## 1. Quoted Benchmark Definition & Success Criterion

From `claim/CLAIM.md` (verbatim criterion `(V)` / `(V-b)`):

> Success means ONE of the following for the unmodified benchmark (`model.onnx`, `dynamics.m` and `specification.txt` from `https://github.com/Kiguli/ARCH-COMP2026`, sha256 of all three recorded; zero-order hold with a 1 s period: at each instant `k = 0,...,39` the force `u_k = N(x(k))` is computed from the state at time `k` and held constant on `[k, k+1)`). ... `(V)` VERIFICATION of the whole `X0`: a finite list of axis-aligned boxes whose union contains `X0` (checked exactly in rational arithmetic) such that every box is proven safe for all `t` in `[0, 40]` (the continuous interval, not only the 41 instants) ... or `(V-b)` by an explicit interval certificate that the skeptic's own code re-checks: per box and step `k`, state enclosures `B_k` (`B_0` containing the box) and force enclosures `U_k` with `N(B_k)` inside `U_k` proven by the skeptic's float64 interval or CROWN bound computation, exact-flow images of `B_k x U_k` at time `k+1` inside `B_{k+1}` (or inside a listed union of boxes that are themselves certified onward), and property (14) proven for all `t` in `[k, k+1]` from `B_k x U_k` by interval arithmetic with outward rounding; the whole re-run of `(V-a)` or `(V-b)` must finish within 24 CPU-hours on a laptop.

From `claim/data/specification.txt` (verbatim):

```text
Initial States:
    x1 = [70, 106]
    x2 = [70, 106]
    x3 = [-0.28, 0.28]
    x4 = [-0.28, 0.28]

control step = 1 second

Property:
    sqrt(x3^2 + x4^2) <= 0.2 + 2*0.001027*sqrt(x1^2 + x2^2)
```

From `claim/data/dynamics.m` (verbatim):

```matlab
function [dstates] = dynamics(states,actions)
    m = 12;
    n = 0.001027;

    x = states(1);
    y = states(2);
    x_dot = states(3);
    y_dot = states(4);

    Fx = actions(1);
    Fy = actions(2);

    dstates(1,1) = x_dot;
    dstates(2,1) = y_dot;
    dstates(3,1) = 2*n*y_dot + 3*(n^2)*x + Fx/m;
    dstates(4,1) = -2*n*x_dot + Fy/m;
end
```

That is, $x = (s_x, s_y, v_x, v_y)^T$, $u = (F_x, F_y)^T$, initial box $X_0 = [70, 106]^2 \times [-0.28, 0.28]^2$, horizon $T = 40\text{ s}$ with 1 s zero-order hold, and continuous-time safety property (14):
$$g(x(t)) = \sqrt{v_x(t)^2 + v_y(t)^2} - 0.2 - 2\cdot 0.001027\sqrt{s_x(t)^2 + s_y(t)^2} \le 0 \quad \forall t \in [0, 40].$$

## 2. Cryptographic Integrity & Artifact Audit

All benchmark and certificate artifacts inside `claim/` were independently hashed and checked before reading `claim/verify_cert.py`:

| File | Bytes | Independently Computed SHA-256 | Matches Claim / Manifest |
|---|---:|---|---|
| `claim/data/model.onnx` | 274,562 | `cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7` | Exact match (`claim/CLAIM.md` & `claim/cert/manifest.json`) |
| `claim/data/dynamics.m` | 347 | `fdfa1cad73e34e056cba033d25d01da2ada42b1f0f03f842ed8033971f4327a1` | Exact match (`claim/CLAIM.md`) |
| `claim/data/specification.txt` | 195 | `3542ea2d5cb6a61c4162b4520a61ca141e136f187e441acd7b6bf84bd0070fdf` | Exact match (`claim/CLAIM.md`) |
| `claim/cert/manifest.json` | 7,261 | `654100f992fde2f0e7dc7e56063e9f7f725d929ef4bf75fad44a45ca55411efa` | Exact match (`claim/CLAIM.md`) |
| `claim/verify_cert.py` | — | `40d8b6fc98191d62f5a4d5b2e11bf2faa7fdd7ea143dbcc17b5dec5708ddca27` | Audited only after independent run |
| `claim/cert/cells_00.csv.gz`–`cells_34.csv.gz` (35 chunks) | all 35 exact | all 35 chunk SHA-256 digests match `claim/cert/manifest.json` | 35/35 exact match; 0 extra or missing files in `claim/cert/` |

### Controller Structure (`claim/data/model.onnx`)

Inspected directly via `onnx.load()` and validated with `onnx.checker.check_model()` (IR version 4, opset 9, `ai.onnx.ml` v2):
- Sequential 11-node feed-forward graph with single input `input_1` (`[?, 4]`, float32) and single output `postprocess_filter_std_clip` (`[?, 2]`, float32):
  `MatMul(W_pre) -> MatMul(W1) -> Add(b1) -> Tanh -> MatMul(W2) -> Add(b2) -> Tanh -> MatMul(W3) -> Add(b3) -> MatMul(W_post) -> Tanh`.
- Exact weight shapes (all float32 initializers, promoted losslessly to float64):
  - `W_pre`: `(4, 4)` strictly diagonal with positive entries `[float32(0.01), float32(0.01), 2.0, 2.0]` (off-diagonal max = `0.0`).
  - `W1`: `(4, 256)`, `b1`: `(256,)`; `W2`: `(256, 256)`, `b2`: `(256,)`; `W3`: `(256, 4)`, `b3`: `(4,)`.
  - `W_post`: `(4, 2)` exact 0/1 column selector `[[1,0],[0,0],[0,1],[0,0]]` selecting outputs 0 and 2.
- Cross-checked extracted float64 weights against both `onnxruntime` (`CPUExecutionProvider`) and `onnx.reference.ReferenceEvaluator` on 1,000 random points in $X_0$: max `|ORT - RefEval| = 2.98e-7`, max `|ORT - f64(X64)| = 3.32e-7`.

## 3. Re-Derivation of Every Proof Step

Before reading `claim/verify_cert.py`, an independent verifier (`panel_reproduce_check.py`) was written from scratch directly from the definitions in Section 1 and executed exhaustively over all `1,739,318` cells.

### Step A — Exact Clohessy–Wiltshire Flow & Monotonicity on $[0, 1]$

From `claim/data/dynamics.m`, $\dot{x} = Ax + Bu$ with $m = 12$, $n = 0.001027$, constant $u$ on $[k, k+1)$. Integrating $\dot{v}_y + 2n\dot{s}_x = F_y/m$ and substituting into $\ddot{s}_x = 3n^2 s_x + 2n v_y + F_x/m$ yields $\ddot{s}_x + n^2 s_x = 4n^2 s_x(0) + 2n v_y(0) + F_x/m + (2n F_y/m)\tau$. Solving with $\theta = n\tau$, $c = \cos\theta$, $s = \sin\theta$ gives $x(k+\tau) = \Phi(\tau)x(k) + \Gamma(\tau)u_k$ with:
$$
\Phi(\tau) = \begin{pmatrix}
4 - 3c & 0 & s/n & 2(1-c)/n \\
6(s-\theta) & 1 & 2(c-1)/n & (4s-3\theta)/n \\
3ns & 0 & c & 2s \\
6n(c-1) & 0 & -2s & 4c-3
\end{pmatrix}, \quad
\Gamma(\tau) = \frac{1}{m}\begin{pmatrix}
(1-c)/n^2 & 2(\theta-s)/n^2 \\
2(s-\theta)/n^2 & (4(1-c)-\frac{3}{2}\theta^2)/n^2 \\
s/n & 2(1-c)/n \\
2(c-1)/n & (4s-3\theta)/n
\end{pmatrix}.
$$

Verification:
- Compared the closed-form matrices against 80-digit `mpmath.expm` of the $6\times 6$ augmented generator $\begin{pmatrix}A & B \\ 0 & 0\end{pmatrix}\tau$ at all slice endpoints $\tau_r = r/8$ ($r = 0,\dots,8$): max entrywise error `1.583e-76` ($< 10^{-70}$).
- Analytic monotonicity proof on $\tau \in (0, 1]$: since $\theta = n\tau \in (0, 0.001027]$, we have $\sin\theta > 0$, $1 - \cos\theta > 0$, $\cos\theta > \cos(0.001027) > 0.999999 > 3/4$, and $4\sin\theta - 3\theta > \theta(1 - \frac{2}{3}\theta^2) > 0$. Inspecting all 24 time derivatives $\dot{\Phi}_{ij}(\tau), \dot{\Gamma}_{ij}(\tau)$ shows every entry is either identically constant ($\Phi_{01}, \Phi_{11}, \Phi_{21}, \Phi_{31}$) or strictly monotone on $[0, 1]$ (confirmed across 200 sub-steps in 80-digit arithmetic).
- Consequently, on each of the 8 slices $[r/8, (r+1)/8]$, every entry achieves its exact minimum and maximum at the slice endpoints, so converting the 80-digit endpoint values to float64 with exact directed rounding (`mp.mpf(f_lo) <= exact <= mp.mpf(f_hi)`) yields unconditionally sound interval enclosures $[\Phi_r^{\text{lo}}, \Phi_r^{\text{hi}}], [\Gamma_r^{\text{lo}}, \Gamma_r^{\text{hi}}]$ for all $\tau \in [r/8, (r+1)/8]$ and $[\Phi_1^{\text{lo}}, \Phi_1^{\text{hi}}], [\Gamma_1^{\text{lo}}, \Gamma_1^{\text{hi}}]$ at $\tau = 1$.

### Step B — Exact Rational Tier Hierarchy & $X_0$ Cover (`min_k = 0`)

- Verified in exact `fractions.Fraction` arithmetic that the 5 tiers in `claim/cert/manifest.json` form an exact 4-ary dyadic refinement hierarchy:
  - Tier 0: $ds = 2, dv = 1/25$ (`62,716` cells)
  - Tier 1: $ds = 2, dv = 1/50$ (2x2 velocity split, `341,872` cells)
  - Tier 2: $ds = 2, dv = 1/100$ (2x2 velocity split, `245,783` cells)
  - Tier 3: $ds = 1, dv = 1/100$ (2x2 position split, `115,474` cells)
  - Tier 4: $ds = 1, dv = 1/200$ (2x2 velocity split, `973,473` cells; of which `8,490` are terminal `min_k = 40`)
- Verified exact uniqueness across all `1,739,318` rows (0 duplicate `(tier, ix, iy, ivx, ivy)` keys) and all field invariants (`tier in 0..4`, `min_k in 0..40`, `t_next in 0..4` and `q0_lo <= q0_hi`, `q1_lo <= q1_hi` on all `1,730,828` non-terminal rows).
- Verified in `Fraction` arithmetic that $X_0 = [70, 106]^2 \times [-0.28, 0.28]^2$ aligns identically to tier-0 indices `ix, iy in [35, 53)` and `ivx, ivy in [-7, 7)`, an exact partition into $18 \times 18 \times 14 \times 14 = 63,504$ tier-0 cells.
- Bottom-up exact dyadic aggregation confirmed that **all `63,504 / 63,504` tier-0 cells of $X_0$ are covered at `min_k = 0`** (`62,716` directly at tier 0 + `788` via exact finite dyadic refinement across tiers 1–4, 0 gaps). Thus $X_0 \subseteq \mathcal{S}_0$ holds in exact rational arithmetic.

### Step C — Outward-Rounded Float64 CROWN Enclosure $N(B) \subseteq U_{\text{cert}}$

- Each exact rational cell $B$ was converted to an outward-rounded float64 box via `np.nextafter` (exact on integer position bounds, 1 ULP outward on non-dyadic velocity bounds $k/D$).
- For every hidden $\tanh$ activation on $[l, u]$, we proved and implemented an unconditionally sound outward-rounded parallel linear relaxation $a z + b_L \le \tanh(z) \le a z + b_U$ with chord slope $a = \mathrm{clip}((\tanh(u)-\tanh(l))/(u-l), 0, 1)$:
  - On $[L_+, u] = [\max(0, l), u]$ where $\tanh$ is concave, for any float64 point $d_+ \in [L_+, u]$, $\tanh(z) - a z \le (\tanh(d_+) - a d_+) + (\mathrm{sech}^2(d_+) - a)(z - d_+)$, bounded outward without depending on `arctanh` precision; combined with convexity on $[l, 0]$, this bounds $\max_{z \in [l,u]}(\tanh(z) - a z)$ unconditionally. Exact odd symmetry bounds the minimum.
  - Note: An initial prototype using endpoint-to-tangent slopes on S-shaped zero-crossing neurons was looser by ~0.005 on wide crossing intervals like $[-0.018, +0.525]$ because the tangent near $0$ has slope $\approx 1$ and overshoots at $u$. Switching to chord-slope parallel relaxation (which `claim/verify_cert.py` also uses on crossing neurons in both its `parallel` and `asymmetric` modes) resolved this completely.
- Every matrix multiplication and bias accumulation in layers 1, 2, and 3 tracked rigorous Higham/Rump dot-product rounding error bounds ($\gamma_K$ inflated by $\ge 2\times$ plus `np.nextafter` outward on final additions/subtractions, and `EPS_TANH = 8 * 2^-53` on all `tanh` calls), intersected with sound IBP on layer 2, and compared against **inward-rounded** `U_cert` (`nextafter(q_lo / 10000, +inf)` and `nextafter(q_hi / 10000, -inf)`) so that float64 containment strictly implies exact rational containment $N(B) \subseteq [q_{0,\text{lo}}/10^4, q_{0,\text{hi}}/10^4] \times [q_{1,\text{lo}}/10^4, q_{1,\text{hi}}/10^4]$.
- Built-in self-tests verified 0 violations across 20,000 random intervals ($2.02 \times 10^6$ test points) for `tanh_crown_relax` and 0 violations across 100 random boxes (8,000 corner/interior evaluations in both float64 and `onnxruntime` float32).
- **Exhaustive result over all `1,730,828` non-terminal cells**: **0 failures**; minimum inward-rounded `U_cert` slack = **`+1.265901245585e-04`**.

### Step D — Continuous-Time Property (14) & Terminal $k = 40$ Safety

- Using **outward-rounded** `U_cert` (`nextafter(q_lo / 10000, -inf)` and `nextafter(q_hi / 10000, +inf)`), exact 4-corner outward-rounded interval matrix-vector multiplication (`iv_matvec_flow`), and exact rational lower bounds `C0_LO <= 1/5` and `C1_LO <= 2054/10^6` (`frac_to_f64_down`), we computed an outward-rounded upper bound on $g(\Phi(\tau)B + \Gamma(\tau)U_{\text{cert}})$ over all 8 slices $[r/8, (r+1)/8]$ for every non-terminal cell, plus $g(B)$ directly for every terminal `min_k = 40` cell:
  - All `1,730,828` non-terminal cells across all 8 slices (`13,846,624` cell-slice enclosures): **0 violations**; global max continuous-time $g = \mathbf{-0.001930387737 \le 0}$ (attained in slice 0; matches `claim/cert/manifest.json`'s `-0.0019303877369448918` to 12 decimal places).
  - All `8,490` terminal (`min_k = 40`) cells: **0 violations**; max terminal $g(B) = \mathbf{-0.005784472150 \le 0}$.
- Independent trajectory sanity check: 2,016 40-second trajectories from $X_0$ (all 16 corners + 2,000 random initial states) integrated with exact CW flow matrices and evaluated with both float64 weights and float32 `onnxruntime` gave identical empirical $\max g = -0.007355829$ (strictly below the certified upper bound `-0.001930388`).

### Step E — Exact Step-1 Containment & Mathematical Induction for $k = 0, \dots, 40$

- For every non-terminal cell $c$ (`min_k(c) <= 39`), we computed the outward-rounded step-1 enclosure $[y_1^{\text{lo}}, y_1^{\text{hi}}] \supseteq \Phi(1)B_c + \Gamma(1)U_c$ and snapped it to the enclosing integer grid box at tier `t_next(c)` using exact `Fraction` boundary verification whenever within $10^{-8}$ of an integer.
- **Exhaustive result**: all **`57,750,271`** step-1 target grid cells were checked and verified covered with $\text{min\_k}(\text{child}) \le \text{min\_k}(\text{parent}) + 1$:
  - `57,181,044` directly certified at tier `t_next`,
  - `569,227` covered by exact finite dyadic refinement at finer tiers,
  - `0` requiring coarser ancestors,
  - **`0` uncovered cells**.
- **Induction closure**: Define $\mathcal{S}_k = \bigcup\{B_c : c \in \mathcal{C},\ \text{min\_k}(c) \le k\}$, which is monotone ($\mathcal{S}_0 \subseteq \mathcal{S}_1 \subseteq \dots \subseteq \mathcal{S}_{40}$).
  1. *Base case*: $x(0) \in X_0 \subseteq \mathcal{S}_0$ (Step B).
  2. *Inductive step*: If $x(k) \in \mathcal{S}_k$ for $k \in \{0, \dots, 39\}$, then $x(k) \in B_c$ for some certified cell $c$ with $\text{min\_k}(c) \le k \le 39$ (hence $c$ is non-terminal). By Step C, $u_k = N(x(k)) \in U_c$. By Step D, $g(x(k+\tau)) \le -0.001930387737 \le 0$ for all $\tau \in [0, 1]$. By Step E, $x(k+1) = \Phi(1)x(k) + \Gamma(1)u_k \in \mathcal{S}_{\text{min\_k}(c)+1} \subseteq \mathcal{S}_{k+1}$.
  3. *Conclusion*: By induction over $k = 0, \dots, 39$, every trajectory starting in $X_0$ satisfies $g(x(t)) \le 0$ for every continuous time $t \in [0, 40]$, and $x(40) \in \mathcal{S}_{40}$ (where every terminal cell also satisfies $g(B) \le -0.005784472150 \le 0$).

## 4. Author Verifier Audit, Reproduction, & Determinism

After the independent checker completed and passed, `claim/verify_cert.py` was inspected and executed from `claim/` with `OMP_NUM_THREADS=4` under both documented CROWN methods, plus a repeated run to verify determinism:

| Run | Verifier & Options | Cells Checked | Min `U_cert` Slack | Global Max $g(t \in [0,40])$ | Wall Time | CPU Time (user+sys) | CPU-Hours | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Independent (from scratch) | `panel_reproduce_check.py` (parallel CROWN) | 1,739,318 | `+1.265901245585e-04` | `-0.001930387737` | 173.12 s | 177.49 s | 0.04930 | `PASS` |
| Author Run 1 | `claim/verify_cert.py --method asymmetric` | 1,739,318 | `+1.266003e-04` | `-0.00193039` | 163.06 s | 173.70 s | 0.04825 | `PASS` |
| Author Run 2 | `claim/verify_cert.py --method parallel` (1st) | 1,739,318 | `+1.265901e-04` | `-0.00193039` | 123.60 s | 129.71 s | 0.03603 | `PASS` |
| Author Run 3 | `claim/verify_cert.py --method parallel` (2nd) | 1,739,318 | `+1.265901e-04` | `-0.00193039` | 122.45 s | 128.72 s | 0.03576 | `PASS` |

Key observations from the comparison:
- Exact numerical agreement between the independent verifier and `claim/verify_cert.py --method parallel` on every reported metric (`+1.265901e-04` min slack, `-0.00193039` max continuous-time $g$, `1,730,828` non-terminal + `8,490` terminal = `1,739,318` unique cells).
- Exact reproduction of `claim/REPRODUCE.md`'s expected output for `--method asymmetric` (`+1.266003e-04`, `-0.00193039`, `PASS`).
- Exact determinism across repeated runs (Runs 2 and 3 produce identical verified counts, slacks, bounds, and `PASS` verdict).
- Compute budget: `0.04930 CPU-hours` (independent verifier) and `0.04825 CPU-hours` (author asymmetric verifier) — roughly **490x below** the 24 CPU-hour cap in criterion `(V-b)`.
- Minor audit note on `claim/verify_cert.py`: its lightweight protobuf reader extracts the 8 initializer tensors by name and relies on the pinned `MODEL_SHA256_EXPECTED` digest to fix the computation graph; our independent verifier additionally validated the full 11-node ONNX graph topology via `onnx.load()` and `onnx.checker.check_model()`, closing that trust gap completely.

## 5. Verdict

Every file hash, mathematical proof step, exact rational initial-set cover, outward-rounded CROWN enclosure, continuous-time safety enclosure on all 8 slices of $[0, 1]$, terminal $k = 40$ safety enclosure, exact step-1 containment across all `57,750,271` child transitions, finite induction to $t \in [0, 40]$, determinism, and CPU-time budget (`0.049 CPU-hours <= 24 CPU-hours`) has been independently and exhaustively reproduced on all `1,739,318` cells with zero discrepancies.

pass: true
