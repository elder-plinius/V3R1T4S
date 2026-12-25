---
role: novelty
date: 2026-12-25
context: subagent
pass: true
---

# Panel: NOVELTY, matrix-1-to-n2-extremal-det-perm, partial win p1, A350859(7)

context: subagent

Claim audited: data/A350859_7_matrix.txt (sha256 28123549cf5daee4d5bd89a949295bbc3d9d501c9a2ad7b9449aa851a285f9f7; object/A350859_7_matrix.txt is byte-identical) is a 7 x 7 matrix whose entries are exactly the first 49 primes, with exact permanent 734767410804026256, strictly larger than the p1 reference 706643486981929248 obtained by putting the first 49 primes into the rank pattern of the A350566(7) record matrix. This skeptic was started only for the NOVELTY role, did not build the package, and did not read the other panel files.

The p1 bar, quoted from known-unknowns/record-tables/matrix-1-to-n2-extremal-det-perm.md: "For A350858(7) or A350859(7) (min or max permanent of a 7 x 7 matrix filled with the first 49 primes), for which no bound is published: an explicit matrix whose exact permanent beats the reference value obtained by putting the primes into the rank pattern of the A350565(7) (for the minimum) or A350566(7) (for the maximum) record matrix. The k-th smallest entry is replaced by the k-th prime. The verifier recomputes this reference."

## 1. Primary sources, fetched live (one plain GET each, User-Agent "V3R1T4S-novelty-check")

| fetched (UTC, Date header) | URL | HTTP | notes | sha256 of body |
|---|---|---|---|---|
| 2026-12-25T17:42:40Z | https://oeis.org/search?q=id:A350859&fmt=text | 200 | %I A350859 #26 Dec 04 2026; byte-identical to the package snapshot (same sha256) | b51eb4e328b31cec887ef82773ec058167cdb330f63ec7d00b6d2a2b13f82c6e |
| 2026-12-25T17:42:40Z | https://oeis.org/history?seq=A350859 | 200 | revisions #17-#26; older pages start=10 and start=20 also fetched (HTTP 200) | a7d41bbdee7a6e3cbf3a4f8a250d91c249a7b418888bf8910492f692382992cc |
| 2026-12-25T17:42:40Z | https://oeis.org/draft/A350859 | 200 | "(No pending changes for A350859 .)" | 41a865a676ee4f6ae852768c5f1f88174732fe3766dc37bfaaedd0f81576de5b |
| 2026-12-25T17:42:41Z | https://oeis.org/search?q=id:A350566&fmt=text | 200 | %I A350566 #25 Aug 30 2025; byte-identical to the package snapshot | fd78f90fc8deefc270f8d30d8228180ff7ab99c2938d700d074c7316cbe25706 |
| 2026-12-25T17:42:41Z | https://oeis.org/history?seq=A350566 | 200 | latest revision #25; older pages start=10 and start=20 also fetched (HTTP 200) | 16b27ead6268778bc3accd22dde92ccfc0ef4e706bed3a6b2fc3547dce0cafef |
| 2026-12-25T17:42:41Z | https://oeis.org/draft/A350566 | 200 | "(No pending changes for A350566 .)" | b0c6880524ef8238b8f5064a5201410f45b37f2e64a2556459421f5ba8b22e80 |

- A350859 live text: "%N A350859 Maximum permanent of an n X n matrix whose elements are a permutation of the first n^2 prime numbers." Data "%S A350859 1,2,41,11868,12124850,25767879812,101120963518528", i.e. a(0) through a(6). No comment, example, link or program line gives a value or bound for n = 7. Keyword "more" (more terms needed).
- A350859 revision history, all pages: the latest revisions #25 and #26 (Stefano Spezia, Dec 04 2026) change the name wording ("Maximal Maximum permanent") and a cross-reference only. Earlier revisions (Jan 2022) add a(4)-a(6) (Hugo Pfoertner). No revision ever lists an n = 7 term or bound.
- A350859 b-file: https://oeis.org/A350859/bA350859.txt returned HTTP 404 (no b-file).
- A350566 live text: the best n = 7 statement is "%C A350566 a(7) >= 38677691168324 corresponding to the matrix 1, 4, 14, 25, 39, 42, 45 / 5, 6, 16, 26, 38, 40, 43 / 11, 12, 22, 29, 35, 36, 37 / 17, 19, 23, 41, 30, 28, 27 / 33, 34, 44, 24, 18, 15, 13 / 48, 46, 32, 21, 10, 8, 3 / 49, 47, 31, 20, 9, 7, 2. - _Pontus von Brömssen_, Mar 20 2025", which improves Robert Israel's a(7) >= 38677620556961 (Mar 19 2025). Across all history pages these are the only a(7) bounds ever entered; no later or pending edit changes them. The von Brömssen matrix is the one the package uses for the rank pattern.

## 2. Literature and code

- Web search for "A350859", "734767410804026256", "maximum permanent 7x7 matrix first 49 primes", "A350859 a(7)", "permanent" "first n^2 primes" matrix: results are the OEIS entries A350859, A350566, A350858 and cross-referenced entries only; no page gives an n = 7 value or bound for A350859, and the claimed number does not appear.
- GitHub search API: repositories "A350859" 0 hits, "734767410804026256" 0 hits; issues/PRs "734767410804026256" 0 hits. Issues/PRs "A350859" returned 9 hits, all dependency-bump PRs in unrelated repositories whose commit hashes contain "a350859"; none concerns the sequence. GitHub code search returned HTTP 401 (requires authentication) and was not retried; this is a gap, noted under Limits.
- arXiv API: all:A350859 0 results; all:734767410804026256 0 results; all:"permanent" AND all:"primes" AND all:"matrix" 18 results, all on other topics, none giving extremal permanents of 7 x 7 matrices of the first 49 primes.
- Neighbouring OEIS entries surfaced by search (A114533, A350939, A351021, A351022, A364226, A364227) were fetched: A114533 is the permanent of the primes in row-major order (a(7) = 30662862975835376, recomputed here by direct expansion), far below the reference and the claim, so not a competing maximum; the others concern Toeplitz/Hankel matrices or counts of matrices, not this cell.
- Pfoertner pages: https://www.randomwalk.de/sequences/a350859.txt and a350566.txt returned HTTP 404 (no such files).

## 3. V3R1T4S (live GitHub, elder-plinius/V3R1T4S)

- Pull requests: all open and closed PRs listed through the pulls API (HTTP 200 on all 16 pages), 2026-12-25T17:43:38Z-17:43:51Z: 1,537 PRs (630 open, 907 closed), highest number 1599, newest created 2026-12-25T16:38:11Z. Titles, bodies and branch names searched for "matrix-1-to-n2", "A350858", "A350859", "A350565", "A350566", "pfoertner", "extremal det" and "permanent": no PR claims this target or either p1 cell. The four hits on "permanent" (#1168, #1164, #200, #764) are unrelated targets.
- Issue/PR search within the repo: "A350858" 0 hits, "A350859" 0 hits; "matrix-1-to-n2" 1 hit, closed bank PR #371 (tsunami target), whose changed files do not contain the string.
- The repository has no releases (releases API, HTTP 200, 0 releases).
- Local clone of the repository (origin/main f74d96a, up to date with origin): known-knowns/ has 98 folders, none for this target; TROPHY_CASE.md has no mention; the only mentions of the target id or A350858/A350859 are the target page itself, the record-tables index and SHA256SUMS.

## 4. Independent recomputation and comparison with the reference object

Own script (standard library; direct expansion over all 7! = 5040 permutations, cross-checked with Glynn's formula), written for this review:

- Witness: 7 x 7, entries exactly the first 49 primes; permanent 734767410804026256 by both methods.
- Reference rebuilt from the live A350566(7) von Brömssen matrix by rank substitution: permanent 706643486981929248 by both methods, equal to the package's reference.
- 734767410804026256 > 706643486981929248 (difference 28123923822097008), so the claim strictly beats the p1 reference.
- HOW_WE_FOUND_IT.md says the search started from the p1 reference matrix, which is derived from the published A350566(7) record matrix, and the package names that source. Comparing rank patterns: the witness agrees with the reference in 3 of 49 positions in the given orientation, and the best agreement over all row and column permutations and transposition is 12 of 49. So the witness is far from the reference and is not the reference, a row/column permutation, a transposition or another symmetry of it. It is the output of a local/tabu search that strictly improves on the reference, which is what p1 asks for.

## 5. Verdict

No value or bound for A350859(7) is published or pending in the OEIS entry, its full revision history or its draft page, and none was found on the web, GitHub or arXiv. The A350566(7) record matrix that defines the p1 reference is unchanged since Mar 20 2025, with no pending edit. V3R1T4S has no earlier claim on this target. The witness strictly beats the p1 reference (734767410804026256 > 706643486981929248) and is not a symmetry of it. Novelty passes for partial win p1 on A350859(7).

Limits: GitHub code search needs authentication (HTTP 401) and was not used; unindexed private or offline computations cannot be ruled out.

novelty: NEW for p1 (no published A350859(7) bound; 734767410804026256 > 706643486981929248, the p1 reference)

pass: true
