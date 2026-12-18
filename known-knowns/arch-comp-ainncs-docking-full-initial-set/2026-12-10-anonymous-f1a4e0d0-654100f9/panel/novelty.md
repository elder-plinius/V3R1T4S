# Panel Review — NOVELTY

context: subagent
target_id: arch-comp-ainncs-docking-full-initial-set
review_date_utc: 2026-12-10

## Summary Verdict

Independent live checks of the primary ARCH-COMP26 AINNCS category report, the pinned benchmark repository (including branches, tags, releases, and fork status), ARCH-COMP27 status, the V3R1T4S repository (`repo/TROPHY_CASE.md`, `repo/known-knowns/`, and open/closed pull requests), and 2024–2026 verification literature across arXiv, OpenAlex (IEEE/ACM/Springer/Zenodo), and GitHub all confirm that the unmodified ARCH-COMP AINNCS 2D Spacecraft Docking benchmark on the full initial set $X_0 = [70, 106]^2 \times [-0.28, 0.28]^2$ over continuous time $t \in [0, 40]\text{ s}$ remains **unsolved** (neither soundly verified nor falsified) as of `2026-12-10`.

A sound continuous-time verification certificate for full $X_0$ under criterion `(V-b)` (as claimed in `claim/CLAIM.md`, `claim/REPRODUCE.md`, and `claim/cert/manifest.json`, subject to technical soundness confirmation by the VERIFIER and AUDITOR panelists) **strictly beats every published result** and is not obtainable by trivial edits (restriction, deletion, symmetry, relabelling, propagation, or local numerical polish) of any published partial certificate.

## 1. Honest Single-GET Live Status & Repository Checks

All primary endpoints were fetched once with a plain `GET` (`User-Agent: V3R1T4S-panel-novelty`) and succeeded cleanly with HTTP `200` (expected non-existent ARCH-COMP2027 repo checks returned HTTP `404`).

| Resource | URL | UTC Fetch Time | HTTP | SHA-256 | Observed Value |
|---|---|---|---|---|---|
| ARCH-COMP26 AINNCS landing page | https://easychair.org/publications/paper/GsKW | `2026-12-10T02:50:21Z` | `200` | `6c42855dd27c0af6fc18b58a44428c8208bf7747ca6a63c068256786600b1382` | Sasaki et al., Published July 3, 2026, EPiC Vol. 110, pp. 85–130, DOI `10.29007/637n` |
| ARCH-COMP26 AINNCS report PDF | https://easychair.org/publications/paper/GsKW/download | `2026-12-10T02:51:09Z` | `200` | `964326d7d418eeb9ecc258c655f358e1764fdb08fdc1d97e0a12432cc3c7fb3e` | Docking unsolved (CORA `?`, JuliaReach `?`, CROWN-Reach/immrax omitted; Section 5, p. 124) |
| Benchmark repo `main` commit | https://api.github.com/repos/Kiguli/ARCH-COMP2026/commits/main | `2026-12-10T02:51:14Z` | `200` | `8bbfa1885f63796f0b123a8691581c649c463ece777bf9311784d67a4edfbbc2` | `d55dcc39f6496720adbf8ffdb7ff8c6e04bb8f26` (`2026-03-26T10:35:42Z`) |
| Benchmark repo releases | https://api.github.com/repos/Kiguli/ARCH-COMP2026/releases | `2026-12-10T02:51:19Z` | `200` | `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945` | `[]` (no releases or release assets) |
| Benchmark repo branches | https://api.github.com/repos/Kiguli/ARCH-COMP2026/branches | `2026-12-10T02:53:09Z` | `200` | `b80e5e9f4d3ddf82ca81c604ac7c17030cbcc844680eb4cc8c7ab88433b3982a` | Sole branch `main` at `d55dcc39f6496720adbf8ffdb7ff8c6e04bb8f26` |
| Benchmark repo tags | https://api.github.com/repos/Kiguli/ARCH-COMP2026/tags | `2026-12-10T02:54:01Z` | `200` | `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945` | `[]` (no tags) |
| `verivital` mirror/fork check | https://api.github.com/repos/verivital/ARCH-COMP2026 | `2026-12-10T03:02:17Z` | `200` | `5065d657da6107c3a0dce6fa71e643dd72c369b4767b96f10297c45a37a91e81` | Fork of `Kiguli/ARCH-COMP2026`, identical `pushed_at: 2026-03-26T10:35:42Z` |
| GitHub search `ARCH-COMP2027` | https://api.github.com/search/repositories?q=ARCH-COMP2027 | `2026-12-10T02:51:25Z` | `200` | `4af480b8ee5b87b369a76c49bd22c9a783908272ebffbe97898f8ab0f0772a5f` | `total_count: 0` |
| Direct repo `Kiguli/ARCH-COMP2027` | https://api.github.com/repos/Kiguli/ARCH-COMP2027 | `2026-12-10T03:02:28Z` | `404` | `4f50e254a719a6b1b06b529bdaa08980e4acf0878aad0090cba7771f6ebdf0b9` | Not Found |
| Direct repo `verivital/ARCH-COMP2027` | https://api.github.com/repos/verivital/ARCH-COMP2027 | `2026-12-10T03:02:24Z` | `404` | `4f50e254a719a6b1b06b529bdaa08980e4acf0878aad0090cba7771f6ebdf0b9` | Not Found |

All primary hashes match `claim/status_record.md` byte-for-byte.

### Quoted Evidence from the Primary Status Report (ARCH-COMP26 AINNCS)

From `https://easychair.org/publications/paper/GsKW` (fetched `2026-12-10T02:50:21Z`):
> "ARCH-COMP26 Category Report: Artificial Intelligence and Neural Network Control Systems (AINNCS) for Continuous and Hybrid Systems Plants ... 46 pages • Published: July 3, 2026 ... Samuel Sasaki, Ben Wooding, Taylor T. Johnson, Matthias Althoff, Luis Benet, Samuel Coogan, Marcelo Forets, Akash Harapanahalli, Lukas Koller, Tobias Ladner, Christian Schilling, Huan Zhang and Xiangru Zhong ... In this edition of the AINNCS category at ARCH-COMP, four tools have been applied to solve 12 benchmarks, which are CORA, CROWN-Reach, immrax, and JuliaReach."

From `https://easychair.org/publications/paper/GsKW/download` (fetched `2026-12-10T02:51:09Z`):
- **Benchmark specification (Section 3.10, p. 98):** Linear Clohessy-Wiltshire dynamics (13) with $m = 12\text{ kg}$, $n = 0.001027\text{ rad/s}$, 2-hidden-layer 256-neuron `tanh` MLP + linear output, 1 s sampling period, safety property (14) $(\dot{s}_x^2 + \dot{s}_y^2)^{1/2} \le 0.2 + 2n(s_x^2 + s_y^2)^{1/2}$ for $40\text{ s}$ on $s_x, s_y \in [70, 106]$ and $\dot{s}_x, \dot{s}_y \in [-0.28, 0.28]$.
- **CORA (Table 1, p. 101; Section 4.1.10, p. 106):** Result `?` (`95.038 s`): *"The spacecraft docking benchmark appeared difficult to verify for our approach. While the simulations seem to be stable, the reachable set explodes over time and thus we are unable to verify the benchmark."*
- **CROWN-Reach (Table 2, p. 108):** Docking omitted (no result).
- **immrax (Table 3, p. 114):** Docking omitted (no result; additionally runs continuous feedback rather than 1 s ZOH).
- **JuliaReach (Table 4, p. 117; Section 4.4.10, p. 121):** Result `?` (`7.489 s`): *"Although simulations indicate that the controller is correct, the precision of JuliaReach is not high enough to prove it. Correctness can be proven for a smaller initial set $[70, 106]^2 \times [-0.14, 0.14]^2$."*
- **Category Status (Section 5, p. 124):** *"Another challenging benchmark is the docking spacecraft, which is due to the nonlinear specification, one of a kind in this competition. While the plant dynamics and controller are on the 'simpler' side, the nonlinear safety specification causes the benchmark to remain unsolved one more year."* (Minor note: `claim/status_record.md` cites p. 123 for this quote; Section 5 begins on printed p. 123 and this exact sentence appears on printed p. 124.)
- **Canonical benchmark repository (Section 6, p. 124):** `https://github.com/Kiguli/ARCH-COMP2026`.

### ARCH-COMP27 Status

Live web search confirms that ARCH-COMP 2027 (AINNCS) is scheduled for **March–June 2027** (expression of interest March 10, 2027; preliminary results March 24, 2027; draft reports May 26, 2027; workshop June 2, 2027). No ARCH-COMP27 AINNCS report or GitHub repository exists as of `2026-12-10`.

## 2. V3R1T4S Repository & Pull-Request Check

- **`repo/TROPHY_CASE.md`**: Inspected all 53 rows across 7 families (degree-diameter graphs, constant-weight codes, Lehmer totient bound, fast matrix multiplication, cipher commitments, VNN-COMP 2026, RobustBench CIFAR-100). Zero entries for ARCH-COMP or 2D Spacecraft Docking.
- **`repo/known-knowns/`**: Inspected all 28 subdirectories. Zero directories for ARCH-COMP or Spacecraft Docking.
- **Open and closed PRs on `elder-plinius/V3R1T4S`** (all HTTP `200`):
  - `https://api.github.com/search/issues?q=repo:elder-plinius/V3R1T4S+is:pr+docking` (`2026-12-10T02:51:30Z`, sha256 `c9938edecb99d754b2d039ac9eec320a94c769b6a6417921e2dcbef9e2fe01a0`): `total_count: 0`.
  - `https://api.github.com/search/issues?q=repo:elder-plinius/V3R1T4S+is:pr+arch-comp` (`2026-12-10T02:51:35Z`, sha256 `794bd8e351792118217a2435f088ca10160360ba2c53145e890ebf5ec3b0998f`): `total_count: 1`, which is closed PR `#878` (`gilbreath-conjecture-verification-beyond-1-5e15`), unrelated to ARCH-COMP Docking.
  - `https://api.github.com/search/issues?q=repo:elder-plinius/V3R1T4S+is:pr+spacecraft` (`2026-12-10T02:54:38Z`): `total_count: 0`.
  - `https://api.github.com/search/issues?q=repo:elder-plinius/V3R1T4S+is:pr+ainncs` (`2026-12-10T02:54:43Z`): `total_count: 0`.
  - `https://api.github.com/repos/elder-plinius/V3R1T4S/pulls?state=all&per_page=100` (`2026-12-10T02:53:03Z`): zero matches across the 100 most recent open and closed PRs for `docking`, `spacecraft`, `arch-comp`, `ainncs`, `clohessy`, or `juliareach`.

## 3. 24-Month Literature & Code Search (2024–2026)

Searches were executed across live web search, arXiv API (`export.arxiv.org`), OpenAlex (`api.openalex.org`, spanning IEEE, ACM, Springer, CAV, HSCC, ARCH, arXiv, and Zenodo for 2024–2026), Zenodo (`zenodo.org/api/records`), and GitHub (`api.github.com/search/repositories`). Primary PDFs of all potentially overlapping 2024–2026 papers were retrieved and inspected directly.

### Comparison Against Published Objects for This Cell and Neighboring Cells

| Prior Work / Tool | Source / Date | Controller & Plant | Initial Set Covered | Time Model & Soundness | Outcome vs. Claimed Full-$X_0$ Certificate |
|---|---|---|---|---|---|
| **JuliaReach** | ARCH-COMP24–26 (Sasaki et al., Jul 2026, Sec. 4.4.10) | Unmodified `model.onnx`, CWH, 1 s ZOH | $[70, 106]^2 \times [-0.14, 0.14]^2$ (**25%** of velocity area / 4D volume) | Validated continuous-time Taylor models | Reports `?` on full $X_0$; covers only inner 25% velocity box where $\|\dot{s}(0)\|_2 \le 0.198 < 0.2$ |
| **CORA** | ARCH-COMP24–26 (Jul 2026, Sec. 4.1.10) | Unmodified `model.onnx`, CWH, 1 s ZOH | Full $X_0$ attempted | Validated continuous-time polynomial zonotopes | `?` (`95.038 s`); reachable set explodes |
| **CROWN-Reach** | ARCH-COMP25–26 (Jul 2026, Table 2) & CLIPPER Table 1 | Unmodified `model.onnx` | Full $X_0$ | Continuous (ARCH) / Euler (CLIPPER) | No result in ARCH-COMP26; `×` in CLIPPER Table 1 |
| **immrax** | ARCH-COMP25–26 (Jul 2026, Table 3) & CLIPPER Table 1 | Unmodified `model.onnx` (continuous feedback in ARCH) | Full $X_0$ | Continuous feedback / Euler | No result in ARCH-COMP26; `×` in CLIPPER Table 1 |
| **GoTube v2.0** | ARCH-COMP23–24 | Unmodified `model.onnx` | Half-radius initial set only | Statistical (90% confidence, $\gamma = 0.1$) | Neither sound nor full $X_0$ |
| **POLAR** | ARCH-COMP22; Table III of `arXiv:2307.14938` | Unmodified `model.onnx`, 1 s ZOH | 4 tiny corner sub-boxes (`[102,106]^2` / `[70,74]^2` × `[-0.28,-0.24]^2` / `[0.24,0.28]^2`, **0.0252%** of $X_0$ volume) | Taylor-model reachability | Partial corner sub-boxes only |
| **ReachMM** (Jafarpour, Harapanahalli, Coogan) | `arXiv:2307.14938` / IEEE TAC 69(12), Dec 2024 | Unmodified `model.onnx`, 1 s ZOH | Same 4 corner sub-boxes (**0.0252%** of $X_0$ volume) | Non-validated Euler integration ($\Delta t = 0.1\text{ s}$) | Partial sub-boxes only + non-validated integration |
| **Mandal et al.** (Lyapunov Barrier Certificates) | `arXiv:2405.14058v2`, Aug 2024 / FMCAD 2024 | **Modified** newly trained `2x20 ReLU` controller (explicitly replaces `2x256 tanh`) | Reach-avoid setting | SMT/Lyapunov barrier | Different controller; does not verify unmodified `model.onnx` |
| **CLIPPER** (Akinwande, Kochenderfer, Barrett) | `arXiv:2609.16298v1`, Sep 14, 2026 (Table 1) | Unmodified `model.onnx`, forward Euler ($\delta = 1, T = 40$) | Full $X_0$ attempted | Discrete-time Euler BaB + LiRPA | **All 6 tools fail/unsupported**: CLIPPER `×`, OvertPoly `U`, OVERTVerify `U`, immrax `×`, CROWN-Reach `×`, CORA `×` |
| **FaBRIC** (Akinwande et al.) | `arXiv:2603.08964`, Mar 2026 | TORA, Unicycle, Attitude Control | Docking not evaluated | Discrete-time backward/forward reachability | Does not solve Docking |
| **Wang, Seiler, Dullerud, Hu** | `arXiv:2609.22576v1`, Sep 18, 2026 (Sec. V.B) | **New** LQR + supervised-trained `4-256-256-2 tanh` residual NN on CWH | Global incremental $\ell_2$-gain | Discrete-time SDP/IQC | Different controller and different property (incremental $\ell_2$-gain, not property (14)) |
| **Xie & Alanwar** (Chebyshev Polynomial Zonotopes) | `arXiv:2611.23246v1`, Sep/Nov 2026 | TORA, ACC, ReachNN B1, synthetic ODEs | Docking not evaluated | Validated Chebyshev PZ | Does not evaluate or solve Docking |
| **Biertümpfel, Hu, Seiler** (Two-Copy LFT) | `arXiv:2610.22692v1`, Oct 15, 2026 | Single Pendulum only | Docking not evaluated | SDP Lipschitz bound | Does not evaluate Docking |
| **Fit-LRP** (Yarbrough et al.) | `arXiv:2611.16003v1`, Nov 11, 2026 | ARCH-COMP hybrid **SPRE** LQR controller (Chan & Mitra 2017) | Non-convex octagonal guard | Polytope linear relaxation | Distinct benchmark (hybrid SPRE with LQR, not AINNCS Docking `model.onnx`) |
| **ReachECO** (Kresse et al.) | `arXiv:2611.20781v2`, Dec 3, 2026 (Table 3, App. A.1) | **New** PPO-trained Differentiable Weightless Controllers (DWC / LUT6) | Competition `tanh` marked **`×` (unverified)** in Table 3 | Discrete-time / LUT repair | Explicitly leaves ARCH-COMP `tanh` controller unverified; certifies only custom LUT6 policies |
| **NNV 3.0** / **Shen & Chou** (RSS 2026) / **POLAR-Express** / **Podium** (`zenodo.21225267`) | 2024–Nov 2026 | Other benchmarks / Frama-C convex GNC planner | None certifies full $X_0$ of ARCH-COMP Docking `model.onnx` | Various | No full-$X_0$ sound verification or falsification |

### Non-Triviality & Strict Dominance Assessment

1. **Not obtainable by trivial edits of any published object.** The claimed certificate (`claim/cert/manifest.json`, `1,739,318` unique 4D rational cells across 5 refinement tiers covering $X_0 = [70, 106]^2 \times [-0.28, 0.28]^2$ over continuous $t \in [0, 40]\text{ s}$) is constructed from scratch and is not seeded from any published certificate.
   - The largest published sound result, JuliaReach's $[70, 106]^2 \times [-0.14, 0.14]^2$, covers only $25\%$ of the velocity square (and $25\%$ of the 4D hypervolume of $X_0$). On that sub-box, every initial state satisfies $\|\dot{s}(0)\|_2 \le 0.14\sqrt{2} \approx 0.1980 < 0.2$, strictly beneath the position-independent safety floor $0.2$.
   - Extending to full $[-0.28, 0.28]^2$ quadruples the velocity area and introduces the critical outer annulus where $\|\dot{s}(0)\|_2$ reaches $0.28\sqrt{2} \approx 0.3960$ against the tightest ceiling $0.2 + 2(0.001027)\sqrt{70^2 + 70^2} \approx 0.4033$ at $(70, 70)$ (initial safety slack $\approx 0.0073$; worst-case global continuous-time bound reported in `claim/cert/manifest.json` is $-0.00193$). No restriction, deletion, symmetry, relabelling, propagation rule, or local numerical polish transforms JuliaReach's inner sub-box proof or POLAR/ReachMM's 4 corner sub-boxes ($0.0252\%$ of $X_0$ volume) into a full-$X_0$ continuous-time proof.
2. **Strictly beats everything known (not a tie).** Every ARCH-COMP24–26 AINNCS participant reports `?` or no result on full $X_0$, and the newest September–December 2026 neural-feedback verification papers (`arXiv:2609.16298` CLIPPER, `arXiv:2611.20781v2` ReachECO) independently confirm that the unmodified ARCH-COMP `tanh` Docking controller remains unverified (`×`) on full $X_0$. Settling the full benchmark under criterion `(V-b)` strictly dominates both all published partial results and both bank partial wins (`p1` and `p2`).

## 4. Final Determination

- All required live status fetches returned HTTP `200` cleanly without retries on error codes or blocks.
- No ARCH-COMP27 AINNCS report or repository exists.
- No entry or PR exists in V3R1T4S (`repo/TROPHY_CASE.md`, `repo/known-knowns/`, or `elder-plinius/V3R1T4S` pull requests).
- No prior published sound verification or falsification of the unmodified ARCH-COMP AINNCS 2D Spacecraft Docking benchmark on full $X_0 = [70, 106]^2 \times [-0.28, 0.28]^2$ exists in 2024–2026 literature or code.
- Subject to the VERIFIER and AUDITOR panelists confirming certificate soundness, novelty is independently confirmed.

pass: true
