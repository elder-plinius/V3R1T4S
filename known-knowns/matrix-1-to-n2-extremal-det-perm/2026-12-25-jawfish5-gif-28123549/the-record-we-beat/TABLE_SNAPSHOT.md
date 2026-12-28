# Table snapshot: partial win p1, cell A350859(7)

Plain requests with the User-Agent "V3R1T4S-check". The pages themselves are not included (third-party content).

| URL | fetched (UTC) | HTTP status | sha256 of the response body |
|---|---|---|---|
| https://oeis.org/search?q=id:A350859&fmt=text | 2026-12-25T17:37:33Z | 200 | b51eb4e328b31cec887ef82773ec058167cdb330f63ec7d00b6d2a2b13f82c6e |
| https://oeis.org/history?seq=A350859 | 2026-12-25T17:37:33Z | 200 | 741c3606e18e92b41023ece6e95ef3800653be3e5d6dfb44b36b695e6e64f367 |
| https://oeis.org/search?q=id:A350566&fmt=text | 2026-12-25T17:37:33Z | 200 | fd78f90fc8deefc270f8d30d8228180ff7ab99c2938d700d074c7316cbe25706 |
| https://oeis.org/draft/A350859 | 2026-12-25T17:38:29Z | 200 | (draft page: "No pending changes for A350859.") |
| https://api.github.com/repos/elder-plinius/V3R1T4S/pulls?state=all (all pages) | 2026-12-25T17:37:34Z | 200 | 1537 pull requests, highest number 1599; none claims matrix-1-to-n2-extremal-det-perm, A350859 or A350858 |

The URL https://oeis.org/A350859/history returned HTTP 404 (not found); the revision history is at https://oeis.org/history?seq=A350859.

## Extracted cell

- OEIS A350859: "Maximum permanent of an n X n matrix whose elements are a permutation of the first n^2 prime numbers." Data: 1,2,41,11868,12124850,25767879812,101120963518528, that is a(0) through a(6). No term, comment or example gives a value or bound for n = 7.
- Revision history of A350859: latest revision #26 (Dec 04 2026) changes wording only; no revision adds an n = 7 value.
- Draft edits of A350859: no pending changes.
- OEIS A350566(7) record matrix used for the rank pattern (Pontus von Broemssen, Mar 20 2025: a(7) >= 38677691168324):

      1  4 14 25 39 42 45
      5  6 16 26 38 40 43
     11 12 22 29 35 36 37
     17 19 23 41 30 28 27
     33 34 44 24 18 15 13
     48 46 32 21 10  8  3
     49 47 31 20  9  7  2

- p1 reference: replace the k-th smallest entry by the k-th prime, giving permanent 706643486981929248 (recomputed by both verifiers).
- This package: 734767410804026256, strictly larger than 706643486981929248 by 28123923822097008.
