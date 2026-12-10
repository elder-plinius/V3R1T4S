# Claim: Partial Win (p2) on Minimum-Comparison Selection (n=18)

target_id: selection-min-comparisons-n16-n17
claim_type: partial_win_claim

## Claim Statement

We discover, certify, and verify explicit comparison-selection algorithms for four cells of $n = 18$ ($i \in \{6, 7, 8, 9\}$, 1-based rank), formatted as acyclic Rust decision graphs, whose worst-case comparison counts strictly beat both the classical Hadian–Sobel bound $n - i + (i - 1)\lceil\log_2(n + 2 - i)\rceil$ and every value reported in Gasarch, Kelly, and Pugh (1996, Table 3, *SIGACT News* 27(2):88–96, `doi:10.1145/235767.235772`; Table 3 read from page 7 of the archived PostScript preprint `select.ps`, SHA-256 `adf73c223c7566dd5cd3af693f2f5c5a1854f91849ddf875c4f5cea18237e516`, fetched `2026-11-29T00:54:46Z`):

1. **$(18, 9)$ (9th element of 18)**:
   - Certified worst-case comparisons: **34**
   - Gasarch–Kelly–Pugh (1996) Table 3 bound: **37** (`*37` in candidate 3, `41` in candidate 4 and prev. UB; beating by **3 comparisons**)
   - Hadian–Sobel bound: **41** (beating by **7 comparisons**)
   - Decision graph size: 4,053 functions, 8,104 call sites

2. **$(18, 8)$ (8th element of 18)**:
   - Certified worst-case comparisons: **35**
   - Gasarch–Kelly–Pugh (1996) Table 3 bound: **37** (`*37` in candidate 3, `38` in candidate 4 and prev. UB; beating by **2 comparisons**)
   - Hadian–Sobel bound: **38** (beating by **3 comparisons**)
   - Decision graph size: 16,271 functions, 32,540 call sites

3. **$(18, 7)$ (7th element of 18)**:
   - Certified worst-case comparisons: **34**
   - Gasarch–Kelly–Pugh (1996) Table 3 bound: **35** (`35` in candidates 3–4 and prev. UB; beating by **1 comparison**)
   - Hadian–Sobel bound: **35** (beating by **1 comparison**)
   - Decision graph size: 8,204 functions, 16,406 call sites

4. **$(18, 6)$ (6th element of 18)**:
   - Certified worst-case comparisons: **31**
   - Gasarch–Kelly–Pugh (1996) Table 3 bound: **32** (`32` in candidates 3–4 and prev. UB; beating by **1 comparison**)
   - Hadian–Sobel bound: **32** (beating by **1 comparison**)
   - Decision graph size: 1,556 functions, 3,110 call sites

All four certificates are verified by:
1. Our own standalone clean-room verifier `verify-it-yourself/check_selection.py` (Python 3 stdlib only, written directly from the mathematical definition of selection DAGs without Cremer's code), checking all four `object/` files (`select_6th_of_18_31cmp.rs`, `select_7th_of_18_34cmp.rs.gz`, `select_8th_of_18_35cmp.rs.gz`, `select_9th_of_18_34cmp.rs.gz`).
2. Cross-checking during build against both of Jonathan Cremer's upstream tools from `https://github.com/JCremerr/selection-7-of-16`: `code/verifier/verify_rs_algorithm.py` and `code/independent_checks/checker/pathcheck.py` (SHA-256 `4897eb4d2af7182b50c31fe42a463f6d3cb82e36510fa4dce8f1d2da0cc72b67`), which are both Cremer's tools.
