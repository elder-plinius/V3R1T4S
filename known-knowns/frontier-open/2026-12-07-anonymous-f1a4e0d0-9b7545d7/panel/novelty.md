# Novelty Review: Certified Upper Bound |beta| <= 1/5 for Class K Warp Shells

context: subagent (fresh context, saw only claim/ and public sources)
injection_suspected: none

## 1. Primary Source Status Check (Honest Single Fetch)

Fetched once with `curl -sS -L -A "V3R1T4S-research/1.0"` (no retries, no browser User-Agent, no cookies or proxies):

- **URL:** `https://arxiv.org/abs/2405.02709`
- **HTTP status:** `200` (`HTTP/2 200`; `last-modified: Mon, 24 Aug 2026 20:51:39 GMT`)
- **UTC fetch time:** `2026-12-06T23:59:09Z` (HTTP `Date: Sun, 06 Dec 2026 23:59:09 GMT`; local `date -u` immediately following: `2026-12-06T23:59:15Z`)
- **SHA-256:** `23a0212683e0dd4ec90e0ac58eff35a449d169a04220bf4a33d0578471a45773` (41,949 bytes; matches `SCOUT_RECORD.md` byte-for-byte)
- **Current version & status:** Still `[v1] Sat, 4 May 2024 16:44:49 UTC` (*Constant Velocity Physical Warp Drive Solution*, Jared Fuchs et al., `Class. Quantum Grav. 41 (2024) 095013`, DOI `10.1088/1361-6382/ad26aa`).
- **Problem statement verification:** Verbatim quotes in `CLAIM.md` (Sec. 3.1 parameters `R1 = 10 m, R2 = 20 m, M = 4.49 × 10^27 kg (2.365 Jupiter masses)`, Sec. 4.1 flat interior and smooth shift transition, and Sec. 5.2 `"there is an upper limit to the magnitude of the shift vector that keeps the warp drive physical before the momentum flux exceeds energy density. This upper limit is a future direction of work."`) match `source/fuchs.txt` verbatim.

## 2. V3R1T4S Repository and Pull Request Audit

- **`TROPHY_CASE.md` and `known-knowns/`:** Audited all 53 rows of `TROPHY_CASE.md` and all 27 family directories under `known-knowns/` (including grep for `warp`, `fuchs`, `2405.02709`). Zero warp-shell or Fuchs entries exist.
- **`elder-plinius/V3R1T4S` pull requests (open and closed):** Queried GitHub API (`pulls?state=all&sort=updated&per_page=100`, latest PR `#1362` updated `2026-12-06T22:17:58Z`, plus targeted PR searches for `warp`, `fuchs`, `shell`, `relativity`, `shift`, and `frontier-open`). Zero warp-shell or Fuchs-class upper-bound PRs exist. The only warp-related PR is `#1247` (open, `2026-11-25`), which concerns White's 2011 tabletop warp interferometer energy self-consistency, unrelated to Class K shells.

## 3. Independent Literature & Code Search (2024 through Dec 2026)

### 3.1 arXiv, OpenAlex Citations, and Journal Literature
Queried the arXiv API (top 60 recent `"warp shell"` / `"warp drive"` submissions and targeted `"warp shells"` / `"2405.02709"` / `"Fuchs"` queries), INSPIRE-HEP, OpenAlex (all 25 works citing `10.1088/1361-6382/ad26aa` through `2026-12-06`), and web indices (arXiv, Zenodo, Figshare, OSF, Preprints.org):

- **Barzegar, Buchert, Vigneron (`arXiv:2602.16495v1`, Feb 2026):** Independently downloaded and audited the full PDF (`4,080` text lines). All no-go theorems (Theorems IV.16, IV.17, IV.19, IV.20, IV.31–IV.34, Corollary IV.37) apply to R-Warp models (flat spatial slices, unit lapse, vanishing ADM mass) or shear-free/flat-slice classes, not to Fuchs et al.'s curved-slice, non-unit-lapse, positive-ADM-mass shells (Class K). Their critiques of Fuchs et al. concern Synge's G-method, lack of an explicit matter equation of state, and coordinate-shift interpretation (explicitly disclosed in `CLAIM.md`), not an upper bound on `|beta|`.
- **An T. Le (`arXiv:2602.18023v6`, Feb–Nov 2026, CQG `10.1088/1361-6382/aeb25a`; `arXiv:2605.25417v3`, May 2026, v1 titled *On the boundary cost of source-consistent warp shells*, revised to *Relativistic elastic shells: material support and cavity geometry*; `arXiv:2606.22531v4`, Jun 2026, *Radiative steering of warp shells*):** Formulates S-lemma LMI observer-robust energy-condition checks for prescribed metrics (`warpax`), elastic-shell cavity moments and boundary-smoothing costs, and Kinnersley photon-rocket steering fuel bounds (`m_f/m_i = e^{-3L}`). None establishes a universal nonlinear upper bound on `|beta|` for Class K.
- **Bolívar, Abellán, Vasilev (`arXiv:2608.15000v1`, Aug 2026; `arXiv:2609.36211v1`, Sep 2026):** Static zero-shift hollow cores (`beta = 0`) and sharp minimum Eulerian negative energy in flat-slice unit-lapse Natário warp drives. Neither bounds `|beta|` for Class K.
- **Idrissov (`arXiv:2610.17629v1`, Oct 2026):** Radial stability radius for a zero-shift Minkowski–Schwarzschild thin shell.
- **Other 2024–2026 arXiv papers** (Rodal `2512.18008v1`, Buchert & Frackowiak `2605.03653v1`, Fell & Loeb `2608.10800v1`, Celmaster & Rubin `2511.18251v1`, Garattini & Zatrimaylov `2408.04495v4` / `2502.13153v4`, Lentz & Felton `2405.19381v1`): None addresses a nonlinear universal upper bound on `|beta|` for Fuchs-class shells.

### 3.2 Figshare (F. Procaccia Nov 2026 Series — Full PDFs Independently Audited)
Queried Figshare API for `"warp shell"` and `"Procaccia"` and downloaded all four main PDFs directly:

- **`10.6084/m9.figshare.34866444.v9` (`2026-11-13`):** 14-parameter numerical shift optimization on a fixed zero-radial-pressure shell at higher compactness (`2M/R2 = 0.611`), achieving `beta = 0.1363`. Explicitly states `"no upper bound on beta_* is established"` and `"No upper bound on the class optimum is established."`
- **`10.6084/m9.figshare.34895781.v2` (`2026-11-03`, companion code `34895667.v3` `2026-11-15`):** Interval-arithmetic continuum certificate proving that a single fixed optimized geometry satisfies NEC/WEC/SEC/DEC on `[0, 0.1363]` and fails at `0.1364`. Explicitly states `"other designs of the class of [1] may do better, and no upper bound on the class optimum follows."`
- **`10.6084/m9.figshare.34922613.v4` (`2026-11-16`):** Density-matched shift profiles (`0.0896`, `0.0953` at `2M/R2 ~ 0.61`). Explicitly states `"They establish best verified designs, not upper bounds on the family."`
- **`10.6084/m9.figshare.34787670.v9` (`2026-11-15`):** S-lemma LMI and weak-duality distance bounds on fixed prescribed backgrounds; for Fuchs et al.'s rebuilt shell certifies pass at `0.02` and failure at `0.0304`. Proves no class upper bound over varying `(E, m, S)`.
- **`10.6084/m9.figshare.34918845.v3` (`2026-11-14`):** Semiclassical corrections on a fixed background; no shift upper bound.

### 3.3 Zenodo Records (Independently Fetched; Cirielli PDF Audited)
Queried Zenodo API for `"warp shell"` / `"warp shells"` and directly retrieved records `22942194`, `23459759`, `23609289`, `23414760`, `21853092`, `21473287`, and `24657124`:

- **D. Cirielli (`10.5281/zenodo.22942194`, `2026-09-24`):** Independently downloaded and read Section 6.6 of `warp_fluid_geometry.pdf`. Derives a **first-order (linearized weak-field), pressureless, spherical-density** LP mass floor `M = (V/2) int max(r|h'|, 2|h|) dr` (with numerical minimum `57.1` on `10–20 m`). Explicitly warns: `"Two assumptions limit the floor: the density is spherical and the shell carries no pressure. A density that follows |J| in latitude, or anisotropic pressures that relax the requirement rho >= 2|J| towards rho >= |J|, could lower it further; neither has been verified."` Because it is weak-field linearized (invalid at compactness `2M/R2 = 1/3`) and assumes zero pressure (whereas Class K makes no pressure, isotropy, or equation-of-state assumptions and does not assume DEC), it does not prove a nonlinear universal upper bound on `|beta|` for Class K.
- **O. Ashurst (`10.5281/zenodo.23459759`, `2026-10-18`; `10.5281/zenodo.23609289`, `2026-10-24`):** Interval-certified lighter `beta = 0.02` shell (`M/R2 = 0.0346`) and switch-on ramp duration certificate/box-refutation (`T = 21.75` vs `20.000717`) at fixed `beta = 0.02`. No universal upper bound on `|beta|`.
- **B. Sheppard (`10.5281/zenodo.23414760`, `2026-10-16` / `github.com/bshepp/alcubierre`):** Slice-scoped numerical mass floors for specific constant-density and two-body Fuchs parameterizations (`2.5754e27` / `2.2366e27` kg) and a perturbative thin-shell DEC scaling law `Delta_min/R = kappa * beta/C` (leading-order analytic `kappa = 3/4`; empirical `kappa = 4.65 +/- 0.57` on parameterized sweeps). Explicitly documented in `TRUST_AUDIT.md` as slice-scoped exploration, not a nonlinear universal bound over arbitrary `(E, m, S)` in Class K.
- **Y. Maeda (`21853092`, `2026-08-08`), A. Topbas (`21473287`, `2026-07-21`), A. Ursachi (`24657124`, `2026-11-29`):** Radiative flight profiles, acceleration-phase linearity theorem, and two-mode Floquet stability toy model; none bounds constant-velocity `|beta|`.

### 3.4 GitHub Repositories, Releases, Release Assets, and Recent Commits
Audited repositories, release tags/assets, and commits through `2026-12-06`:

- **`NerdsWithAttitudes/WarpFactory`:** 0 releases; latest commit `2024-05-23` (open PRs #8–#10 from Dec 2024 are utility upgrades). No upper bound.
- **`anindex/warpax`:** 10 releases up to `v1.6.1` (`2026-11-08`, release assets `warpax-1.6.1-py3-none-any.whl` and `warpax-1.6.1.tar.gz`, latest commit `2026-11-07`). Audited `README.md` and `CHANGELOG.md`: observer-robust JAX verifier for prescribed metrics; no universal `|beta|` upper bound.
- **`bshepp/alcubierre`:** Releases `v0.1.0` (`2026-04-22`), `v0.2.0` (`2026-07-13`), `v0.3.0` (`2026-10-16`, 0 binary assets; latest commit `2026-10-17`). Audited release notes, `README.md`, and `TRUST_AUDIT.md`: no nonlinear universal upper bound for Class K.
- **`cnog2023/warp-shell-check`:** 0 releases; latest commit `2026-10-30`. Independent MATLAB/JAX reproduction of Fuchs et al. (2024); no upper bound.
- **`dappalumbo91/fsot-warp-shell`:** 0 releases; latest commit `2026-11-10`. Numerical WarpFactory parameter scans (`0.06c` clean / `0.10c` fails at compactness `1/3`, `0.10c` clean at compactness `1/2`); no universal upper bound.
- **`IJai-code/warp-shell-minmass`** (0 releases; pushed `2026-11-08`; found by independent GitHub search): Constructs lighter isotropic-coordinate shells at `beta = 0.02` (`1.02e27 kg`) and `beta = 0.06` (`4.00e27 kg`) and computes a **weak-field linearized, discretised numerical LP floor** under Eulerian DEC (`M >= 2.72e26 kg` at `beta = 0.02`, corresponding linearly to `beta <= 0.33` at `M = 4.49e27 kg`). Its `README.md` explicitly notes `"This is a numerical leading-order bound, not a formal proof"` and `"neglects corrections of order M/R ... and beta^2"`. It is neither a nonlinear proof nor stronger than `0.199641`, and its `docs/FORMAL_VERIFICATION.md` contains conceptual pseudocode only.

## 4. Comparison Against Published Bounds, Trivial Edits, and Credits

- **Comparison with known results for this cell and neighboring cells:** For Class K (`R1 = 10`, `R2 = 20`, `M = 10/3`, full nonlinear GR, arbitrary `C^1`/AC profiles `(E, m, S)` satisfying NEC + WEC + SEC with no pressure, isotropy, monotonicity, or EOS assumptions), the previously published literature contains only **existence/lower-bound constructions** (`0.02` in Fuchs et al. 2024; `0.0304` on their rebuilt profile in Procaccia `34787670`; `0.06` numerical scan in `fsot-warp-shell`/`warp-shell-minmass`; `9/100` in the positive control `control_object_9_100.json`; and `0.1363` at higher compactness `2M/R2 = 0.611` in Procaccia `34895781`) together with weak-field linearized/pressureless or slice-scoped numerical floors (Cirielli `22942194`, Sheppard `23414760`, `IJai-code/warp-shell-minmass`). No finite universal nonlinear upper bound on `|beta|` for Class K was previously known — even causal/asymptotic arguments such as global hyperbolicity (`g^{tt} < 0` for all real `beta`) or Olum's asymptotic superluminality theorem fail to yield a finite bound because the positive-mass Schwarzschild exterior imposes a `4M ln L` axial Shapiro delay versus `2M ln L` for exterior detour rays.
- **Trivial-edit / seeding check:** The claimed bound `|beta| <= 0.199641` (strictly below `1/5`, with redshift floor `E(R1)^2` above `32/100`) is a fresh analytic + interval-arithmetic proof (`PROOF.md`, `checker/bound.py`) that strictly beats the prior state of knowledge (no finite nonlinear universal upper bound) and cannot be obtained by deletion, restriction, propagation, relabelling, symmetry, or local numerical polish of any published bound or object.
- **Crediting check:** `CLAIM.md` accurately credits Fuchs et al. (2024), Procaccia's four Nov 2026 Figshare works (`34866444.v9`, `34895781.v2` / `34895667.v3`, `34922613.v4`, `34787670.v9`), Cirielli (`22942194`), Ashurst (`23459759`, `23609289`), Sheppard (`23414760` / `bshepp/alcubierre`), `cnog2023/warp-shell-check`, `dappalumbo91/fsot-warp-shell`, and the `control_object_9_100.json` positive control. (Non-blocking note: for completeness in any future publication, `anindex/warpax` / `arXiv:2602.18023`, `arXiv:2602.16495`, and `IJai-code/warp-shell-minmass` could also be listed in the bibliography, though none seeds or competes with the claimed nonlinear universal upper bound.)

## 5. Verdict

The primary source was honestly fetched and confirmed open at v1, an independent 24-month audit across arXiv, OpenAlex citations, Figshare, Zenodo, GitHub repositories/releases/commits, `TROPHY_CASE.md`, `known-knowns/`, and V3R1T4S pull requests found no published nonlinear universal upper bound on `|beta|` for Class K (nor any trivial-edit path from published objects), and all key prior art is properly credited in `CLAIM.md`.

pass: true
