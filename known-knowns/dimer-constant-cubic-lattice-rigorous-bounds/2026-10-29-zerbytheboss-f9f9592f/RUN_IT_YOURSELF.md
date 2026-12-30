# Run It Yourself

## Prerequisites
- Python 3.10+ (standard library only; no external Python packages)
- A C99 compiler (`cc`, `clang`, or `gcc`) with POSIX `pthreads`

## Standalone Verification
From this package directory:

```sh
sh verify-it-yourself/run_checks.sh
```

`verify-it-yourself/check_dimer.py` compiles `verify-it-yourself/transfer_verifier.c` inside a temporary directory (removed automatically on exit), reconstructs the transfer-matrix actions from lattice definitions for all three certificates and all required symmetry/cardinality sectors, verifies all exact integer Collatz-Wielandt componentwise inequalities, and derives outward-rounded upper bounds directly from the verified rational ratios using exact rational Taylor bounds for $\exp(x)$.

Expected runtime and memory: ~24 seconds, ~350 MB peak RAM on an 8-core machine.

Expected last line:
```
PASS
```

## Regression Check (Tampered Numerator)
Mutating only `c_bound_num` to `"1"` in a temporary copy of `object/dimer_3d_5_5_certificate.json` (even after refreshing `SHA256SUMS`) causes `sh verify-it-yourself/run_checks.sh` to exit with status `1` and print `FAIL`, reporting all 35,070 violated Sector 12 orbits.

## Integrity Check
Verify all package file hashes:
```sh
shasum -a 256 -c SHA256SUMS
```

## Reference Rust Implementation
To inspect or build the original Rust generation engine from source:
```sh
cd how-we-built-it/code
cargo run --release --bin verify_certificates
```
