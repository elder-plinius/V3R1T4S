# Run It Yourself — square-grid-lattice-gas-exact-counts-oeis

Exact reproduction commands from this package folder in a fresh shell.

## 1. Standalone Verification (~30 seconds)
Run the standalone verifier from this package folder (compiles an independent C99 modular verifier via `cc -O3 -pthread`):
```sh
sh verify-it-yourself/run_checks.sh
```

Expected final output line:
```text
PASS
```

`verify-it-yourself/check_lattice.py` verifies `object/b054759.txt`, verifies all 16 integer terms `A054759(1..16)` independently of elapsed runtime (`time_sec`), checks Lieb entropy convergence, verifies `A089980(28, 1..20)` and `A210662(28, 1..18)` via 2-prime broken-profile DP, checks timing invariance (`+1 ms` passes), and checks single-unit count perturbations (`+1` fails).

## 2. Locked Build and Two Independent `A054759` Runs from Scratch
Build the locked Cargo workspace (`how-we-built-it/Cargo.toml` and `how-we-built-it/Cargo.lock`) using a target directory outside the package tree, then run both independent solvers with explicit input (`object/b054759.txt`) and output paths:

```sh
cargo build --manifest-path how-we-built-it/Cargo.toml --release --locked --target-dir ../_build_80eae7e4

# Independent Run 1: exact BigUint full-torus flux solver (cyclic orbits, DFS adjacency)
../_build_80eae7e4/release/square_ice_flux \
  --bfile object/b054759.txt \
  --out ../_a054759_run1_flux.json \
  --max-n 16

# Independent Run 2: 4-prime 56-bit Gauss CRT half-torus solver (column-DP adjacency)
../_build_80eae7e4/release/square_ice_crt \
  --bfile object/b054759.txt \
  --out ../_a054759_run2_crt.json \
  --max-n 16

# Compare integer terms (ignoring elapsed time_sec) against object/a054759_results.json
python3 -c '
import json
ref = [(x["n"], x["val"]) for x in json.load(open("object/a054759_results.json"))]
r1 = [(x["n"], x["val"]) for x in json.load(open("../_a054759_run1_flux.json"))]
r2 = [(x["n"], x["val"]) for x in json.load(open("../_a054759_run2_crt.json"))]
assert r1 == ref and r2 == ref, "Term mismatch across independent runs!"
print("ALL 16 TERMS MATCH DIGIT-FOR-DIGIT ACROSS BOTH INDEPENDENT RUNS AND OBJECT")
'
```

To also rebuild the Row 28 rectangular tables with explicit output paths:
```sh
../_build_80eae7e4/release/broken_profile_rectangular \
  --out-hs ../_a089980_row28_rebuilt.json \
  --out-md ../_a210662_row28_rebuilt.json
```
