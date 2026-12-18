# PREREG (frozen before any attack computation in this run)
Frozen: Sun Dec  6 22:50:19 UTC 2026

## Criterion (verbatim, charter family frontier-open; no partial wins enumerated)
"Is there any other well-posed open problem in energy, gravitation or propulsion physics whose answer a stranger's computer can check? Candidates are a record table, a conjecture with a published statement, a benchmark, or a certified bound." Shape: "whatever the instance's published definition says: record, existence, counterexample, bound or prediction."

Source question (arXiv:2405.02709v1, Sec. 5.2, data/fuchs.txt):
"Increasing the shift vector will continue to add more momentum flux to the stress-energy tensor, so there is an upper limit to the magnitude of the shift vector that keeps the warp drive physical before the momentum flux exceeds energy density. This upper limit is a future direction of work."

## Class K (self-contained definition)
Units G = c = 1, lengths in metres. Metric (Fuchs et al. Eqs. 16, 24-27, static g_01 = 0):
  ds^2 = -E(r)^2 dt^2 + dr^2 / h(r) + r^2 dOmega^2 - 2 beta S(r) dt dx,
where x = r cos(theta), E(r) > 0, h(r) = 1 - 2 m(r)/r > 0, beta is any real constant, R1 = 10, R2 = 20, M = 10/3 (2M/R2 = 1/3; matches the authors' W1_Warp_Shell.mlx input, M = 4.48864e27 kg, 0.030% below the paper's rounded 4.49e27 kg).
- Interior (r <= R1): flat Minkowski cavity (S = 1, E' = S' = 0, m = 0).
- Exterior (r >= R2): exact Schwarzschild of mass M, with time normalised at infinity (S = 0, m = M, E^2 = h = 1 - 2M/r).
- Regularity: E > 0 and S are C^1 with absolutely continuous derivatives (so E'', S'' exist a.e. and are integrable); m is absolutely continuous with h > 0 (so m' exists a.e. and may jump; no surface layers).
- No sign, monotonicity, pressure, isotropy, or equation-of-state assumption.
- Energy conditions: the NEC, WEC, SEC (and optionally DEC — if DEC is used in a proof, the claim must state so explicitly; if only NEC, WEC, SEC are used, the claim states that NEC, WEC and SEC jointly suffice, and therefore NEC, WEC, SEC and DEC jointly imply the bound) hold for almost every r in [R1, R2] at every angle used in the proof.

## Win criteria
C1 (win claim): a complete proof that every member of K has |beta| <= B, with B <= 1/4, where:
  (a) every curvature identity (I1)-(I6) and the Section 2 integrating-factor identity used in PROOF.md is proved by genuine SymPy symbolic differentiation (`sp.diff`) of the full metric tensor (with E(r), h(r), u(r) as symbolic functions of r, zero hand-typed metric derivatives, and zero float literals) reducing each identity and its null/timelike vector normalization to exact zero, AND agrees with a second, independently written Cartesian Einstein-tensor calculation (mpmath >= 40 digits, also differentiating the Cartesian metric via `sp.diff`) to < 1e-10 relative at >= 120 random points;
  (b) every analytic step is written out explicitly and labelled PROVED-HERE, with no SKETCH step, explicit null-vector normalisations for (I1), (I2), (I5), (I6), and every statement about what the checker computes matches the checker's code with zero undocumented skips;
  (c) the final bound B is certified by exact rational and Arb interval arithmetic (python-flint), not floats, using exact rational box edges V_j and H_j (no float rounding holes), zero skipped refinement cells, and identical 6-digit certified bin bounds at both 80-bit and 160-bit precision.

C2 (stronger grade, reported only if reached): the same complete proof achieving B <= 1/5 (0.20), or C3 achieving B <= 3/20 (0.15). If a stricter grade uses DEC in addition to NEC+WEC+SEC, it must say so explicitly.

If B > 1/4, or any step is unproved, or any control below fails: no win claim. Thresholds are not changed after results are computed.
The claim, if made, states "upper bound", never "the exact upper limit" or "maximum", and states that beta is the coordinate shift of this metric form (time normalised at infinity, not a gauge invariant).

## Controls
- Positive control: the proved 9/100 shell (`runs/2026-11-30-1906/claim/object/object.json`, sha256 `83d2ba8e95ed695deaad152a9a910070a77af5bca03202c2356a9ac650137c5f`) has |beta| = 9/100 < B AND passes a sampled verification (`controls.py`, tolerance -1e-7) of EVERY inequality listed in `PROOF.md` (mapped 1-to-1 in `COVERAGE.md`), specifically including:
  - each LP cell bound minus the numerical integral of its OWN right-hand side ((A), (B), (C) in refinement; (B) and (C) in the march both over the full cell with extension and over the actual part [r*, s_{j+1}] alone);
  - T_l minus the integral of s sigma ds both on the actual shell and on the extended m in the march;
  - every intermediate algebraic inequality used in the proof (including the P >= 1 derivation chain, Lemma A, Lemma B, Lemma C);
  - mutant sensitivity test: all 5 single-line wrong-row mutants of the LP cell bounds (M1: C gamma coeff x0.97, M2: C using g_j instead of g_{j+1}, M3: C dropping (z-1)m term, M4: B constant without K_Z, M5: B using g_{j+1} instead of g_j) MUST each cause `controls.py` to print FAIL and exit non-zero (`mutants.py` prints `MUTANTS: PASS`).
- Negative controls:
  - the 9/100 shell with beta multiplied above the certified bound (at certified_bound + 1e-4, B + 1e-4, 0.22, 0.25, and 0.30) violates at least one assumed energy condition, and `COVERAGE.md` Part 3 matches the exact set tested;
  - running the Arb bound checker with target B' = floor(1000 * certified_bound) / 1000 (strictly below the certified value, e.g. 199/1000 if certified value is 0.199641) prints `BOUND CHECK: FAIL` and exits non-zero;
  - the `sp.diff` curvature checker passes on exact Schwarzschild vacuum (`G = 0`) and rejects a deliberate sign-flip mutant in `(I4)`.

## Required lines
null_test: not needed because the claim is a mathematical proof verified in exact symbolic algebra (SymPy) and exact rational / interval (Arb) arithmetic, not a search or statistical claim.
Empirical baseline (step 3c): not applicable; no score on data is compared.

## Disclosure of what was seen before freezing
This run resumes the live lead from Run 60 (`runs/2026-12-02-1047`), where a candidate Arb upper bound of 0.199641 (< 1/5) under NEC + WEC + SEC was already computed and survived three fresh self-break reviews on its mathematics and certificate, failing selfbreak3 only on literal C1(a) evidence (identities I1-I6 were symbolically checked against `curv.py`'s hand-typed metric derivatives rather than genuine `sp.diff` of the metric) plus four cosmetic items (`COVERAGE.md` Part 3 missing `0.199741`, ambiguous I5/I6 null-vector normalization wording, and float multiplication in `vk = floor(up(v)*100)+1`). Before freezing this PREREG, we freshly fetched `arXiv:2405.02709`, Zenodo, GitHub V3R1T4S PRs, and newly discovered and read Francis Procaccia's November 2026 Figshare series (`34866444`, `34895781`, `34922613`, `34787670`), verifying that no universal nonlinear upper bound on `|beta|` exists in print, and ran no attack or repair calculations in this run folder.
