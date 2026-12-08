# PREREG (frozen 2026-12-06T07:07:17Z, before any of this run's attack output is scored)

Carried unchanged from PREREG.2026-12-05.md (same target, same checker and thresholds); restated in full:

## Criterion (verbatim, bank)
Success means coordinates for N atoms such that E* under the exact Gupta (or Murrell-Mottram) parameter set used for that table (calibrated by reproducing ten posted point-file energies to 1e-5 eV for the 6-decimal Gupta tables, or 5e-5 eV for the 4-decimal Murrell-Mottram Na table) is STRICTLY LOWER (direction: min) by at least 1e-4 eV for the 6-decimal Gupta tables, or 1e-3 eV for the 4-decimal Murrell-Mottram Na table, than the live table energy for that (metal, N) re-fetched immediately before claiming, AND than any hosted CCD improvement file and any published value found by an arXiv/Google Scholar search for that metal and potential; AND the structure is a certified local minimum: polish in float128 or mpmath (30 digits) to gradient norm < 1e-10 in reduced units, then the 3N x 3N Hessian in double precision has exactly 6 near-zero modes (|lambda| < 1e-6) and no negative eigenvalue; AND polishing the posted point file gives an energy higher by at least the same margin.

## Partial wins (verbatim, bank)
- p1: A certified improvement for Ag Gupta (A = 0.09944, p = 10.12, q = 3.37, reduced units) at some N in 141..310 over the minimum of the Lai-Huang-Xu 2011 file (https://www-wales.ch.cam.ac.uk/~wales/CCD/Gupta_Ag141-Ag310.zip) and the Lai-Hao-Guo-Wen-Fu 2025 values (Comput. Phys. Commun. 109655, Table 2; author copy https://leria-info.univ-angers.fr/%7Ejinkao.hao/papers/LaietalCOMPHY2025.pdf), same local-minimum and distinct-basin rules.
- p2: Audit of all posted point files (Zn, Cd, Pb, Na Gupta; Na MM) listing any row whose posted energy is not reproduced to 1e-5 eV (5e-5 eV for the 4-decimal Na MM table), or that polishes lower by > 1e-4 eV.

## Statistic and checker
- Energy: the Gupta form of the bank entry, reduced units (same potential as cg.py and gupta.c here); parameters
  Zn/Cd/Pb Cleri-Rosato (Phys. Rev. B 48, 22 (1993)), as listed in cg.py; Na A 0.0159554019, xi 0.2911347198,
  p 10.13, q 1.30 (fitted calibration). Calibration bar met when >= 10 posted files reproduce to 1e-5 eV (done: all
  posted files).
- Full-solution claim for (metal, N): E_new <= min(live table row, hosted improvement file, published value) - 1e-4 eV;
  certified: polish in mpmath (30 digits) or float128 to gradient norm < 1e-10; double Hessian has exactly 6 modes
  with |lambda| < 1e-6 and no eigenvalue < -1e-6; the polished posted file is higher by >= 1e-4 eV.
- Novelty bar (kit NOVELTY rule, frozen here): for a seeded object, E_new must also be lower by >= 1e-4 eV than the
  best of the trivial edits computed in this run for that N: posted N-1 + one atom (all surface sites tried, relaxed),
  posted N+1 minus any one atom (relaxed), and every single-atom relocation of the posted N (relaxed). If an object is
  itself reachable by such an edit, it is not new.
- p2 claim: a complete table over every posted file of the five archives (Zn, Cd, Pb, Na Gupta; Na MM) with
  recomputed energy, |difference|, and polished energy (float64 L-BFGS to |g| < 1e-8, then a certification polish for
  any row flagged). Flags: |E_recomputed - E_posted| > 1e-5 eV (5e-5 for MM Na), or polished lower by > 1e-4 eV.
  If the MM Na form cannot be reproduced to 5e-5 eV from a stated published form and parameters, the p2 claim is
  incomplete and is not made (no partial-of-a-partial).
- Kill lines: a seeded/BH line is dead for this run when its N range finishes with no candidate below the table.

null_test: not needed because every claim is an explicit structure checked by a deterministic energy/Hessian checker against a table value
