context: fresh isolated subagent invocation with no prior conversation context

# Reproduction review: (d,n) = (4,44), object/4x44_new.txt

Reviewer role: independent skeptic. All commands were run from the package folder unless stated. All runs were single-threaded. The only package file written is this one. Scratch files went to a private temporary directory outside the package.

## 1. Package checker

```
sh verify-it-yourself/run_checks.sh
```
Output (verbatim, abridged to the numbers):
```
file: object/4x44_new.txt sha256: 01ebde4c310c06e26e5eeeafb3e8f598e6c62c705b331facf6c6d71629ac268c
min significant digits per coordinate: 18
max | ||phi_j|| - 1 | in file: 2.013e-16
mu (60 digits): 0.630282611276761939288610794590016924270898302621630076603504
worst pair (0-based): (30, 43) ; pairs within 1e-8 of mu: 250
table value: 0.63028266 ; table - mu = 4.872324e-8 ; required >= 1e-8
PASS
tampered copy rejected
PASS
```
Exit code 0. `sha256sum object/4x44_new.txt` gives the same hash, 01ebde4c...ac268c. The file has 352 = 2·4·44 numbers.

## 2. Independent evaluator (mpmath, 50 digits)

I wrote my own script, `mu_indep.py`, in scratch space and did not reuse the package checker. It does the following:
- parses each token straight into `mpf` (no float round-trip);
- reads the table layout: the first d·n numbers are real parts, the last d·n are imaginary parts, with d consecutive numbers per vector;
- normalises each vector;
- takes the max over j<k of |sum_i conj(phi_j[i]) phi_k[i]|.

It runs under the venv Python with mpmath 1.3.0 and `mp.dps = 50`.

Results:

| input | mu (my evaluator) | notes |
|---|---|---|
| object/4x44_new.txt | 0.6302826112767619392886107945900169242709, pair (30,43) | table - mu = 4.87232380607e-8, so >= 1e-8 holds |
| positive control: upstream record 4x44_hlc.txt (fetched live, sha256 f8d09647...6ec2a9) | 0.630282655955502610389768419050351557203, pair (20,39) | rounds to the table value 0.63028266. This confirms the layout and the evaluator. table - mu = 4.04e-9 < 1e-8, so it is correctly not counted as a beat |
| positive control: SIC (tetrahedron) of 4 vectors in C^2, built analytically | 0.5773502691896257645091487805019574579416 | equals 1/sqrt(3) to all printed digits |
| negative control: object with vector 1 replaced by a copy of vector 0 | 1.0, pair (0,1) | rejected as expected |

My value matches the package's 60-digit value in all 40 digits I printed, and so does the worst pair.

Further checks:
- The object beats the actual upstream coherence, not only the rounded table value: 0.6302826560 - 0.6302826113 = 4.47e-8.
- The live table was re-fetched today. README line 227 still reads `4 | 44 | 0.63028266 | 0.58309519 | hlc`.
- Open upstream PRs #11–#20 were checked with `gh api` file lists. None adds a 4x44 file.

## 3. Tamper tests (package checker, run without `--sha256` so that only the math decides)

| tamper | checker mu | verdict |
|---|---|---|
| line 121 (+0.05) | 0.6568627993 | FAIL (rejected) |
| line 121 (+1e-6) | 0.6302831640 | FAIL (rejected) |
| line 202 (−1e-6) | 0.6302829990 | FAIL (rejected) |
| duplicated vector (negative control file) | 1.0 | FAIL (rejected) |
| upstream record, `--no-digits-check` | 0.630282655955... | FAIL (table - mu = 4.04e-9) |
| line 297 (+1e-7) | 0.6302826490 | PASS |

The last case is not a checker flaw. The margin is only 4.9e-8, so a 1e-7 nudge to a single coordinate can leave a configuration that is still genuinely below the table by 1.1e-8. The checker correctly evaluates the file it is given. When `--sha256` is supplied, as `run_checks.sh` does, any change to the file is rejected anyway. The script's built-in +0.05 tamper was also rejected.

## 4. Rebuild

```
PATH=<repo venv>/bin:$PATH sh how-we-built-it/reproduce.sh
```
Real output:
```
.../4x44_hlc.txt: OK
start: identical to how-we-built-it/start_4x44.txt
POLI 0 0.6870907895039816 0.6303032601728972
ALM output: identical to how-we-built-it/alm_output_4x44.txt
before=0.6303032601728972 after_slsqp=0.6302826112767620
file: .../4x44_new.txt sha256: 01ebde4c310c06e26e5eeeafb3e8f598e6c62c705b331facf6c6d71629ac268c
...
mu (60 digits): 0.630282611276761939288610794590016924270898302621630076603504
table value: 0.63028266 ; table - mu = 4.872324e-8 ; required >= 1e-8
PASS
```
- Wall time was 6.4 s, with `OMP_NUM_THREADS=1` as the script sets.
- `cmp rebuilt/4x44_new.txt object/4x44_new.txt` reported **IDENTICAL**: the rebuild is bit for bit. Numpy was 2.5.5 and scipy 1.18.1.
- The script left its temporary directory behind. I removed it afterwards.
- Provenance is honest and explicit. The start is the upstream record plus seeded complex Gaussian noise (eps 0.03, `default_rng(4044)`), followed by an ALM polish (C++) and an SLSQP polish. So this is a local improvement of the existing record, which `HOW_WE_FOUND_IT.md` states.

Compile check:
```
g++ -O3 -fopenmp -march=x86-64-v3 -Wall -Wextra how-we-built-it/gos_polish.cpp   (g++ 15.2.0)
```
This gave 2 warnings, both `-Wunused-function`, for `project_coherence` (line 175) and `fast_project_rank_d` (line 53). They are dead code and harmless. There were no other warnings.

## Problems found

- None affecting the claim.
- Cosmetic: two unused functions in `gos_polish.cpp`, and `reproduce.sh` does not delete its `mktemp -d` directory.
- Note: the margin over the table (4.87e-8) is modest but clearly above the 1e-8 requirement, and holds at 40+ digits in two independent implementations (Decimal at 80 digits, mpmath at 50 digits).

## Verdict

The claim reproduces. The object's coherence is 0.63028261127676..., which is 4.87e-8 below the table value 0.63028266. This was confirmed by an independent evaluator with passing positive and negative controls and by a bit-identical rebuild from the upstream record.

pass: true
