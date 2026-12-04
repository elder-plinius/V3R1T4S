# NOVELTY verdict: constant-weight-codes, cell A(22,4,7)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T13:59:34Z

## Claim under review

A(22,4,7) >= 8348, object file object/A-22-4-7-8348words.txt. Its sha256, computed here: `f9d3e41194c5bbce69935f8ddc41df0716d336e2d89335a2e8e9cf379db92024` (matches the claim). The first line of the file is `# fixedsize_d4b n=22 w=7 size=8348 iter=9402`.

The size was confirmed with my own script, written from the definition before reading anything in verify-it-yourself/ (I did not open that folder at all). The script asserts length 22, a 0/1 alphabet, weight 7 for every word and distinctness. It then finds distance-2 pairs by collisions of the seven 6-subsets of each support: two distinct weight-7 words are at distance 2 exactly when they share a 6-subset, and every distance is even. Output:

```
M 8348 distance-2 pairs 0 Johnson 10032 J(n,n-w) 18054
```

So M = 8348 and the minimum distance is at least 4. The Johnson recursion bound is 10032, and M does not exceed it.

## 1. Brouwer's table (live fetch)

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html, started at 2026-12-04T13:56:02Z (date -u):

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Fri, 04 Dec 2026 13:56:03 GMT |
| Last-Modified | Thu, 03 Dec 2026 01:01:20 GMT |
| ETag | "1ffbc-661b04c34d3ef" |
| Content-Length | 131004 (body 131004 bytes) |
| sha256 of body | 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7 |

The page is byte-identical to the claimant's snapshot in the-record-we-beat/RECORD.md (same sha256, same Last-Modified, same ETag).

- Section "Bounds on A(n,4,w)", which opens with "For now, lower bounds only." Row n = 22, column w = 7, page line 618: `<td>8338<sup>p</sup></td>`. The lower bound is 8338 and no upper bound is printed.
- Mirror cell A(22,4,15): the table lists only w <= 11 for n = 22 (columns 3 to 11), so there is no separate entry and the value is the same cell.
- Label p (page lines 187 and 736): "p: using partitions, see [BSSS] and here. Most of these bounds are from the Brouwer-Etzion paper."
- Notes that name this cell: one only, at page lines 299-313. It sits inside an HTML comment (not rendered) that lists results of Etzion and Östergård (IEEE Trans. Inform. Theory 44 (1998) 382-388), including "A(22,4,7) ≥ 8252". That value is below 8338. No erratum or lost-code entry names this cell.

## 2. arXiv papers

Each URL was fetched once with curl and returned HTTP 200.

- arXiv:2608.13906 (Echols, "New lower bounds for constant-weight codes via seeded bit-swap tabu search"). I read Table 1 in the HTML version. It has no row with d = 4: the d values present are 6, 8, 10, 12 and 14. Its code repository (github.com/williamechols/cwc-seeded-tabu-search, one GitHub API tree request, HTTP 200, not truncated) holds 126 files under codes/. None has d = 4, and the only n = 22 file is codes/22_6_8_1145.txt. This paper has no value for the cell.
- arXiv:2607.19550 (Lysenstøen). The abstract lists four codes, all with d = 6: A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8). The table's L reference entry lists the same four. No value for the cell.
- Newer papers. I ran one arXiv search for "constant weight codes" and one for "constant-weight code", both sorted newest first (HTTP 200, 92 results each), and one Semantic Scholar query for papers citing arXiv:2608.13906 (HTTP 200, 4 citing papers). Every 2025-2026 paper on lower bounds was checked:
  - arXiv:2611.24958 (thirteen cyclic-orbit codes, label Ad). Its Table 1 has d = 4 rows only for (16,4,7), (20,4,5), (25,4,6), (29,4,5), (36,4,5), (38,4,5), (39,4,5), (44,4,5), (54,4,5), (55,4,5), (60,4,5) and (62,4,5). It does not include (22,4,7).
  - arXiv:2610.24025 (prescribed automorphisms). This paper covers only A(n,6,w) cells.
  - arXiv:2611.03682 (kissing numbers). This paper covers only weight-8, distance-8 codes.
  - arXiv:2609.35051 (kissing numbers, label YZW). This paper is about kissing numbers, not this cell.
  - arXiv:2603.00174 (Rosin, label R). This paper covers only d from 6 to 18.
  - arXiv:2611.00173 (Chang). This paper gives upper bounds for d = 6.
  - The other search hits (generalized Steiner systems, subfield metric, insertion-deletion codes, polar codes, B_2 codes, nonbinary envelopes and others) are not about lower bounds for binary A(n,d,w).
- The table's recent sources are mostly e-mail submissions from 2026-07 to 2026-12-02 (Ad, Can, Car, Di, Du, Dz, E, Wu and others). They feed into the live cell, and the live cell still reads 8338 with label p as of Last-Modified 3 Dec 2026.

The largest published value found is 8338.

## 3. Claims in the V3R1T4S repository

- TROPHY_CASE.md on main (raw.githubusercontent.com, HTTP 200, 100 lines, sha256 83af764f…6b113). It has no line naming A(22,…).
- known-knowns/bigger-codes/INDEX.csv on main (HTTP 200, 30 data rows, sha256 e7ed745e…e2ff7). It lists cells from A(25,6,11) to A(58,6,5), none with n = 22 or d = 4.
- GitHub search for pull requests in the repository (one request each, HTTP 200, incomplete_results false):
  - "22,4,7" gave 0 results.
  - "A(22" gave 94 results, whose only n = 22 code titles are A(22,10,11) (#1314) and A(22,10,9) (#1308).
  - "constant-weight" gave 74 results and no (22,4,7) or (22,4,15) title.
- The 100 newest pull requests in all states (#1243 to #1344, created up to 2026-12-04T01:51:10Z, one API request, HTTP 200) include no title naming A(22,4,7) or A(22,4,15).

The repository holds no existing or pending claim on this cell.

## 4. Codes derived from neighbouring cells

Neighbouring cells on the live page:

| neighbour | operation | table value | hosted code file |
|---|---|---|---|
| A(21,4,7) (mirror A(21,4,14)) | append a 0 column | 6161 (label p) | none linked |
| A(21,4,6) (mirror A(21,4,15)) | append a 1 column | 2880 (label BHLÖ) | cwc/d4/i21.6 |
| A(23,4,7) (mirror A(23,4,16)) | keep words with 0, delete coordinate | 11696 (label p) | none linked |
| A(23,4,8) (mirror A(23,4,15)) | keep words with 1, delete coordinate | 23467 (label p) | none linked |

- The only hosted file is cwc/d4/i21.6. I downloaded it once: HTTP 200, Last-Modified Sat, 31 Mar 2018 08:48:04 GMT, sha256 9f5ff501f379d01c9e14c0b5078b49062e1bd51c6bbcaaef7b6c7d6207ea60e1. It is an orbit file with 3 generators and 32 representatives of weight 6. My expansion of the orbits gave 2898 words with minimum distance 2 under both coordinate orders I tried, so I did not reproduce the format's intended 2880-word code. This does not affect the conclusion: lengthening keeps the size, so this file implies at most the 2880 the cell states. That is far below 8348.
- Lengthening A(21,4,7) gives at most its stated 6161, also below 8348.
- No code file is linked for either length-23 neighbour, so the best shortening of those codes cannot be computed from hosted files. Averaging over coordinates guarantees at least ceil(11696·16/23) = 8137 and ceil(23467·8/23) = 8163 respectively. Both are below 8348, but they are guarantees, not maxima. Any larger shortening would be an unpublished implication, not a published value. Both neighbours carry label p, the same partition construction as this cell's 8338.

The largest value implied by hosted code files is 2880. With lengthening of the unhosted A(21,4,7) code it is at most 6161.

## Problems found

None that affect novelty. Two limitations:

- My orbit expansion of cwc/d4/i21.6 did not reproduce that file's code, which does not matter for the bound above.
- The length-23 neighbours have no hosted files, so their best single-coordinate shortenings could not be measured.

## Reasoning

M = 8348 is strictly greater than the live table's lower bound of 8338 (margin 10) for A(22,4,7) and its mirror A(22,4,15). It is also strictly greater than every other value found:

- 8252 in the commented-out Etzion-Östergård note
- no value in Echols, Lysenstøen or the newer arXiv papers
- no claim in the V3R1T4S repository
- at most 6161 from the hosted and lengthened neighbour codes

It does not exceed the Johnson bound of 10032, and the table prints no other upper bound for d = 4.

pass: true
