---
context: fresh independent CRITERION skeptic, started in its own new subagent context for this role only
skeptic: criterion
pass: true
package: 2026-12-25-jawfish5-gif-9ef4ec30
cell: A193838(21) <= 35
confirmed_scope: "Main win (criterion A) on the single cell A193838(21) only: object/A193838_21_k35.txt gives 21 distinct integer points in {0,...,34}^2 (a 35 x 35 lattice grid) whose 210 pairwise squared Euclidean distances are all distinct, establishing the upper bound A193838(21) <= 35, strictly improving the live upper bound 36 (OEIS A193838 / AZsPCs 2009); this is an upper bound only and does not establish the exact value of A193838(21)."
---

# CRITERION audit: A193838(21) <= 35

Auditor: independent CRITERION skeptic, fresh context, judging only the claim package against the problem spec `known-unknowns/record-tables/golomb-square-grid-distinct-distances.md` and `kit/RULES.md` / `kit/SUBMIT.md`. The witness was rechecked with a separate exact-integer script written outside the package; the package verifiers were rerun only on copies under a temporary folder.

## Checklist

1. **One cell per package (kit/RULES.md rule 4; kit/SUBMIT.md "one object or table cell per package"): PASS.** The package contains exactly one witness, `object/A193838_21_k35.txt`. README.md, claim.md and sources/live_check.md each state one cell only (A193838(21) <= 35). The only mention of the number 20 in this package is a negative control in verify-it-yourself/run_checks.sh (a file listing 20 points where n = 21 is expected, which must be rejected); it is not a claim about another cell.

2. **Off-by-one rule: PASS.** Every line of the witness is a pair of decimal integers. min x = 0, max x = 34, min y = 0, max y = 34. After translation, max(x) - min(x) + 1 = 35 and max(y) - min(y) + 1 = 35, so the points lie in {0,...,34}^2, a 35 x 35 grid, and the bounding-box side is 35, not 34. The claim text uses this +1 convention correctly.

3. **Exact integers and main-win criterion (A): PASS.**
   - n = 21, within 15 <= n <= 26.
   - 21 lines, 21 distinct points.
   - C(21, 2) = 210 pairwise squared distances, 210 distinct values, computed as integer dx*dx + dy*dy. No floating point in the independent check, and the package verifiers contain no float, double or sqrt tokens.
   - k = 35 is strictly less than the live upper bound 36 (35 < 36).
   - Live baseline re-fetched by this skeptic on 2026-12-25 (plain curl, honest User-Agent naming V3R1T4S): OEIS A193838 HTTP 200, comments "Upper bounds for a(14) to a(26): 18, 21, 24, 26, 28, 29, 33, 36, 37, 40, 43, 46, 49" (Kamenetsky, Apr 23 2021), which gives a(21) <= 36; the later Cariboni comment covers only a(15)..a(18). OEIS A271490 HTTP 200 lists data only for n = 1..17 and gives no separate bound for this cell. AZsPCs Point Packing final report HTTP 200 (after redirect from http to https): the listed 21-point solution has 21 distinct points, all distances distinct, bounding box 35 x 36, grid side 36. The minimum over these sources is 36.
   - Package verifiers, run on a temporary folder copies: Python and C both printed ACCEPT for A193838(21) <= 35 with k = 35 < U = 36, exit status 0.
   - SHA256SUMS: all listed files OK. Witness SHA-256 9ef4ec30dfe0ba456e1b14823672d55acd338bdc29b50d774f6d19e1c7f7a6d4.

4. **No overstated scope: PASS.** The claim is stated as the upper bound A193838(21) <= 35, not as an exact value. README.md "Not claimed" excludes an exact value, a lower bound, any exhaustive search, any other cell, and optimality. No "solved", "cracked", "first ever", "breakthrough" or "world record" wording appears.

5. **AI disclosure: PASS.** README.md Credits and "AI disclosure" both say "jawfish5-gif, with AI assistance from Grok Bot (Newton)". A case-insensitive search of every file in the package for underlying model or model-provider names found none.

confirmed_scope: Main win (criterion A) on the single cell A193838(21) only: object/A193838_21_k35.txt gives 21 distinct integer points in {0,...,34}^2 (a 35 x 35 lattice grid) whose 210 pairwise squared Euclidean distances are all distinct, establishing the upper bound A193838(21) <= 35, strictly improving the live upper bound 36 (OEIS A193838 / AZsPCs 2009); this is an upper bound only and does not establish the exact value of A193838(21).

## Verdict

pass: true
