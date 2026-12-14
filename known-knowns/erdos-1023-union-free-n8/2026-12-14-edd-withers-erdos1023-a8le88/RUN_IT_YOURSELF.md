# Run It Yourself

## Fast check (seconds, zero dependencies beyond Python 3)
```bash
sh verify-it-yourself/run_checks.sh
```
Regenerates the CNF from `verify-it-yourself/gen_cnf.py` and verifies SHA-256 `0584813f7baeb9c367517219dfb0f114e71ed68a519b5c44b79402e2d3b9083c` (both the shipped `object/n8_k89.cnf.gz` and a fresh regeneration), plus hash-checks the solver verdict file and both logs.

## Full chain (any DRAT-producing SAT solver)
1. `python3 verify-it-yourself/gen_cnf.py 8 89 n8_k89.cnf` reproduces the CNF byte-identically (positional arguments: gen_cnf.py n k out.dimacs).
2. Calibrate the encoder first (each call takes an output filename, e.g. `gen_cnf.py 5 14 cal5_14.cnf`): k=14 (n=5) UNSAT, k=13 (n=5) SAT; k=25 (n=6) UNSAT, k=24 (n=6) SAT; k=45 (n=7) UNSAT, k=44 (n=7) SAT. Any SAT model must pass a frozenset union-free checker.
3. Solve `n8_k89.cnf` with CaDiCaL/Kissat (we used CaDiCaL 3.0.1: `s UNSATISFIABLE`, exit 20, 2,869.63 s, 257.89 MB peak RSS).
4. Check the DRAT proof with drat-trim; only the literal `s VERIFIED` counts. Our 4.0 GB proof (sha256 `983cdf5edbfca6ddfbeb30595936276bcd40e0132033ddcb89cc3b9f41de4ec3`) is available on request.
