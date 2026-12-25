# CRITERION verdict: matrix-1-to-n2-extremal-det-perm, partial win p1, cell A350859(7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the two claim packages, the target entry, the kit rules and public OEIS pages; did not see the other panelists' files)
verdict_utc: 2026-12-25T17:43:44Z
package: 2026-12-25-jawfish5-gif-28123549

All paths below are relative to this package folder.

## 1. Criterion used

The file kit/PANEL.md named in the panel brief is not present in the local kit (the kit folder holds CHARTER.md, LESSONS.md, POLICY.md, RULES.md, RUN.md, SETUP.md, SUBMIT.md, check_run.py, propagated_bar.py and tests/). I used the CRITERION instruction in kit/RUN.md step 6 instead: decide literally whether the result meets the full success criterion or one named enumerated partial win, hunt hidden quantifiers and stretched definitions, and write confirmed_scope as one exact sentence no wider than the evidence. kit/check_run.py requires a context: line and a last line pass: true or pass: false.

Target entry, partial wins, quoted verbatim:

> **p1:** For A350858(7) or A350859(7) (min or max permanent of a 7 x 7 matrix filled with the first 49 primes), for which no bound is published: an explicit matrix whose exact permanent beats the reference value obtained by putting the primes into the rank pattern of the A350565(7) (for the minimum) or A350566(7) (for the maximum) record matrix. The k-th smallest entry is replaced by the k-th prime. The verifier recomputes this reference value.

kit/RULES.md rule 4: "One object or table cell per claim." Statuses only go down, and the confirmed scope is stated in one sentence, no wider.

The full success criterion of the target covers the main cells A085000(8), A085000(9), A085000(10), A180128(8), A350566(7), A350565(7), A358487(7) and A301371(10). This package does not claim any of them.

## 2. Single-cell discipline

- README.md: "Claim type: partial win p1 (one cell only: A350859(7))". The claimed-scope quote begins "Partial win p1 only, one cell".
- INDEX.csv has exactly one data row, cell "p1: A350859(7) (maximum permanent of a 7 x 7 matrix filled with the first 49 primes)".
- PROVENANCE.md: "partial win p1, cell A350859(7) only".
- data/A350859_7_matrix.txt and object/A350859_7_matrix.txt are byte-identical, sha256 28123549cf5daee4d5bd89a949295bbc3d9d501c9a2ad7b9449aa851a285f9f7, whose first 8 hex digits are the submission-id suffix. One object.
- The other p1 cell A350858(7) appears once, under "## Not claimed". The main cells appear only in the "Not claimed" list. No second cell is claimed.

## 3. Live OEIS, fetched by me

One plain request each, User-Agent "V3R1T4S-check", no retries.

| URL | fetched (UTC) | HTTP | sha256 of body |
|---|---|---|---|
| https://oeis.org/search?q=id:A350566&fmt=text | 2026-12-25T17:42:22Z | 200 | fd78f90fc8deefc270f8d30d8228180ff7ab99c2938d700d074c7316cbe25706 |
| https://oeis.org/search?q=id:A350859&fmt=text | 2026-12-25T17:42:23Z | 200 | b51eb4e328b31cec887ef82773ec058167cdb330f63ec7d00b6d2a2b13f82c6e |
| https://oeis.org/history?seq=A350566 | 2026-12-25T17:42:42Z | 200 | (latest revision #25, Aug 30 2025) |
| https://oeis.org/draft/A350566 | 2026-12-25T17:42:42Z | 200 | (page says "No pending changes for A350566.") |

These body hashes equal the hashes recorded in the-record-we-beat/TABLE_SNAPSHOT.md, so the entries are unchanged since the package's own fetch.

Live A350566 lists two n = 7 matrices:
- "a(7) >= 38677620556961 corresponding to the matrix 14, 25, 39, 3, 45, 2, 42 / 32, 21, 10, 46, 5, 47, 8 / 31, 20, 9, 48, 1, 49, 6 / 44, 24, 18, 33, 13, 34, 15 / 22, 29, 35, 12, 36, 11, 37 / 16, 26, 38, 7, 43, 4, 40 / 23, 41, 30, 19, 27, 17, 28 . - Robert Israel, Mar 19 2025" (the earlier, superseded bound).
- "a(7) >= 38677691168324 corresponding to the matrix 1, 4, 14, 25, 39, 42, 45 / 5, 6, 16, 26, 38, 40, 43 / 11, 12, 22, 29, 35, 36, 37 / 17, 19, 23, 41, 30, 28, 27 / 33, 34, 44, 24, 18, 15, 13 / 48, 46, 32, 21, 10, 8, 3 / 49, 47, 31, 20, 9, 7, 2. - Pontus von Bromssen, Mar 20 2025" (the current record).

The "record matrix" is the current record, the von Bromssen matrix. I parsed both matrices out of the fetched text and compared them entry by entry with the RANK_PATTERN embedded in verify-it-yourself/verify_ryser.py and in verify-it-yourself/verify_glynn.c. Both verifiers match the von Bromssen record matrix: True. Neither matches the older Israel matrix. The matrix quoted in README.md and in the-record-we-beat/TABLE_SNAPSHOT.md is the von Bromssen matrix. My direct expansion gives permanent 38677691168324 for the von Bromssen matrix and 38677620556961 for the Israel matrix, matching the OEIS comments.

Robustness note: putting the primes into the rank pattern of the older Israel matrix gives permanent 706941423502842400 (my computation). The witness is larger than that value too, so the result would still beat the reference under the stricter reading that used the older matrix. This does not change the criterion; the record matrix is the von Bromssen one.

Live A350859: "Maximum permanent of an n X n matrix whose elements are a permutation of the first n^2 prime numbers." Data 1,2,41,11868,12124850,25767879812,101120963518528 (a(0) through a(6)). No n = 7 term or bound. This matches the package's statement that no bound is published; whether a bound exists outside the OEIS is for the novelty panelist.

## 4. Independent check of the object

I wrote my own checker (direct expansion over all 7! = 5040 permutations, Python integers, primes generated by trial division), separate from both package verifiers.

- Shape: 7 rows of 7 entries.
- Sorted entries equal the first 49 primes {2, 3, ..., 227}: True.
- The A350566(7) record matrix is a permutation of 1..49, so "replace the k-th smallest entry by the k-th prime" is exactly "replace entry v by the v-th prime", which is what both verifiers do.
- Reference matrix (primes in that rank pattern): permanent 706643486981929248.
- Witness:

    193  17  83 139 107 173   7
    191  11  73 149 101 181   3
    137  37 109 167 131 151  23
     97  53 163 127 179 103  43
     79  67 197 113 157  89  59
      5 223  61  31  41  19 211
      2 199  71  29  47  13 227

  permanent 734767410804026256.
- Difference +28123923822097008. Strictly larger: True.

I also copied the package to a scratch folder and ran bash verify-it-yourself/run_checks.sh: exit 0, last line PASS. Both verifiers accept the witness with the same two permanents, and both reject the wrong-multiset, non-prime, wrong-dimension and reference-tie controls with exit 1. sha256sum -c SHA256SUMS was OK before and after.

## 5. Scope and wording

- The package labels itself "partial win p1" and says it is "not a main win of matrix-1-to-n2-extremal-det-perm, not a bound published in the OEIS, and not an exact value of A350859(7)".
- Status in the package is "PROMISING (single-context, unpanelled)". It does not claim a confirmed status.
- A scan for "solved", "cracked", "first ever", "breakthrough" and "world record" found none.
- The search started from the p1 reference matrix itself (HOW_WE_FOUND_IT.md). p1 asks only for an explicit matrix beating that reference, with no novelty-of-method condition, so the seed does not stretch the criterion.
- If this package and the other panelists pass, the status this result is eligible for is the partial status, not the full-solution status.

## 6. AI disclosure

README.md (Credits and AI disclosure), AI_DISCLOSURE.md and PROVENANCE.md all say "jawfish5-gif, with AI assistance from Grok Bot (Newton)". A case-insensitive scan of every file for names of underlying models or model providers found no such name.

## Verdict

Partial win p1 on A350859(7) is met literally: one explicit 7 x 7 matrix of the first 49 primes, exact permanent strictly above the reference recomputed from the live A350566(7) record matrix, one cell only, no main-win overclaim.

confirmed_scope: Partial win p1 on the single cell A350859(7) only: data/A350859_7_matrix.txt is a 7 x 7 matrix containing each of the first 49 primes exactly once, and its exact permanent 734767410804026256 is strictly larger than the reference permanent 706643486981929248 obtained by replacing the k-th smallest entry of the live OEIS A350566(7) record matrix (Pontus von Bromssen, Mar 20 2025) with the k-th prime; this is not a main win, not an OEIS-published bound, and not an exact value of A350859(7).

pass: true
