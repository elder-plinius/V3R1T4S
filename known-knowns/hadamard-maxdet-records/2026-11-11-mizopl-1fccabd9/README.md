# Hadamard Maximal Determinant (`hadamard-maxdet-records`), Order `n = 109`: `|det| / 2^108 = 309 * 27^53`

## What

The explicit 109 x 109 {+1,-1} matrix in object/M109.txt (sha256 1fccabd94b96c84918d52a1b7d1f19073c5e9a096fc63bf93d7896d683926e7a) establishes a new record normalized determinant D_norm = |det(X)| / 2^108 = 309 * 27^53 = 2250287355442438900295757619807994219684406160806013443723720866712282032585703 for order n = 109, exceeding Rokicki 2005's literature record (1.8775e+78 (Rokicki 2005)) by +19.8565%, +6.1856% above merged V3R1T4S PR #155 (291 * 27^53), and +4.0404% above earlier open V3R1T4S PR #540 (297 * 27^53), verified from scratch by fraction-free Bareiss elimination, 14-prime 61-bit Chinese Remainder Theorem modular elimination, and SymPy Bareiss cross-check to lie strictly below Barba's n = 1 (mod 4) upper bound (Barba ratio 0.776900), without claiming global optimality.

*(Single-order package split from combined submission `PR #1053` [`2026-11-11-mizopl-ad8e212a`] per `kit/SUBMIT.md` Section 1, preserving the original `2026-11-10` table snapshot dates, `2026-11-11` submission date, exact matrix file `object/M109.txt`, and all prior-art credits.)*

## Check it yourself

From this package directory, run:

```sh
sh verify-it-yourself/run_checks.sh
```

- **Dependencies:** Python 3.8+ standard library only (zero external packages required; if `sympy` is installed, `verify.py` automatically runs a third exact determinant cross-check via `sympy.Matrix.det(method="bareiss")`).
- **Runtime:** ~0.1–0.3s on a laptop CPU (includes both positive verification and the duplicate-row negative control).
- **Expected final line:** `PASS` (and `python3 verify-it-yourself/verify.py --duplicate-row` exits `1` with final line `FAIL`).

## Compared to

Normalized value reports `D_norm = |det(X)| / 2^108` (`OEIS A003432` scaling) for `X in {+1, -1}^(109 x 109)`, compared against Barba's (1933) `n = 1 (mod 4)` upper bound `sqrt(2n - 1) * (n - 1)^((n - 1)/2) / 2^(n - 1)`. Full URL, `2026-11-10` UTC fetch-timestamp, and `sha256` snapshot metadata are recorded in `the-record-we-beat/README.md`.

| Order `n` | New `D_norm` (`|det(X)| / 2^108`) | Prior Record & Baseline Holder(s) | Gain vs. Literature | Barba Ratio `R` | Matrix File |
|---:|---|---|---:|---:|---|
| `109` | `309 * 27^53` (`2.2503e+78`) | `1.8775e+78 (Rokicki 2005)` (Rokicki 2005); merged `V3R1T4S PR #155`: `291 * 27^53` (`+6.1856%`); open `PR #540`: `297 * 27^53` (`+4.0404%`) | `+19.8565%` | `0.776900` | `object/M109.txt` |

Exact full-integer decimal expansions of `D_norm` and `|det(X)|` are stored in `INDEX.csv` and `object/record_n109.json` and checked digit-for-digit by `verify-it-yourself/verify.py`.

## Not claimed

- **No optimality claim:** The Barba ratio is `0.776900` (`2n - 1 = 217` is non-square), so global maximality on `{+1, -1}^(109 x 109)` is not claimed.
- **Single-order scope:** This package covers only order `n = 109` (`cell = n=109`).
- **Peer review:** Not peer-reviewed; verified mechanically by `verify-it-yourself/verify.py` and audited by our local three-skeptic panel (`panel/`).

## Credits

- **W. P. Orrick and B. Solomon**, *The Hadamard Maximal Determinant Problem* (archived MaxDet catalog, 2002-2012) and *Large-determinant sign matrices of order 4k+1*, *Discrete Math.* 307 (2007), 226-236 (`arXiv:math/0311292`).
- **N. Farmakis and S. Kounias**, *The excess of Hadamard matrices and optimal designs*, *Discrete Math.* 67 (1987), 165-176 (prior records for `n = 81, 89`).
- **T. Rokicki**, *New determinant records from circulant pairs* (April 2005, archived in Orrick's MaxDet catalog; prior literature records for `n = 105, 109, 117`).
- **G. Butbaia et al.**, *Reinforcement learning for the Hadamard maximal determinant problem*, `arXiv:2608.22518v3` (Oct 2026) and `Math-AI-Caltech/hadamard-maxdet`.
- **Prior `V3R1T4S` contributor `@calgulbenkian`**, merged `PR #155` (`291 * 27^53` on `n = 109`) and earlier open `PR #540` (`297 * 27^53`).
- **Construction & verification:** **we\*** + `@mizopl`.
