# REPRODUCE skeptic review: modified-Dzugutov N = 138

context: fresh independent Grok Bot (Newton) skeptic subagent session launched separately from discovery and packaging on 2026-12-18 (read-only audit of the bundle)

# Skeptic 1 (`reproduce`) review: modified-Dzugutov N = 138

- Bundle: `known-knowns/ccd-dzugutov-zetterling-polytetrahedral-clusters/2026-12-18-jawfish5-gif-42d9442c`
- Reviewer: Skeptic 1 (`reproduce`), fresh context, independent of the bundle authors' scripts
- Date: 2026-12-18 (America/Denver)
- Bundle handling: read-only. All runs were done on a clean copy at `a clean temporary copy`. Afterwards, `sha256sum -c SHA256SUMS` on the original bundle reported 16/16 OK.

## Verdict: CONFIRMED

## 1. Clean-copy integrity and bundle checks

Commands:
```
cp -r <bundle> a clean temporary copy && cd a clean temporary copy
sha256sum -c SHA256SUMS
sh verify-it-yourself/run_checks.sh
```

Observed:
- `sha256sum -c SHA256SUMS`: 16/16 files OK, exit 0.
- `run_checks.sh`: exit 0, last line `PASS`. Output:
  - object sha256 `42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1` (matches the claimed object)
  - object atoms: 138
  - energy (40-digit Decimal): `-353.652112900508000000`, |E - claimed| = 0.000e+00
  - gradient 2-norm (40-digit): `1.0032e-24`; max-norm `2.6198e-25` (needs < 1e-10)
  - Hessian 414x414 (step 1e-5): 6 near-zero modes, 0 negative; 7th eigenvalue 6.860908 (step 1e-4: same)
  - min interatomic distance 1.006270; connected components 1
  - table row mDzugutov N = 138: -353.530975; margin 0.121137901 (needs >= 1e-4)
  - Note: the optional posted-CCD-file polish check was skipped because `V3R1T4S_POSTED_138` was not set. I covered the posted file separately (section 2).

## 2. Independent recomputation from scratch

I wrote two scratch scripts, `a clean temporary copy` (plain Python loops, double precision) and `a clean temporary copy` (plain Python loops, `decimal` at 40 digits). Neither imports or calls `check_mdz138.py`. Both use the modified-Dzugutov pair potential with A=3.00, B=2.109, a=1.65, b=1.94, c=0.52, d=0.55, m=4:
V(r) = A (r^-m - B) exp(c/(r-a)) for r < a, plus B exp(d/(r-b)) for r < b.
The gradient is the analytical dV/dr.

| Quantity (object/mDzugutov_138.txt) | Independent value | Bundle claim |
|---|---|---|
| atoms / pairs | 138 / 9453 | 138 |
| energy (double) | `-353.652112900508` | -353.652112900508 |
| energy (40-digit) | `-353.6521129005079669790462588507190799743` | -353.652112900508000000 |
| min pairwise distance | 1.006270 | 1.006270 |
| gradient 2-norm (40-digit) | `1.0032e-24` | 1.0032e-24 |
| gradient 2-norm (double) | `1.9638e-13` (max-norm 4.3521e-14) | n/a: double-precision round-off floor, still far below 1e-10 |

Cross-check against the posted CCD structure: I parsed the local CCD archive member `the local archive` -> `138` (header "Energy of minimum 1= -353.5309754234"). My double-precision script gives energy `-353.530975423400`, which matches the CCD header exactly. That confirms the potential implementation. The candidate is 0.121137477 below the posted CCD structure and 0.121137901 below the table value -353.530975.

Minor observation (not a defect): the candidate's centroid is about (-0.0250, -0.0319, 0.0358), not at the origin. Translation does not change the energy or the minimum test.

## 3. Tamper / perturbation test

I perturbed line 1 x of the copy's `object/mDzugutov_138.txt` by +0.01: `-2.179840874277392026968902609` -> `-2.169840874277392`.

- Perturbed object, original SHA256SUMS: `sha256sum -c` reports `object/mDzugutov_138.txt: FAILED`. `run_checks.sh` prints `SHA256SUMS mismatch` / `FAIL`, exit 1. **Rejected.**
- Perturbed object, with the SHA256SUMS entry for the object updated so integrity passes: `run_checks.sh` prints `FAIL reason: energy does not match the claimed value` (|E - claimed| = 3.106e-03), `FAIL reason: gradient norm too large` (7.4923e-01), and `FAIL reason: not a certified local minimum` (Hessian: 3 near-zero, 3 negative modes). Last lines: `object check failed` / `FAIL`, exit 1. **Rejected on physics, not only on the hash.**
- After restoring the original object and SHA256SUMS: 16/16 OK, `PASS`.

## 4. Cleanup

The temp copy `a clean temporary copy` was removed after the review.

## Scope

This review covers reproducibility and correctness of the energy, stationarity and minimum checks for the object only. It does not assess novelty or prior art (that is the `novelty` skeptic's job) or the claim criterion wording (that is `criterion`).

pass: true
