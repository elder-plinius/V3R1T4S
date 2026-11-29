# Minimum-Comparison Selection — New Records for n=18

## What
Explicit certified comparison-selection algorithms for n=18 (ranks 6, 7, 8, 9) strictly beating both Hadian-Sobel and Gasarch-Kelly-Pugh 1996 Table 3, verified by standalone clean-room checker verify-it-yourself/check_selection.py across all four certificates and cross-checked with Cremer's tools verify_rs_algorithm.py and pathcheck.py (Partial Win p2).

## Check it yourself
Run the standalone clean-room checker (Python 3 standard library only, checking all four certificates) from this package folder:
```sh
sh verify-it-yourself/run_checks.sh
```
Expected output:
```
CERTIFICATE (18, 6) [select_6th_of_18_31cmp.rs]: functions=1556 exact_worst=31 verified.
CERTIFICATE (18, 7) [select_7th_of_18_34cmp.rs.gz]: functions=8204 exact_worst=34 verified.
CERTIFICATE (18, 8) [select_8th_of_18_35cmp.rs.gz]: functions=16271 exact_worst=35 verified.
CERTIFICATE (18, 9) [select_9th_of_18_34cmp.rs.gz]: functions=4053 exact_worst=34 verified.
ALL 4 SELECTION CERTIFICATES VERIFIED: PASS
PASS
```

## Compared to
Source: William Gasarch, Wayne Kelly, and William Pugh, "Finding the ith largest of n for small i, n", *SIGACT News* 27(2):88-96, 1996, `doi:10.1145/235767.235772`; Table 3 read directly from page 7 of the authors' archived PostScript preprint (`https://web.archive.org/web/20070609113901id_/http://www.cs.umd.edu/~gasarch/papers/select.ps`, HTTP 200, SHA-256 `adf73c223c7566dd5cd3af693f2f5c5a1854f91849ddf875c4f5cea18237e516`, fetched `2026-11-29T00:54:46Z`).

| Cell $(n, i)$ | Gasarch-Kelly-Pugh (1996) Table 3 | Hadian-Sobel Bound | Our Certified Worst-Case | Improvement |
|---|---|---|---|---|
| $(18, 6)$ | 32 | 32 | **31** | $-1$ comparison |
| $(18, 7)$ | 35 | 35 | **34** | $-1$ comparison |
| $(18, 8)$ | 37 | 38 | **35** | $-2$ comparisons |
| $(18, 9)$ | 37 | 41 | **34** | $-3$ comparisons |

## Not claimed
- We do not claim to have solved $V_6(17) \le 28$, $V_7(17) \le 29$, or $V_8(17) \le 30$.
- Ranks $i=5$ for $n=18$ remain at the known literature bound of 29 comparisons.

## Credits
- William Gasarch, Wayne Kelly, and William Pugh (1996, *SIGACT News* 27(2):88-96, `doi:10.1145/235767.235772`) for the seminal small $(i,n)$ bounds and Table 3.
- Jonathan Cremer (2026, arXiv:2610.18740, `https://github.com/JCremerr/selection-7-of-16`) for the `df-pn+` poset decision graph search formulation and both upstream reference checkers:
  - `code/verifier/verify_rs_algorithm.py`
  - `code/independent_checks/checker/pathcheck.py` (SHA-256 `4897eb4d2af7182b50c31fe42a463f6d3cb82e36510fa4dce8f1d2da0cc72b67`; linked here rather than bundled).
