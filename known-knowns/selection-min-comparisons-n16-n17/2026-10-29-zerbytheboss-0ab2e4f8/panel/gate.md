# Honesty Gate: `selection-min-comparisons-n16-n17`

status: CONFIRMED_PARTIAL
target_id: selection-min-comparisons-n16-n17
run_id: 2026-10-29-1355
confirmed_scope: Explicit certified comparison-selection algorithms for n=18 (ranks 6, 7, 8, 9) strictly beating both Hadian-Sobel and Gasarch-Kelly-Pugh 1996 Table 3, verified by standalone clean-room checker verify-it-yourself/check_selection.py across all four certificates and cross-checked with Cremer's tools verify_rs_algorithm.py and pathcheck.py (Partial Win p2).

## Gate Summary
- **REPRODUCE (`panel/reproduce.md`)**: `pass: true` (Standalone clean-room verification via `verify-it-yourself/check_selection.py` plus Cremer's tools `verify_rs_algorithm.py` and `pathcheck.py` confirming `exact_worst=31, 34, 35, 34` for ranks 6..9).
- **NOVELTY (`panel/novelty.md`)**: `pass: true` (Gasarch-Kelly-Pugh 1996 Table 3 read directly from page 7 of archived `select.ps`, `doi:10.1145/235767.235772`; beaten across all 4 ranks by 1 to 3 comparisons; Hadian-Sobel beaten by 1 to 7 comparisons).
- **CRITERION (`panel/criterion.md`)**: `pass: true` (Full satisfaction of Partial Win p2 with clean-room standalone checker plus Cremer reference tools and 0 doc-comment violations).
- **Final Verdict**: CONFIRMED_PARTIAL (Partial Win p2 certified: n=18 selection decision graphs strictly beating Gasarch-Kelly-Pugh 1996 Table 3).
