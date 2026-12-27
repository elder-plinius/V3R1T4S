# Table snapshot: partial win p1, cell A350858(7)

Plain requests with the User-Agent "V3R1T4S-check". The pages themselves are not included (third-party content).

| URL | fetched (UTC) | HTTP status | sha256 of the response body |
|---|---|---|---|
| https://oeis.org/search?q=id:A350858&fmt=text | 2026-12-25T17:37:33Z | 200 | 60b43ca385a8351bda3dfd810ae5dcdf3965d3b7ae95a93e88e4caeb3e4d7733 |
| https://oeis.org/history?seq=A350858 | 2026-12-25T17:37:33Z | 200 | ab78cd165f85ee0c0a26914990137dc972353f5cc9b28529b6398c9df1a965be |
| https://oeis.org/search?q=id:A350565&fmt=text | 2026-12-25T17:37:33Z | 200 | 1a6a41fee315daceb856fa9fb0e13517d55196737da8e4d85aa76c590597e96c |
| https://oeis.org/draft/A350858 | 2026-12-25T17:38:29Z | 200 | (draft page: "No pending changes for A350858.") |
| https://api.github.com/repos/elder-plinius/V3R1T4S/pulls?state=all (all pages) | 2026-12-25T17:37:34Z | 200 | 1537 pull requests, highest number 1599; none claims matrix-1-to-n2-extremal-det-perm, A350858 or A350859 |

The URL https://oeis.org/A350858/history returned HTTP 404 (not found); the revision history is at https://oeis.org/history?seq=A350858.

## Extracted cell

- OEIS A350858: "Minimum permanent of an n X n matrix whose elements are a permutation of the first n^2 prime numbers." Data: 1,2,29,3664,1820642,2276752048,5697057180536, that is a(0) through a(6). No term, comment or example gives a value or bound for n = 7.
- Revision history of A350858: latest revision #24 (Dec 04 2026) changes wording only; no revision adds an n = 7 value.
- Draft edits of A350858: no pending changes.
- OEIS A350565(7) record matrix used for the rank pattern (Pontus von Broemssen, Aug 30 2025: a(7) <= 4755379618016):

      1  2  3  4  5  6  7
      8 14 19 23 29 33 36
      9 15 21 26 32 37 41
     10 16 22 28 35 40 44
     11 17 24 30 38 43 46
     12 18 25 31 39 45 48
     13 20 27 34 42 47 49

- p1 reference: replace the k-th smallest entry by the k-th prime, giving permanent 25891882449166752 (recomputed by both verifiers).
- This package: 25858416181497744, strictly smaller than 25891882449166752 by 33466267669008.
