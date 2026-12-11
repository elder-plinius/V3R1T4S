# Run It Yourself

All commands run from this package folder in a fresh shell using Python 3.9+ with packages from `how-we-built-it/requirements.txt` (`python-flint==0.9.0`, `sympy==1.14.0`, `scipy==1.18.1`, `numpy==2.5.4`, `mpmath==1.3.0`).

## One-command verification
```sh
sh verify-it-yourself/run_checks.sh
```
(Set `PY=/path/to/python3` or `V3R1T4S_PYTHON=/path/to/python3` if using a virtual environment. Set `FULL=1` to also run the 160-bit precision Arb check.)
Expected last output line: `PASS` (~4 minutes on 4 cores; ~5.5 minutes with `FULL=1`).

## Individual checks
1. **Exact symbolic curvature identities (`sp.diff` spherical metric + 40-digit Cartesian `sp.diff` cross-check):**
   ```sh
   python3 verify-it-yourself/identities.py
   ```
   Expected last line: `IDENTITIES: PASS` (~13 s; standalone `python3 verify-it-yourself/ricci_sp.py` prints `RICCI_SP: PASS`, 0 float literals, 0 hand-typed metric derivatives; 120 random points x 7 identities worst relative diff `1.09e-38`).

2. **Certified Arb upper bound (`|beta| <= 1/5`, 43 bins covering `(0, 2/3]`, 16,020 refinement cells, 0 skipped):**
   ```sh
   python3 verify-it-yourself/bound.py object/chains.json 1 5 4 80
   python3 verify-it-yourself/bound.py object/chains.json 1 5 4 160
   ```
   Expected final lines for both 80-bit and 160-bit runs (identical 6-digit bounds on all 43 bins):
   ```
   total refinement cells certified (0 skipped): 16020
   largest certified bin bound: 0.199641 ; B = 1/5 = 0.200000
   BOUND CHECK: PASS
   ```
   Negative control strictly below the certified bound (`B' = 199/1000`):
   ```sh
   python3 verify-it-yourself/bound.py object/chains.json 199 1000 4 80
   ```
   Expected last line: `BOUND CHECK: FAIL` (exit code 1).

3. **Positive and negative controls (126 inequalities mapped 1-to-1 in `object/coverage.md`):**
   ```sh
   python3 verify-it-yourself/controls.py object/control_object_9_100.json object/chains.json 1 5
   ```
   Expected last line: `CONTROLS: PASS` (126/126 `OK`; negative controls `0.199741`, `0.200100`, `0.220000`, `0.250000`, `0.300000` all violate `N  NEC alpha`, `N  NEC b`, `A  NEC axis +1`).

4. **PREREG wrong-row mutant test (`M1..M5`):**
   ```sh
   python3 verify-it-yourself/mutants.py
   ```
   Expected last line: `MUTANTS: PASS` (unmutated exits 0; all 5 mutants exit 1 with 3 `VIOLATED` rows each).

## Rebuilding the untrusted profile chains from scratch
`object/chains.json` holds only untrusted rational upper-bound profiles; `bound.py` certifies every bin from scratch in Arb without trusting how `chains.json` was generated. To regenerate a fresh `chains.json` (~2 minutes on 4 cores):
```sh
python3 how-we-built-it/make_chains.py 90 regenerated_chains.json 4
python3 verify-it-yourself/bound.py regenerated_chains.json 1 5 4 80
```
