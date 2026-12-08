# Primary Source Snapshot (`the-record-we-beat`)

- **Target:** `frontier-open` / `fuchs2024-warp-shell-shift-limit`
- **Primary source URL:** `https://arxiv.org/abs/2405.02709`
- **Panel NOVELTY fetch time (UTC):** `2026-12-06T23:59:09Z`
- **Run scout fetch time (UTC):** `2026-12-06T22:44:57Z`
- **HTTP status:** `200` (`HTTP/2 200`; `last-modified: Mon, 24 Aug 2026 20:51:39 GMT`)
- **Page SHA-256 (`arxiv.org/abs/2405.02709`):** `23a0212683e0dd4ec90e0ac58eff35a449d169a04220bf4a33d0578471a45773`
- **PDF URL:** `https://arxiv.org/pdf/2405.02709` (`2026-12-06T22:44:57Z`, HTTP `200`, SHA-256 `18aee07f990bd5b2dba642437a9677b0a67e5de5ad2be8db70ffbe359a6d2f05`)
- **Version status:** `[v1] Sat, 4 May 2024 16:44:49 UTC`, published in *Class. Quantum Grav.* 41 (2024) 095013 (`doi:10.1088/1361-6382/ad26aa`).

## Extracted problem statement and comparison cell
- **Sec. 3.1:** "For a shell with parameters: R1 = 10 m, R2 = 20 m, M = 4.49 × 1027 kg (2.365 Jupiter masses)12"
- **Sec. 4.1:** "(i) The interior region should remain flat, meaning all spatial derivatives of the metric are zero (∂i gµν = 0). Such a choice ensures that the passengers will be in a vacuum and experience no tidal forces. (ii) The transition region of the shift vector must occur between R1 and R2 and smoothly connect with the exterior solution at R2 where βi = 0."
- **Sec. 5.2:** "Increasing the shift vector will continue to add more momentum flux to the stress-energy tensor, so there is an upper limit to the magnitude of the shift vector that keeps the warp drive physical before the momentum flux exceeds energy density. This upper limit is a future direction of work."

## Prior state of knowledge (audited through 2026-12-06)
- **Prior universal nonlinear upper bound on `|beta|` for Class K (`R1 = 10` m, `R2 = 20` m, `M = 10/3` m):** none published (infinite/unbounded by kinematics, Lorentzian signature, or absence of horizons alone).
- **Published constructions / lower bounds / linearized estimates:**
  - Fuchs et al. (2024): `beta = 0.02` feasible numerical shell (`0.0304` on their rebuilt smoothed shell).
  - F. Procaccia (Nov 2026, Figshare `10.6084/m9.figshare.34866444.v9`, `34895781.v2`, `34922613.v4`, `34787670.v9`): certified single shell up to `beta = 0.1363` at higher compactness `2M/R2 = 0.611`; explicitly notes `"No upper bound on the class optimum is established."`
  - D. Cirielli (Zenodo `10.5281/zenodo.22942194`, 2026-09-24): weak-field linearized, pressureless, spherical-density LP floor only (explicitly notes assumptions unverified).
  - O. Ashurst (Zenodo `10.5281/zenodo.23459759`, `23609289`, Oct 2026): certified lighter `beta = 0.02` shell (`M/R2 = 0.0346`) and switch-on ramp; no upper bound on `|beta|`.
  - B. Sheppard (Zenodo `10.5281/zenodo.23414760`, `github.com/bshepp/alcubierre`, Oct 2026): slice-scoped numerical sweeps and perturbative thin-shell DEC scaling; no nonlinear universal bound.
  - `IJai-code/warp-shell-minmass` (GitHub, Nov 2026): weak-field linearized leading-order numerical LP floor only (`beta <= 0.33` at `M = 4.49e27 kg`, explicitly not a formal proof).
  - This lab's Run 57 (`2026-11-30`): proved feasible Class K shell at `beta = 9/100` (`object/control_object_9_100.json`).
- **This result:** certified nonlinear universal upper bound `|beta| <= 0.199641 < 1/5` and inner redshift floor `E(R1)^2 > 32/100` for every member of Class K satisfying NEC, WEC, and SEC jointly.
