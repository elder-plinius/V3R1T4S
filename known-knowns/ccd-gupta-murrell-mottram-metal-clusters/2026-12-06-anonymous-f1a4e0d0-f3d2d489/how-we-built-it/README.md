# How it was built (commands)

The object came from a basin-hopping search on 2026-12-05: per-size basin hopping, warm-started from the best of the posted
CCD structure and its trivial edits. Code: driver.py (per-N job), cg.py (C energy/gradient wrapper, L-BFGS relax,
parameters), gupta.c (energy and analytic gradient), certify.py (30-digit mpmath gradient, Newton polish, Hessian).
Build the C library: `cc -O3 -shared -fPIC -o libgupta_exact.dylib gupta.c -lm` (Linux: `.so`, edit cg.py).
cg.py expects the parsed table Zn_table.json ({"N": energy}) and the posted point files (CCD Gupta/Zn/points/all.tar,
extracted to zn_points/) in the directory named by DATA at the top of cg.py; point DATA at your copy.
Run: `python3 driver.py Zn 107 60 107` (metal, N, seconds, seed). The search used seed 107 and 60 s (1183 BH steps);
basin hopping is stochastic and machine-speed dependent, so a rerun may not land on the same minimum.
Certify: `python3 certify.py Zn best/Zn107.xyz out.xyz` (writes the 25-digit polished coordinates).
Requirements: Python 3.12, numpy 2.x, scipy 1.1x, mpmath 1.3.
PREREG.md is the rule frozen on 2026-12-06 before the claim was scored; PREREG.2026-12-05.md is the rule frozen before the search ran.
