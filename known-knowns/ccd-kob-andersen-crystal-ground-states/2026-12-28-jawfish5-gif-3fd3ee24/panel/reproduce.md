# Skeptic: REPRODUCE
context: fresh isolated subagent launched by the coordinator with no prior conversation; independent evaluator written from scratch
date: 2026-12-28

## What was checked
The claim is that `object/BLJ_720_p1_record.ascii` is a periodic Kob-Andersen 80:20 crystal with N = 720 (576 A + 144 B), stationary at zero pressure, with E/N about -7.5154280847427. That would beat the lowest live CCD value, -7.5015459909 (BLJ320), and meet partial win p1 (321 <= N <= 5000, exact 4:1 ratio, E/N <= -7.502546).

Witness SHA-256 computed directly: `3fd3ee2475a355f43519e75afca5f4f06a77879e75023d3b8cd6098bdfd4e349`. This matches the claimed hash.

## Independent evaluator
I wrote `eval_ka.py` in a temporary directory from scratch, using only the target spec. No package code was copied or imported. It uses numpy float64.
- Parser: line 1 is N. Lines 2-3 hold the lower-triangular cell `dxx dyx dyy / dzx dzy dzz`, read as lattice vectors (dxx,0,0), (dyx,dyy,0), (dzx,dzy,dzz). I checked this convention against the a,b,c lengths printed in the baseline headers. After that come Cartesian x y z and an A/B label. Comment lines are skipped.
- Potential: KA parameters eps_AA=1, eps_AB=1.5, eps_BB=0.5 and sigma_AA=1, sigma_AB=0.8, sigma_BB=0.88. The Stoddard-Ford form is phi = 4 eps [(s/r)^12 - (s/r)^6] + 4 eps [6 (s/rc)^12 - 3 (s/rc)^6] (r/rc)^2 - 4 eps [7 (s/rc)^12 - 4 (s/rc)^6] for r < rc = 2.5 sigma_ab, and 0 beyond.
- Lattice sum: a full image sum over all periodic images, never minimum-image. The image range on each axis is ceil(2.5 / perpendicular height) + 1. Adding 3 more shells on every axis left E/N unchanged for all four files, so the sum is converged.
- Also computed: analytic forces, the virial stress (-W/V, equal to -(1/V) dE/d(strain)), the pressure, and the minimum pair distance over all images.

Derivative check: on deliberately perturbed and strained copies of BLJ320 and of the witness (forces about 10, stress about 0.5), central finite differences of the energy agreed with the analytic forces to <= 1.6e-7 and with the virial stress to <= 1.1e-8. The force and stress code is therefore correct.

## Calibration against the hosted baselines
I also re-fetched the three CCD files live (HTTP 200). All three are byte-identical to the package copies in `baselines/`.

| file | atoms in file | my E/N | reference | abs diff |
|---|---|---|---|---|
| BLJ_60_prim.ascii | 30 (24 A + 6 B) | -7.490329824909344 | -7.490330 | 1.75e-7 |
| BLJ_256_prim.ascii | 256 (205 A + 51 B) | -7.428094489521305 | -7.428094 | 4.90e-7 |
| BLJ_320_prim.ascii | 40 (32 A + 8 B) | -7.501545990872304 | -7.501546 | 9.13e-9 |

All three are within the 1e-5 calibration tolerance. My baseline residuals also match the package receipts: max |F| (vector norm) is 2.416e-7, 1.428e-7 and 3.525e-7, and max |stress| is 8.092e-8, 1.804e-8 and 2.155e-8.

## Witness results (my evaluator)
- Header N = 720, and 720 coordinate lines were parsed. Composition is 576 A + 144 B, and the labels are only A and B. 576 = 4 x 144, so the ratio is exactly 4:1. N = 720 is within 321..5000.
- Cell: [[3.1237095514863897, 0, 0], [~0, 3.1237095514863897, 0], [~0, ~0, 58.850047537115891]]. It is essentially orthorhombic. V = 574.232950003, V/N = 0.797546, number density about 1.254. The volume is positive and the cell is not degenerate. All fractional coordinates lie in [0, 1).
- Every non-negligible numeric field has at least 14 significant digits, which meets the requirement of at least 12.
- E/N = -7.515428084742992 from the scalar loop, and -7.515428084742737 from a separate vectorized summation. The two differ by about 2.5e-13 because of summation order. Both agree with the claimed -7.5154280847427 to about 3e-13.
- Against the reference: my E/N is 0.01388209 below my BLJ320 value of -7.501545990872, and 0.01288208 below the p1 threshold of -7.502546. The required margin of 1e-3 is met by a wide margin.
- Stationarity: max |F| = 3.309e-12 (vector norm), or 3.275e-12 (largest component). This is far below 1e-8. Max |stress| = 1.366e-15 and P = 3.9e-16, both far below 1e-7, so the cell is at zero pressure. Net force is about 2e-12.
- Minimum pair distance over all images: r_min = 0.833694. No pair is closer than 0.5, so there are no overlaps or duplicate atoms.
- The B atoms lie in z = 42.62..58.28, which fits the slab-stack description. This is an observation only and is not needed for the verdict.

## Package checks
- `sha256sum -c SHA256SUMS` from the package dir: all 27 listed files OK, 0 failures.
- `sh verify-it-yourself/run_checks.sh`: exit 0, last line `PASS`. The three baselines calibrated OK. The C verifier gave the claim E/N = -7.515428084742698 and the Python verifier gave -7.515428084742739 (30-digit decimal: -7.51542808474273973). Both accepted the claim. NC1 through NC6 were all rejected as required.

## Concerns (none blocking)
- The max |F| and max |stress| I get for the witness (3.3e-12 and 1.4e-15) differ slightly from the package C values (6.6e-12 and 2.5e-15) and Python values (5.9e-12 and 6.3e-15). At 1e-12 to 1e-15 these are floating-point summation noise. Every value is many orders of magnitude below the 1e-8 and 1e-7 limits.
- I did not run my own variable-cell relaxation. The residuals are so small (forces about 3e-12, stress about 1e-15) that any relaxation could change E/N by only a negligible amount, far below the 0.0129 margin to the threshold. Whether this is a minimum or a saddle does not matter for p1, which only requires a stationary periodic cell with a low enough E/N.
- Literature novelty and the scope wording are left to the other skeptics.

verdict: REPRODUCED
pass: true
