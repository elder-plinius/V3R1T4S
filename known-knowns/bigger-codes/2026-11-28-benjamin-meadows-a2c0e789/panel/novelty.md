# NOVELTY verdict: constant-weight-codes, cell A(27,8,12)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:20:41Z

## Claim under review

A(27,8,12) >= 3393, object/A-27-8-12-3393words.txt. `shasum -a 256` of the object: a2c0e7892bc8ecfc6339f531c63fd01bb753f4273849f62e3c409e76a7bb134d (matches the claim).

I wrote my own checks from the definition (derive.py in my scratch folder, Python standard library, run with `-I`). I did not read or run the claimant's checker in verify-it-yourself/. My script checked the object and found `claimed object: n=27 w=12 M=3393 min_distance=8 OK` (length, weight, distinctness and all pairwise distances).

## 1. Brouwer's live table

I made one plain curl request at 2026-11-28T17:55:13Z (date -u):
- HTTP status 200, Date: Sat, 28 Nov 2026 17:55:14 GMT, Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT, Content-Length: 130606, ETag "1fe2e-6614965db526b"
- sha256 of the body: c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189. This is the same as the page recorded in the-record-we-beat/RECORD.md, so the table has not changed since the claimant fetched it.

The cell, row n=27 of "Bounds on A(n,8,w)":
`<td><a href="cwc/d8/a27.8.12.3387H">3387</a><sup>Mea</sup>-10460<sup>KT</sup></td>`
- Lower bound 3387 (label Mea: "Benjamin Meadows, A(30,12,9) ≥ 45 and more (emails, 2026-11-26,27)").
- Upper bound 10460 (KT: Kim & Toan, arXiv:1212.3467v1).
- The table prints only w <= n/2, so the mirror cell A(27,8,15) has no separate entry and the same cell applies to it.
- The notes under the d=8 table that mention n=27 cover A(27,8,5), A(27,8,13), A(27,8,14), A(27,8,10) and A(27,8,9). None of them gives a value for w=12 or w=15.

3393 > 3387 and 3393 <= 10460.

## 2. arXiv

- **Echols, arXiv:2608.13906v1** (HTML version, status 200). Its table row reads `27 | 8 | 12 | 3335 | 3337 | +2`. The code repository it points to (github.com/williamechols/cwc-seeded-tabu-search, git tree via the API, status 200, 140 paths, not truncated) holds `codes/27_8_12_3337.txt` and no file for (27,8,15). Its value is 3337 < 3393.
- **Lysenstoen, arXiv:2607.19550v1** (HTML version, status 200). It deals with d=6 cells only. No row and no `A(27,...)` text for d=8 appears. It gives no value for this cell.
- **Newer papers.** I searched the arXiv API twice, for abs:"constant weight codes" and abs:"constant-weight code", sorted by submission date (both status 200). The 2025-2026 papers that report lower-bound tables are:
  - 2611.24958 (thirteen cyclic-orbit codes): its cells are d=4 and d=6 only, no (27,8,12).
  - 2610.24025 (prescribed-automorphism search): its (27,·,·) cells are d=6 only.
  - 2611.03682 (kissing numbers): d=8, w=8 cells only.
  - Rosin, 2603.00174: its only (27,8,·) row is (27,8,10).

  None of these lists a value for (27,8,12) or (27,8,15).
- **Papers citing Echols.** The Semantic Scholar citations API answered HTTP 429. Following the brief's rules I did not retry it. A `seek` web search for "2608.13906" turned up no further paper with a value for this cell. The arXiv-listing check above covers recent arXiv papers on the topic, but the citation list itself was not obtained.

## 3. V3R1T4S repository

- TROPHY_CASE.md (raw, main, status 200, 31306 bytes) and known-knowns/bigger-codes/INDEX.csv (raw, main, status 200, 7579 bytes): neither mentions A(27,8,12), A(27,8,15) or a27.8.12/15.
- GitHub issue search API, restricted to the repository, for "A(27,8,12)" (PRs only and all items), "27,8,12" and "27,8,15" (all status 200, incomplete_results False). Every one found exactly one item: PR #1262 "[claim] constant-weight-codes: A(27,8,12) >= 3387 (table 3374)", closed 2026-11-28T13:36:23Z, not merged. That is the earlier 3387 code, which is now the table's lower bound and the start code for this claim. 3393 > 3387.
- The GitHub web pulls page searched for "A(27,8,12)" (status 200) shows only that same 3387 title.
- The REST listing of open pulls answered HTTP 403 (rate limit exceeded). Following the brief's rules I did not retry it. The search API and the web pulls page, both of which include open PRs, had already answered.

No equal or larger claim for this cell exists in the repository.

## 4. Codes derived from neighbouring hosted codes

I downloaded each file once from aeb.win.tue.nl/codes/cwc/d8/ (all status 200). My script checked the length, weight, distinctness and minimum distance 8 of each file before using it.

| file | sha256 | checked |
|---|---|---|
| a26.8.12.3074H | 7c90614a4cef401f0b05a6c2f2cb96f4346ef4ac8fbed6cf4935c814040304ab | M=3074 OK |
| a26.8.11.2044H | e678d82620d6e46707404f7d1872a3e0ea20d74c40553385f5b4f2fbfb479649 | M=2044 OK |
| a28.8.12.4962H | d228596a2b65c0af68b81a290139a442959b0d3180ef9a77e15aed0c2713eb4f | M=4962 OK |
| i28.13 | c7ef6796cab56d6f6cb1b76e7686a6c8c303180af738f389a3e21d6f940a06f5 | M=6848 OK |

The file i28.13 lists 70 orbit representatives and 2 permutations. I expanded the orbits with permutation coordinate i taken as character i counted from the right. That reading gives exactly 6848 words at distance 8, the table's value. Reading coordinates from the left gave 11640 words at distance 2, so I rejected it.

Output of my script:
```
shortened a28.8.12 (0 at bit 9): n=27 w=12 M=2847 min_distance=8 OK
shortened i28.13 (1 at bit 4): n=27 w=12 M=3196 min_distance=8 OK
derived: lengthen (26,8,12) append 0 -> 3074
derived: lengthen (26,8,11) append 1 -> 2044
derived: shorten (28,8,12) keep 0, best bit 9 -> 2847
derived: shorten (28,8,13) keep 1, best bit 4 -> 3196
largest derived: 3196
```
The mirror routes give the same numbers, because A(n,d,w) = A(n,d,n-w) for each of these cells:
- lengthening the complement of (26,8,11) or (26,8,12);
- shortening (28,8,15) = (28,8,13) keeping 0;
- shortening (28,8,16) = (28,8,12) keeping 1.

The largest derived value is 3196 < 3393.

## Problems found

None with the claim. Two requests failed, and I did not retry either one:
- the Semantic Scholar citations API (429);
- the GitHub REST open-pulls listing (403, rate limit).

Neither blocks the criterion. The repository check was covered by the search API and the web pulls page. The criterion's "newer arXiv paper" clause was covered by the arXiv API date-sorted searches and by reading the relevant papers.

## Reasoning

Every source I checked is below the claimed M = 3393:
- the live table's lower bound, 3387 (page unchanged since the claimant's fetch);
- Echols, 3337;
- Lysenstoen and the newer arXiv papers, no value for this cell;
- the only V3R1T4S claim, 3387 (PR #1262);
- the best code derived from neighbouring hosted codes, 3196.

The upper bound 10460 is not exceeded.

pass: true
