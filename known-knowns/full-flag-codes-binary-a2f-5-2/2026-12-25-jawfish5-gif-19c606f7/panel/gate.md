# Honesty gate: full-flag-codes-binary-a2f-5-2, partial win p1 (A^f_2(6, 6) >= 378)

status: CONFIRMED_PARTIAL
confirmed_scope: Partial win p1 only: object/p1_solution_378.txt lists 378 distinct full flags of F_2^6 whose pairwise injection (Grassmann) distances sum_{i=1..5} (dim W_i - dim(W_i cap W'_i)) are all at least 6, so A^f_2(6, 6) >= 378, strictly above the published lower bound 224 of Kurz (arXiv:2005.04768); this is not the main target A^f_2(5, 2), not partial win p2, and not an exact value, upper bound or optimality claim for A^f_2(6, 6).
partial_win: p1

panel: reproduce.md pass: true · novelty.md pass: true · criterion.md pass: true (three fresh skeptics, each started in its own context)

## Gate reading (RUN.md step 7; the status may only go down)

- All three fresh skeptics passed: panel/reproduce.md, panel/novelty.md and panel/criterion.md each end with "pass: true", each has a fresh-context "context:" line, and the three files are distinct.
- No panelist hedged its verdict. REPRODUCE ran the package checks on a clean copy, wrote its own verifier from the definition (378 distinct full flags of F_2^6, all 71,253 pairs at injection distance at least 6), and rebuilt both object files byte-for-byte from the solver source. NOVELTY re-fetched Kurz's arXiv:2005.04768v3 and the survey arXiv:2112.11766v4 (21 Dec 2026) live, swept the 2021-2026 flag-code literature and all 1,512 V3R1T4S pull requests, and found no lower bound above 224; it records novelty: NEW. CRITERION confirmed that the package uses Kurz's injection (Grassmann) distance, that 378 >= 225 meets partial win p1, and that the claim covers one object and one table cell.
- No reproduction mismatch, no value failing to beat the published bound, no stretched criterion, no scope wider than what was reproduced, no sample presented as a complete search, and no benchmark baseline applies.
- The novelty skeptic's live fetches (2026-12-25, 14:35Z to 14:36Z) are recent, so no extra fetch was needed.
- The confirmed_scope line above is copied character for character from panel/criterion.md. The three panel files are kept exactly as written.

## Minor non-blocking nits noted by the panel (none affects the claim)

- CRITERION: how-we-built-it/ has no PREREG.md; BUILD.md says none was written before the search. This is a packaging gap, not a criterion failure, and it is left as is.
- CRITERION: the comment at the top of verify-it-yourself/run_checks.sh says "three mathematical mutations", but four controls (a, b, b2, c) are run. The script itself runs all four.
- CRITERION: verify-it-yourself/RECEIPTS.md notes that its recorded output predates its own addition to SHA256SUMS; the skeptic's rerun after regenerating SHA256SUMS reproduced PASS.
- CRITERION: the repository has no problems/full-flag-codes-binary-a2f-5-2/ directory; the problem text lives in known-unknowns/record-tables/full-flag-codes-binary-a2f-5-2.md and matches the bank entry.
- REPRODUCE: a dead `&& 0` condition in verify-it-yourself/verify_p1_c.c is cosmetic and has no effect on the check.
- REPRODUCE: README.md still said the panel had not been run; that was true when it was written. README.md is now updated to CONFIRMED_PARTIAL (partial win p1).
- NOVELTY: two closed-access papers (Jia-Chang, FFA 110 (2026) 102750; Kumar-Singh, FFA 118 (2027) 102933) were checked through abstracts, keywords, citing text and the later paper by the same authors, not line by line; Springer PDF links returned 503, and repository copies were read instead.
- NOVELTY: the-record-we-beat/TABLE_SNAPSHOT.md says 1,444 open and closed pull requests were listed; the live count is now 1,512. The conclusion is unchanged.

The audited code, witness files and verify-it-yourself/ scripts were not changed after the panel.
