# CRITERION Audit Report

context: subagent
target_id: arch-comp-ainncs-docking-full-initial-set
role: CRITERION
confirmed_scope: The 5-tier exact-rational interval certificate cert/manifest.json (sha256 654100f992fde2f0e7dc7e56063e9f7f725d929ef4bf75fad44a45ca55411efa, 1,739,318 unique 4D cells) satisfies full criterion (V-b) for target arch-comp-ainncs-docking-full-initial-set on the unmodified Kiguli/ARCH-COMP2026 Docking benchmark (commit d55dcc39f6496720adbf8ffdb7ff8c6e04bb8f26; model.onnx sha256 cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7), proving continuous-time property (14) sqrt(vx^2 + vy^2) <= 0.2 + 2*0.001027*sqrt(sx^2 + sy^2) for every initial state in X0 = [70, 106]^2 x [-0.28, 0.28]^2 and all t in [0, 40] s under 1 s zero-order hold with exact-real / float64-bounded controller semantics.

## 1. Bank Verbatim Match

Comparing `claim/CLAIM.md` against `repo/bank/targets.json` entry `arch-comp-ainncs-docking-full-initial-set`:

- `success_criterion`: character-for-character exact match (2,741 / 2,741 characters), including both `(F)` and `(V-a)`/`(V-b)`, the 24 CPU-hour budget, and the live ARCH-COMP / literature non-subsumption clause.
- `partial_wins`: both `p1` (sub-box `[70,106]^2 x [-0.21,0.21]^2`) and `p2` (sampled-time 41 instants only) are quoted verbatim without omission or alteration.
- Benchmark file pins:
  - `claim/data/model.onnx`: `274,562` bytes, sha256 `cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7` — exact match to the bank pin, `claim/CLAIM.md`, `claim/status_record.md`, and `claim/cert/manifest.json`.
  - `claim/data/dynamics.m`: sha256 `fdfa1cad73e34e056cba033d25d01da2ada42b1f0f03f842ed8033971f4327a1` — exact match to `claim/CLAIM.md` and `claim/status_record.md`.
  - `claim/data/specification.txt`: sha256 `3542ea2d5cb6a61c4162b4520a61ca141e136f187e441acd7b6bf84bd0070fdf` — exact match to `claim/CLAIM.md` and `claim/status_record.md`.
  - `claim/cert/manifest.json`: sha256 `654100f992fde2f0e7dc7e56063e9f7f725d929ef4bf75fad44a45ca55411efa` — exact match to `claim/CLAIM.md`.

## 2. Benchmark Semantics Audit

Direct inspection of `claim/data/dynamics.m`, `claim/data/specification.txt`, and the full ONNX protobuf graph of `claim/data/model.onnx` confirms exact semantic alignment with `claim/CLAIM.md`, `claim/cert/manifest.json`, and `claim/verify_cert.py`:

- **Plant dynamics (`claim/data/dynamics.m`)**: Autonomous linear Clohessy-Wiltshire ODE with $m = 12$, $n = 0.001027$, state $(x, y, \dot{x}, \dot{y})$, control $(F_x, F_y)$, and equations $\dot{x} = \dot{x}$, $\dot{y} = \dot{y}$, $\ddot{x} = 2n\dot{y} + 3n^2 x + F_x/m$, $\ddot{y} = -2n\dot{x} + F_y/m$. The $6 \times 6$ augmented matrix exponential $\exp(M\tau)$ in `claim/verify_cert.py` encodes the exact zero-order-hold solution $(\Phi(\tau), \Gamma(\tau))$ for constant $(F_x, F_y)$ on $\tau \in [0, 1]$.
- **Controller (`claim/data/model.onnx`)**: Pure protobuf inspection confirms all 11 nodes and 8 float32 initializers of the unmodified `tf2onnx` opset-9 graph: `input_1` $\to$ `MatMul(W_pre 4x4)` (`diag(float32(0.01), float32(0.01), 2.0, 2.0)`) $\to$ `MatMul(W1 4x256)` $\to$ `Add(b1)` $\to$ `Tanh` $\to$ `MatMul(W2 256x256)` $\to$ `Add(b2)` $\to$ `Tanh` $\to$ `MatMul(W3 256x4)` $\to$ `Add(b3)` $\to$ `MatMul(W_post 4x2)` (selecting indices `[0, 2]`) $\to$ `Tanh` $\to$ `postprocess_filter_std_clip`. Every pre-processing, hidden, post-processing, and final `Tanh` layer is retained without simplification or truncation.
- **Initial set, hold period, horizon, and safety property (`claim/data/specification.txt` + bank criterion)**:
  - $X_0 = [70, 106]^2 \times [-0.28, 0.28]^2$ (exact match).
  - 1 s zero-order hold: $u_k = N(x(k))$ held constant on $[k, k+1)$ for $k = 0, \dots, 39$, covering the full continuous interval $t \in [0, 40]\text{ s}$ (exact match).
  - Nonlinear property (14): $g(x) = \sqrt{v_x^2 + v_y^2} - 0.2 - 2\cdot 0.001027\sqrt{s_x^2 + s_y^2} \le 0$ (exact match).

## 3. Clause-by-Clause Literal Audit of `(V-b)`

### 3.1 Unmodified Benchmark & Hash Recording
- **Result: PASS.** All three unmodified benchmark files from `Kiguli/ARCH-COMP2026` (commit `d55dcc39f6496720adbf8ffdb7ff8c6e04bb8f26`) are present in `claim/data/` with all three SHA-256 digests recorded in `claim/CLAIM.md` and `claim/status_record.md` (and `model_sha256` additionally pinned in `claim/cert/manifest.json`).

### 3.2 Exact Rational Cover of $X_0$ by Finite Axis-Aligned Boxes
- **Result: PASS.** Independent pure-stdlib `fractions.Fraction` verification over all 35 verified chunks (`claim/cert/cells_00.csv.gz`–`claim/cert/cells_34.csv.gz`; every chunk's byte size, SHA-256, header, and row count matches `claim/cert/manifest.json`; `1,739,318` unique `(tier, ix, iy, ivx, ivy)` cells; `cells_by_tier = [62716, 341872, 245783, 115474, 973473]`; `8,490` terminal `min_k == 40` cells; `0` invalid intervals or bad `t_next` values) confirms:
  - Tier grid spacings are exact rationals $(ds, dv)$: Tier 0 $(2, 1/25)$, Tier 1 $(2, 1/50)$, Tier 2 $(2, 1/100)$, Tier 3 $(1, 1/100)$, Tier 4 $(1, 1/200)$, with exact dyadic 4-child refinements (`v`, `v`, `s`, `v`) valid for all signed integer coordinates (including negative velocity indices).
  - $X_0$ aligns exactly to Tier-0 integer indices `ix, iy in [35, 53)`, `ivx, ivy in [-7, 7)` (63,504 Tier-0 cells).
  - Exact recursive dyadic descent confirms zero gaps at `min_k == 0`: exactly `67,881` listed `min_k == 0` boxes (`62,716` at tier 0, `2,520` at tier 1, `2,500` at tier 2, `101` at tier 3, `44` at tier 4) form an exact pairwise-interior-disjoint partition of $X_0$ with exact rational 4D volume $254016/625 = 36^2 \cdot (56/100)^2$.

### 3.3 Multi-Tier `min_k` Cell-Graph Structure vs. `(V-b)` (Hunting Hidden Quantifiers, Off-by-One Bugs, Cycles, Continuous-Time Gaps)
- **Result: PASS (no hidden quantifiers, no stretched definitions, mathematically sound induction).**
- Criterion `(V-b)` explicitly permits union-of-boxes successor transitions: *"exact-flow images of $B_k \times U_k$ at time $k+1$ inside $B_{k+1}$ (or inside a listed union of boxes that are themselves certified onward)"*.
- **Backward induction proof of soundness**: Because the plant ODE, neural controller, and safety predicate $g$ are strictly time-invariant, define $P(k, x)$ as *"starting from state $x$ at integer instant $k \in \{0, \dots, 40\}$, the exact closed-loop ZOH trajectory satisfies $g(x(t)) \le 0$ for all continuous $t \in [k, 40]$."* We check the invariant $I(k)$: *"for every certified cell $c \in \mathcal{C}$ with $\text{min\_k}(c) \le k$ and every $x \in B(c)$, $P(k, x)$ holds."*
  - **Base case ($k = 40$)**: Any $c \in \mathcal{C}$ with $\text{min\_k}(c) = 40$ directly satisfies $g(B(c)) \le 0$. Any $c \in \mathcal{C}$ with $\text{min\_k}(c) < 40$ has non-empty $U(c)$ (since $B(c) \ne \emptyset$ and $N(B(c)) \subseteq U(c)$) and satisfies $g(\Phi(\tau)x + \Gamma(\tau)u) \le 0$ for all $\tau \in [0, 1]$ — in particular at $\tau = 0$, where $\Phi(0) = I, \Gamma(0) = 0$, giving $g(x) \le 0$.
  - **Inductive step ($k+1 \implies k$, for $k \in \{0, \dots, 39\}$)**: For any $c \in \mathcal{C}$ with $\text{min\_k}(c) \le k$ (hence $\text{min\_k}(c) \le 39 < 40$, so $c$ is guaranteed non-terminal) and any $x \in B(c)$:
    1. $u_k = N(x) \in U(c)$.
    2. For all $\tau \in [0, 1]$, $x(k + \tau) = \Phi(\tau)x + \Gamma(\tau)u_k$ satisfies $g(x(k + \tau)) \le 0$. By continuity of the ODE solution across switching instants, this covers the full closed interval $[k, k+1]$.
    3. At $t = k+1$, $x(k+1) = \Phi(1)x + \Gamma(1)u_k \in \Phi(1)B(c) + \Gamma(1)U(c)$, which is contained in a finite union of listed certified boxes $c' \in \mathcal{C}$ (every grid cell of the outward-snapped integer box at tier `t_next`, resolved directly or via exact dyadic 4-child partition) all satisfying $\text{min\_k}(c') \le \text{min\_k}(c) + 1 \le k + 1$. By $I(k+1)$, $P(k+1, x(k+1))$ holds, so $g(x(t)) \le 0$ on $[k+1, 40]$.
    4. Combining $[k, k+1]$ and $[k+1, 40]$ gives $P(k, x)$.
  - **Cycles**: Cycles in the spatial cell graph (e.g., $\text{min\_k}(c') \le \text{min\_k}(c)$) do **not** break soundness because induction is strictly on the remaining finite horizon $40 - k$, not on `min_k`; a spatial cycle simply acts as a finite-horizon (in fact infinite-horizon) inductive invariant.
  - **Boundary check at $k = 0$ and $k = 40$**: Every $x_0 \in X_0$ belongs to a listed cell with $\text{min\_k} = 0$, invoking $I(0)$ to yield $g(x(t)) \le 0$ for all $t \in [0, 40]$. At $k = 39$, `allow_k = 40` covers $x(40)$, and $t = 40$ is doubly covered (by $\tau = 1$ in slice $r = 7$ of step $k = 39$ and explicitly by the terminal `min_k == 40` cells).
  - **Continuous-time monotonicity on $[0, 1]$**: Direct closed-form check of the Clohessy-Wiltshire flow matrices for $\theta = n\tau \in [0, 0.001027]$ confirms $4\cos\theta - 3 \ge 0.99999789 > 0$ and $4\sin\theta - 3\theta \ge 0$ (strictly increasing from $0$). Every entry of $\Phi(\tau)$ and $\Gamma(\tau)$ is constant or strictly monotone on $[0, 1]$, so bounding each entry on each of the 8 sub-intervals $[r/8, (r+1)/8]$ by its outward-rounded endpoint extrema encloses $\Phi(\tau)$ and $\Gamma(\tau)$ for all real $\tau \in [0, 1]$ with zero continuous-time gap.

### 3.4 Controller Precision Semantics (`float64` vs. `float32`)
- **Result: PASS.** Criterion `(V-b)` explicitly defines controller enclosure checking as *"with $N(B_k)$ inside $U_k$ proven by the skeptic's float64 interval or CROWN bound computation."* Every IEEE-754 float32 weight stored in `claim/data/model.onnx` promotes losslessly to `float64` (exact real value), and outward-rounded float64 CROWN soundly bounds exact real evaluation of $N$ on each box. The `confirmed_scope` line explicitly states exact-real / float64-bounded controller semantics so the claim is never wider than `(V-b)`.

### 3.5 Runtime Budget (`<= 24 CPU-hours on a laptop`)
- **Result: PASS (structurally compliant; actual re-run time verified by REPRODUCE).** `claim/REPRODUCE.md` reports ~160 s wall (~0.05 CPU-hours) for `--method asymmetric` and ~120 s wall for `--method parallel`, more than two orders of magnitude below the 24 CPU-hour ceiling. Independent execution timing and full certificate verification are audited by REPRODUCE, and numerical/rounding soundness is audited by BREAK.

### 3.6 Null-Model Requirement
- **Result: N/A (deterministic proof certificate).** Because `(V-b)` is a deterministic formal interval proof certificate rather than an empirical, statistical, or search-vs-chance claim, a statistical null model does not apply; zero-gap rational containment and outward-rounded sound enclosures play the corresponding rigor role.

### 3.7 Full Win vs. Partial Win & Non-Subsumption (Live Status Check)
- **Result: PASS — genuine, non-subsumed full `(V-b)` win.**
  - Not merely `p1` (proves full velocity box `[-0.28, 0.28]^2`, not `[-0.21, 0.21]^2`).
  - Not merely `p2` (proves continuous time $t \in [0, 40]\text{ s}$, not only the 41 discrete instants).
  - `claim/status_record.md` documents same-day (`2026-12-10T01:23:17Z–01:24:28Z`, HTTP 200 with SHA-256s) primary fetches of the ARCH-COMP26 AINNCS category report (`easychair.org/publications/paper/GsKW`, Sasaki et al., EPiC vol. 110, pp. 85–130: CORA `?`, JuliaReach `?` verifying only `[-0.14, 0.14]^2`, CROWN-Reach and immrax no result; Docking "remains unsolved one more year"), `Kiguli/ARCH-COMP2026`, CLIPPER (`arXiv:2609.16298`, confirming all evaluated tools fail on 2D Spacecraft Docking), and V3R1T4S PR search (no prior entry).
  - Independent live web search confirms ARCH-COMP 2027 category reports are scheduled for May–June 2027 (no superseding ARCH-COMP27 report exists) and no earlier published sound verification or falsification of the full $X_0 = [70, 106]^2 \times [-0.28, 0.28]^2$ exists.

## 4. Verdict

The claim in `claim/CLAIM.md` literally and strictly matches the full `(V-b)` success criterion of `arch-comp-ainncs-docking-full-initial-set` in `repo/bank/targets.json`, with exact rational cover of $X_0$, sound finite-horizon cell-graph induction across continuous time $t \in [0, 40]\text{ s}$, unmodified benchmark pins, and confirmed open status (no hidden quantifiers, no stretched definitions, non-subsumed full win; numerical soundness and full independent re-verification subject to the BREAK and REPRODUCE panel reports).

pass: true
