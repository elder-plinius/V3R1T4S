# Hadamard Maximal Determinant (`hadamard-maxdet-records`), Order `n = 105`: `|det| / 2^104 = 7413 * 26^50`

## What

The explicit 105 x 105 {+1,-1} matrix in object/M105.txt (sha256 c6c7e3d360076fdccb389c5c77f4512d5035fbdbc6f4773178f4609370c69e4d) establishes a new record normalized determinant D_norm = |det(X)| / 2^104 = 7413 * 26^50 = 415586468672646649836878426545094933992421758510370836431909484174705164288 for order n = 105, exceeding Rokicki 2005's literature record (3.8474e+74 (Rokicki 2005)) by +8.0164%; also exceeds earlier open V3R1T4S PR #539 (7202 * 26^50, +2.9297%), verified from scratch by fraction-free Bareiss elimination, 14-prime 61-bit Chinese Remainder Theorem modular elimination, and SymPy Bareiss cross-check to lie strictly below Barba's n = 1 (mod 4) upper bound (Barba ratio 0.758532), without claiming global optimality.

*(Single-order package split from combined submission `PR #1053` [`2026-11-11-mizopl-ad8e212a`] per `kit/SUBMIT.md` Section 1, preserving the original `2026-11-10` table snapshot dates, `2026-11-11` submission date, exact matrix file `object/M105.txt`, and all prior-art credits.)*

## Check it yourself

From this package directory, run:

```sh
sh verify-it-yourself/run_checks.sh
```

- **Dependencies:** Python 3.8+ standard library only (zero external packages required; if `sympy` is installed, `verify.py` automatically runs a third exact determinant cross-check via `sympy.Matrix.det(method="bareiss")`).
- **Runtime:** ~0.1–0.3s on a laptop CPU (includes both positive verification and the duplicate-row negative control).
- **Expected final line:** `PASS` (and `python3 verify-it-yourself/verify.py --duplicate-row` exits `1` with final line `FAIL`).

## Compared to

Normalized value reports `D_norm = |det(X)| / 2^104` (`OEIS A003432` scaling) for `X in {+1, -1}^(105 x 105)`, compared against Barba's (1933) `n = 1 (mod 4)` upper bound `sqrt(2n - 1) * (n - 1)^((n - 1)/2) / 2^(n - 1)`. Full URL, `2026-11-10` UTC fetch-timestamp, and `sha256` snapshot metadata are recorded in `the-record-we-beat/README.md`.

| Order `n` | New `D_norm` (`|det(X)| / 2^104`) | Prior Record & Baseline Holder(s) | Gain vs. Literature | Barba Ratio `R` | Matrix File |
|---:|---|---|---:|---:|---|
| `105` | `7413 * 26^50` (`4.1559e+74`) | `3.8474e+74 (Rokicki 2005)` (Rokicki 2005); open `V3R1T4S PR #539`: `7202 * 26^50` (`+2.9297%`) | `+8.0164%` | `0.758532` | `object/M105.txt` |

Exact full-integer decimal expansions of `D_norm` and `|det(X)|` are stored in `INDEX.csv` and `object/record_n105.json` and checked digit-for-digit by `verify-it-yourself/verify.py`.

## Not claimed

- **No optimality claim:** The Barba ratio is `0.758532` (`2n - 1 = 209` is non-square), so global maximality on `{+1, -1}^(105 x 105)` is not claimed.
- **Single-order scope:** This package covers only order `n = 105` (`cell = n=105`).
- **Peer review:** Not peer-reviewed; verified mechanically by `verify-it-yourself/verify.py` and audited by our local three-skeptic panel (`panel/`).

## Credits

- **W. P. Orrick and B. Solomon**, *The Hadamard Maximal Determinant Problem* (archived MaxDet catalog, 2002-2012) and *Large-determinant sign matrices of order 4k+1*, *Discrete Math.* 307 (2007), 226-236 (`arXiv:math/0311292`).
- **N. Farmakis and S. Kounias**, *The excess of Hadamard matrices and optimal designs*, *Discrete Math.* 67 (1987), 165-176 (prior records for `n = 81, 89`).
- **T. Rokicki**, *New determinant records from circulant pairs* (April 2005, archived in Orrick's MaxDet catalog; prior literature records for `n = 105, 109, 117`).
- **G. Butbaia et al.**, *Reinforcement learning for the Hadamard maximal determinant problem*, `arXiv:2608.22518v3` (Oct 2026) and `Math-AI-Caltech/hadamard-maxdet`.
- **Prior `V3R1T4S` contributor `@calgulbenkian`**, earlier open `PR #539` (`7202 * 26^50` on `n = 105`).
- **Construction & verification:** **we\*** + `@mizopl`.
