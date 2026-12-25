---
role: novelty
date: 2026-12-25
context: subagent
pass: true
---

# Panel: NOVELTY, matrix-1-to-n2-extremal-det-perm, partial win p1, A350858(7)

context: subagent

Claim audited: data/A350858_7_matrix.txt (sha256 3ff9a45a86c73807a8bb3cb75f0df05c1dd463427ab367577199fa39fdf9ff37; object/A350858_7_matrix.txt is byte-identical) is a 7 x 7 matrix whose entries are exactly the first 49 primes, with exact permanent 25858416181497744, strictly smaller than the p1 reference 25891882449166752 obtained by putting the first 49 primes into the rank pattern of the A350565(7) record matrix. This skeptic was started only for the NOVELTY role, did not build the package, and did not read the other panel files.

The p1 bar, quoted from known-unknowns/record-tables/matrix-1-to-n2-extremal-det-perm.md: "For A350858(7) or A350859(7) (min or max permanent of a 7 x 7 matrix filled with the first 49 primes), for which no bound is published: an explicit matrix whose exact permanent beats the reference value obtained by putting the primes into the rank pattern of the A350565(7) (for the minimum) or A350566(7) (for the maximum) record matrix. The k-th smallest entry is replaced by the k-th prime. The verifier recomputes this reference."

## 1. Primary sources, fetched live (one plain GET each, User-Agent "V3R1T4S-novelty-check")

| fetched (UTC, Date header) | URL | HTTP | notes | sha256 of body |
|---|---|---|---|---|
| 2026-12-25T17:42:39Z | https://oeis.org/search?q=id:A350858&fmt=text | 200 | %I A350858 #24 Dec 04 2026; byte-identical to the package snapshot (same sha256) | 60b43ca385a8351bda3dfd810ae5dcdf3965d3b7ae95a93e88e4caeb3e4d7733 |
| 2026-12-25T17:42:40Z | https://oeis.org/history?seq=A350858 | 200 | revisions #15-#24; older pages start=10 and start=20 also fetched (HTTP 200) | 2e6e3c073429bce60c8b9341018c9c2be5db9d1a20e8ef811d61c2fdfb926f2b |
| 2026-12-25T17:42:40Z | https://oeis.org/draft/A350858 | 200 | "(No pending changes for A350858 .)" | f0db6cda2016596f22b017ca89fd1049fb8e3db8c3fe50b7d170665e2494b8e5 |
| 2026-12-25T17:42:40Z | https://oeis.org/search?q=id:A350565&fmt=text | 200 | %I A350565 #21 Aug 31 2025; byte-identical to the package snapshot | 1a6a41fee315daceb856fa9fb0e13517d55196737da8e4d85aa76c590597e96c |
| 2026-12-25T17:42:41Z | https://oeis.org/history?seq=A350565 | 200 | latest revision #21; older pages start=10 and start=20 also fetched (HTTP 200) | 94f6e8fa8980e1969dd583453136c81da213605da6a05c01f7dc2baa9511f701 |
| 2026-12-25T17:42:41Z | https://oeis.org/draft/A350565 | 200 | "(No pending changes for A350565 .)" | bdb5b3407023a2e20473fe6bce19e9697b7eb19eb018da571d47bbe7feda26e4 |

- A350858 live text: "%N A350858 Minimum permanent of an n X n matrix whose elements are a permutation of the first n^2 prime numbers." Data "%S A350858 1,2,29,3664,1820642,2276752048,5697057180536", i.e. a(0) through a(6). No comment, example, link or program line gives a value or bound for n = 7. Keyword "more" (more terms needed).
- A350858 revision history, all pages: the latest revisions #23 and #24 (Stefano Spezia, Dec 04 2026) change the name wording ("Minimal Minimum permanent") and a cross-reference only. Earlier revisions (Jan 2022) add a(4)-a(6) (Hugo Pfoertner). No revision ever lists an n = 7 term or bound. A Jan 21 2022 discussion note by Hugo Pfoertner reads "No chance for me to get a(7)."
- A350858 b-file: https://oeis.org/A350858/bA350858.txt returned HTTP 404 (no b-file).
- A350565 live text: the only n = 7 statement is "%C A350565 a(7) <= 4755379618016 from the matrix [ 1, 2, 3, 4, 5, 6, 7; 8, 14, 19, 23, 29, 33, 36; 9, 15, 21, 26, 32, 37, 41; 10, 16, 22, 28, 35, 40, 44; 11, 17, 24, 30, 38, 43, 46; 12, 18, 25, 31, 39, 45, 48; 13, 20, 27, 34, 42, 47, 49]. - _Pontus von Brömssen_, Aug 30 2025". Across all history pages, this is the only a(7) bound ever entered (revision #17, Aug 30 2025); no later or pending edit changes it. This is the matrix the package uses for the rank pattern.

## 2. Literature and code

- Web search for "A350858", "25858416181497744", "minimum permanent 7x7 matrix first 49 primes", "A350858 a(7)", "permanent" "first n^2 primes" matrix: results are the OEIS entries A350858, A350565, A350859 and cross-referenced entries only; no page gives an n = 7 value or bound for A350858, and the claimed number does not appear.
- GitHub search API: repositories "A350858" 0 hits, "25858416181497744" 0 hits; issues/PRs "A350858" 0 hits, "25858416181497744" 0 hits. GitHub code search returned HTTP 401 (requires authentication) and was not retried; this is a gap, noted under Limits.
- arXiv API: all:A350858 0 results; all:25858416181497744 0 results; all:"permanent" AND all:"primes" AND all:"matrix" 18 results, all on other topics (circulant permanents, permanental ideals, Toeplitz-type questions), none giving extremal permanents of 7 x 7 matrices of the first 49 primes.
- Neighbouring OEIS entries surfaced by search (A114533, A350939, A351021, A351022, A364226, A364227) were fetched: A114533 is the permanent of the primes in row-major order (a(7) = 30662862975835376, recomputed here by direct expansion), which is larger than both the reference and the claim and so is not a competing minimum; the others concern Toeplitz/Hankel matrices or counts of matrices, not this cell.
- Pfoertner pages: https://www.randomwalk.de/sequences/a350858.txt and a350565.txt returned HTTP 404 (no such files).

## 3. V3R1T4S (live GitHub, elder-plinius/V3R1T4S)

- Pull requests: all open and closed PRs listed through the pulls API (HTTP 200 on all 16 pages), 2026-12-25T17:43:38Z-17:43:51Z: 1,537 PRs (630 open, 907 closed), highest number 1599, newest created 2026-12-25T16:38:11Z. Titles, bodies and branch names searched for "matrix-1-to-n2", "A350858", "A350859", "A350565", "A350566", "pfoertner", "extremal det" and "permanent": no PR claims this target or either p1 cell. The four hits on "permanent" (#1168, #1164, #200, #764) are unrelated targets.
- Issue/PR search within the repo: "A350858" 0 hits, "A350859" 0 hits; "matrix-1-to-n2" 1 hit, closed bank PR #371 (tsunami target), whose changed files do not contain the string.
- The repository has no releases (releases API, HTTP 200, 0 releases).
- Local clone of the repository (origin/main f74d96a, up to date with origin): known-knowns/ has 98 folders, none for this target; TROPHY_CASE.md has no mention; the only mentions of the target id or A350858/A350859 are the target page itself, the record-tables index and SHA256SUMS.

## 4. Independent recomputation and comparison with the reference object

Own script (standard library; direct expansion over all 7! = 5040 permutations, cross-checked with Glynn's formula), written for this review:

- Witness: 7 x 7, entries exactly the first 49 primes; permanent 25858416181497744 by both methods.
- Reference rebuilt from the live A350565(7) matrix by rank substitution: permanent 25891882449166752 by both methods, equal to the package's reference.
- 25858416181497744 < 25891882449166752 (difference 33466267669008), so the claim strictly beats the p1 reference.
- HOW_WE_FOUND_IT.md says the search started from the p1 reference matrix, which is derived from the published A350565(7) record matrix, and the package names that source. Comparing rank patterns: the witness agrees with the reference in 30 of 49 positions in the given orientation, and the best agreement over all row and column permutations and transposition is also 30 of 49. So 19 entries sit in different rank positions: the witness is not the reference, nor a row/column permutation, transposition or other symmetry of it, and it is not a one- or two-swap change. It is the output of a multi-swap local search that strictly improves on the reference, which is what p1 asks for.

## 5. Verdict

No value or bound for A350858(7) is published or pending in the OEIS entry, its full revision history or its draft page, and none was found on the web, GitHub or arXiv. The A350565(7) record matrix that defines the p1 reference is unchanged since Aug 30 2025, with no pending edit. V3R1T4S has no earlier claim on this target. The witness strictly beats the p1 reference (25858416181497744 < 25891882449166752) and is not a symmetry of it. Novelty passes for partial win p1 on A350858(7).

Limits: GitHub code search needs authentication (HTTP 401) and was not used; unindexed private or offline computations cannot be ruled out.

novelty: NEW for p1 (no published A350858(7) bound; 25858416181497744 < 25891882449166752, the p1 reference)

pass: true
