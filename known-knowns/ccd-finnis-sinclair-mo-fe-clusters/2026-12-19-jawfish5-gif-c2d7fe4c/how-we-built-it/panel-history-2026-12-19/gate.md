# Honesty gate: Finnis-Sinclair iron Fe_74 (2026-12-19)

Claim: `object/Fe_74.txt` (sha256 `c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74`), Finnis-Sinclair Fe_74.

- The three panel checks (panel/reproduce.md, panel/criterion.md, panel/novelty.md) were run on 2026-12-19 by three
  standalone verification scripts written by Grok Bot (Newton) during packaging of this claim. They were not run by
  separately launched fresh skeptic sessions or by independent human reviewers, so they are not independent of the
  packaging work. Each script returned CONFIRMED.
- reproduce: independent 50-digit mpmath energy and gradient, closed-form and finite-difference Hessians, its own
  10-file calibration, and its own polish of the posted Fe_74 structure.
- criterion: every requirement of the problem statement's win section checked against the bundle checker output and
  the live CCD table; a tampered object was rejected on physics.
- novelty: live CCD, V3R1T4S pull requests and issue searches (only PR #365, which does not claim Fe_74), Yang et al.
  2018 Table 2, Yang et al. 2023 Table S6, the Liu et al. 2016 abstract (N = 83 and 84 only; full text not seen), and
  arXiv:1708.00096 (N <= 60).
- Maintainers may want a separate three-skeptic panel before listing this claim.

status: CONFIRMED_SOLUTION
confirmed_scope: The 74-atom iron structure in object/Fe_74.txt is a certified local minimum (40-digit gradient 2-norm 4.0e-23, exactly 6 Hessian near-zero modes, 0 negative modes, smallest vibrational eigenvalue 0.5781) of the Finnis-Sinclair potential with the 1986 modified iron parameters used by the Cambridge Cluster Database FS_Fe table, with energy -266.726084348286 eV, 0.027365 eV below the live CCD FS_Fe table N = 74 entry (-266.6987191961 eV, Cs, re-fetched 2026-12-19) and 0.027365 eV below the polished posted N = 74 structure, and below every published or hosted value for the same potential and N found in the sources recorded here (live CCD, V3R1T4S PR #365, Yang et al. 2018, Yang et al. 2023 Table S6, Liu et al. 2016, arXiv:1708.00096); it is not claimed to be a proven global minimum.
