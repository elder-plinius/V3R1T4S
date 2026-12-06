# How We Built It

1. `PREREG.md`: exact preregistered success rule frozen before official evaluation (`2026-12-01T11:42:39Z`).
2. `fixed_mode_opt.py`: 3-round exact fixed-mode extensive-form SCOPF solver (CasADi + IPOPT) over 23 active/binding contingencies of `Network_03R-200/scenario_55`, warm-started from an initial MPCC SCOPF solution (`257030.584629330` -> `257022.497289233`).
3. `fb_polish.py`: best-of-pool per-contingency complementarity polish using smoothed Fischer-Burmeister and Chen-Harker-Kanzow-Smale complementarity with exact active-set fixing and 14-decimal formatting (`257022.497289233` -> `257020.102242951`), followed by lossless `xz -9` compression of `solution2.txt`.
4. `requirements.txt`: pinned Python 3.12 package versions used during optimization and verification.
