# How We Found It (`contributor text, unverified`)

> *Note: This section is contributor text, unverified by the automated check runner. All verified claims rest solely on `object/` and `verify-it-yourself/run_checks.sh`.*

## 1. Diagnosing Why All 1,040 Challenge Detectors Stalled on Chargino-Neutralino Production (`chaneut_cha300_neut100` and `chaneut_cha400_neut200`)
In the Dark Machines Unsupervised Challenge (Aarrestad et al., SciPost Phys. 12, 043, 2022), all 1,040 submitted detectors stalled at $\text{TI} \le 1.10$ on `chaneut_cha300_neut100` and $\text{TI} \le 1.00$ on `chaneut_cha400_neut200` in Channel `2a` ($\ge 3$ leptons, $E_T^{\text{miss}} > 50\text{ GeV}$).

In $pp \to \tilde{\chi}_1^\pm \tilde{\chi}_2^0 \to W^\pm Z \tilde{\chi}_1^0 \tilde{\chi}_1^0$, the $Z \to \ell^+\ell^-$ pair sits near the Standard Model $Z$-boson mass peak ($M_{\ell\ell} \approx M_Z = 91.1876\text{ GeV}$), resembling SM $WZ$ diboson background in raw four-vector space. The BSM excess concentrates in upper-tail relativistic endpoint observables:
1. Transverse mass $M_T(\ell_W, E_T^{\text{miss}})$ of the third lepton above the SM Jacobian endpoint $M_W = 80.379\text{ GeV}$ (`mt_lw_wz`),
2. Stransverse masses $M_{T2}(Z, \ell_W; \vec{p}_T^{\text{miss}})$ (`mt2_z_lw`) and $M_{T2}(\ell_1, \ell_2; \vec{p}_T^{\text{miss}})$ (`mt2_ll12`), and
3. Missing-energy significance $E_T^{\text{miss}} / \sqrt{L_T}$ (`met_lt_sig`) and $E_T^{\text{miss}} / \sqrt{H_T}$ (`met_had_sig`).

## 2. 27-Invariant Upper-Tail Log-Survival POT & Floor-Qualified Separation
A deterministic C featurizer (`how-we-built-it/dm_featurize.c`) maps variable-length LHC object lists onto 27 Lorentz-invariant, stransverse ($M_{T2}$), contransverse ($M_{CT}$), and missing-energy significance observables.

On odd-`event_ID` SM background events per channel, we apply a one-sided Peaks-Over-Threshold (POT) log-survival transformation:
$$u_j(x) = \max\bigl(0, -\ln(2(1 - \hat{F}_{j,\text{bg}}(x_j)))\bigr)$$
with linear tail extrapolation above the $99.9\%$ empirical background quantile, de-weighted by squared positive correlation crowding $w_j \propto (\sum_k \max(0, R_{jk})^2)^{-1}$:
- **Floor-qualified `PotHull_Hybrid_Lp3`** ($L_1 + L_2 + L_3$): achieves `chaneut_cha300_neut100 TI = 1.4000` (`> 1.1000`), `chaneut_cha400_neut200 TI = 1.6000` (`> 1.0000`), and **`Min_TI = 1.0000 >= 0.9000`** across all 19 BSM signals (secondary floor-qualified `PotHull_L1_L2_Hull`: `1.2000 / 1.6000`, `Min_TI = 1.0000`).
- **Separate exploratory `PotStrataZ_Lp3`** (adding multiplicity-stratum $(n_j, n_b, n_\ell)$ Z-scores): lifts `cha300` / `cha400` to `1.6000 / 1.7000`, but drops to **`Min_TI = 0.6325`** on `pp23mt_50` (`< 0.9000`) and is **not** floor-qualified.

## 3. Post-Hoc Preregistration & Baseline Replay Disclosure
No original pre-run `PREREG.md` and no same-split baseline model replay (`kit/RUN.md` step 3c) were archived prior to the `2026-11-07` run; both omissions are disclosed explicitly in `how-we-built-it/PREREG.md` and `how-we-built-it/baseline/baseline_record.md` rather than backdated.
