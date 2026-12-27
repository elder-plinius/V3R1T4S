# Run It Yourself

## Fast check (seconds, zero dependencies beyond Python 3)
```bash
sh verify-it-yourself/run_checks.sh
```

## Full chain (any DRAT-producing SAT solver)
1. `python3 verify-it-yourself/gen_cnf.py 8 88 n8_k88.cnf` reproduces the CNF byte-identically (positional arguments: gen_cnf.py n k out.dimacs).
2. Calibrate the encoder first (each call takes an output filename, e.g. `gen_cnf.py 5 14 cal5_14.cnf`): k=14 (n=5) UNSAT, k=13 (n=5) SAT; k=25 (n=6) UNSAT, k=24 (n=6) SAT; k=45 (n=7) UNSAT, k=44 (n=7) SAT; k=89 (n=8) UNSAT (known-answer control, sha256 `0584813f7baeb9c367517219dfb0f114e71ed68a519b5c44b79402e2d3b9083c`). Any SAT model must pass a frozenset union-free checker.
3. Solve `n8_k88.cnf` — we used `cadical n8_k88.cnf n8_k88.proof -t 7200 -w n8_k88.sol` (CaDiCaL 3.0.1: `s UNSATISFIABLE` in the `.sol` file, exit 20, 1,724.52 s, 225.88 MB peak RSS).
4. Check the DRAT proof with drat-trim (e.g. `drat-trim n8_k88.cnf n8_k88.proof`); only the literal `s VERIFIED` counts. Our 2.8 GB proof (sha256 `c9e27b0d9befe8f4ccc88c6df37cd5d39a8f7b1c438b949cec8f7a7cee84c09c`) is available on request.
