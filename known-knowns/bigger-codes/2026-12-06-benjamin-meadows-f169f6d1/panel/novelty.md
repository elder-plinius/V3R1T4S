# NOVELTY verdict: constant-weight-codes, cell A(22,4,8)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package, public pages and the provided list of derived bounds; no access to other reviewers' files)
verdict_utc: 2026-12-06T14:21:04Z

## Claim under review

object/A-22-4-8-16545words.txt, claimed M = 16545 for A(22,4,8) (and A(22,4,14) by complement), against a table lower bound of 16527.

## 0. Object identity and size (my own check, written from the definition before I opened anything in verify-it-yourself/; I never opened that folder)

My script (my scratch folder, mycheck.py, standard library only) reads every non-comment line, asserts length 22 and alphabet {0,1}, maps character j to bit j, asserts weight 8, asserts distinctness, counts pairs at distance 2 through shared 7-subsets, and in a second run brute-forces the minimum distance over all pairs. Output:

```
file_sha256 f169f6d11aa0fb2dc392223b0839de3f9c4c2b154e28b7fbc5d136178ebec677
M 16545
pairs_at_distance_2 0
min_distance_bruteforce 4
canonical_sha256 8631e3d766def1e608dcae8362a19b3b359e64cf3691fa20c4f136cd640945d9
```

The file hash matches the claim. The canonical hash follows the definition given for the provided list (bit j = character j; no complement since w = 8 is not above n/2 = 11; sorted; little-endian uint64).

## 1. Live table (one curl request)

URL https://aeb.win.tue.nl/codes/Andw.html, request started 2026-12-06T14:16:45Z.

```
http_code=200 size=131381
date: Sun, 06 Dec 2026 14:16:47 GMT
content-length: 131381
last-modified: Sun, 06 Dec 2026 10:58:03 GMT
etag: "20135-661f4fbb96d13"
sha256 400c51a900910af97204f5a9042e5bb5f7f2ab4cec8c6ad40a542d477c18ef7d
```

This is byte-identical to the page recorded in the-record-we-beat/RECORD.md (same sha256, ETag and Last-Modified).

Section "Bounds on A(n,4,w)" ("For now, lower bounds only. Optimum values are indicated by a dot."), row n = 22:

```
<th>22</th> <td>73.</td>
<td>385.<sup>s</sup></td>
<td>1386.<sup>s</sup></td>
<td>3927<sup>s</sup></td>
<td>8338<sup>p</sup></td>
<td>16527<sup>p</sup></td>
...
```

Columns run w = 3..15 with w at most n/2, so the w = 8 entry is `16527<sup>p</sup>`, with no file link and no dot (not optimal). The mirror A(22,4,14) is not printed separately: the table covers it through this w = 8 entry. No upper bound is printed in the d = 4 section.

Label p: "using partitions, see [BSSS] and here", where "here" links to andw.html#4; the note under the table says most of these bounds are from the Brouwer-Etzion paper (A. E. Brouwer and T. Etzion, Adv. Math. Commun. 5 (2011) 417-424). I fetched the linked page https://aeb.win.tue.nl/codes/andw.html once: http_code=200, last-modified Mon, 29 Mar 2010 23:23:34 GMT, content-length 16770, sha256 7d5225f78fc853047fec2a60340e1fa8620067455d2d662425c463a620d85a8b. Its d = 4 row n = 22 reads `8338 16527 25902 37127 40624`, so it also gives 16527 for w = 8.

The page notes I read: Sources, Lost codes, Errata, Constructions, the Johnson-bound note and the label references. None names A(22,4,8). The errata concern other cells. The recent e-mail labels in the reference list (2026 dates) carry no value for this cell beyond what the table prints, because the table entry is the maintainer's current value.

Johnson bound (my scratch folder, johnson.py, both parts of the first Johnson bound with complement symmetry): `J(22,8) = 20674`. 16545 <= 20674.

## 2. arXiv literature

- arXiv:2608.13906 (Echols), HTML v1 read in full. Table 1 has 124 cells. I extracted all of them: d = 6 (13 cells), 8 (45), 10 (46), 12 (16), 14 (4). No d = 4 cell. The only n = 22 cell is 22-6-8 (1144 to 1145). Table 2 concerns kissing-number-style bounds derived from A(n,8,8). Neither the paper's text nor its tables contain a value in the range 16520 to 16599. Its code repository (one GitHub API tree request, http_code=200, 140 paths, not truncated) has 126 files under codes/ with d values 6, 8, 10, 12, 14 and none for d = 4.
- arXiv:2607.19550 (Lysenstoeen), abstract and HTML v1. It covers A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) and invariant-code analysis for those d = 6 cells. Nothing for d = 4 or n = 22. No value from 16520 to 16599 appears in it.
- arXiv search (one curl request each, both http_code=200, sorted newest first, 92 results each) for "constant weight codes" and "constant-weight code". Papers from 2025 and 2026 that could give lower bounds for this cell:
  - 2611.24958 (submitted 10 Nov 2026): its table of thirteen cells, read from the HTML, is 16-4-7, 20-4-5, 25-4-6, 29-4-5, 29-6-5, 36/38/39/44/54/55/60/62-4-5. No (22,4,8).
  - 2610.24025 (submitted 16 Oct 2026): d = 6 cells with n = 27..29 only.
  - 2611.03682: weight 8, distance 8 codes for kissing numbers. Not d = 4.
  - 2610.10973: asymptotic packings, no table values.
  - The rest (2611.00173, which is an upper bound for A(19,6,8); 2609.23869, nonbinary; 2603.27639, B2 codes; 2512.22754; 2511.00809; 2501.12379; and others) do not list binary A(22,4,8) lower bounds.
- Papers citing Echols (Semantic Scholar citations API, one request, http_code=200): 2611.24958, 2611.03682, 2610.24025 and 2609.35051. The first three are covered above. 2609.35051 is about kissing-number constructions, its title says so, and it has no d = 4 constant-weight table.

No arXiv source gives a value for A(22,4,8) or A(22,4,14).

## 3. Target repository (V3R1T4S, main branch and pull requests)

- TROPHY_CASE.md (raw, http_code=200, 100 lines, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113): no line matches A(22,4,8), A(22,4,14) or "22-4-8".
- known-knowns/bigger-codes/INDEX.csv (raw, http_code=200, 31 lines, sha256 e7ed745ea3299877231732acb040b97d5e7953c04ef7a76f228856d3b92e2ff7): 30 cells, all with d = 6 or 8 and n from 25 to 58. Not this cell.
- GitHub search API, pull requests in that repository:
  - "22,4,8": total 0.
  - "22,4,14": total 0.
  - "22-4-8": 2 unrelated hits.
  - "A(22": 95 hits, of which the constant-weight ones are A(22,4,7) (#1349, open), A(22,10,11) and A(22,10,9).
  - in:title constant-weight-codes: total 73, all returned, incomplete_results false. The only n = 22 titles are the same three.
  - So there is no existing or pending claim on A(22,4,8) or A(22,4,14). #1349 is the neighbouring cell w = 7 and does not imply anything for w = 8.

## 4. Derived codes

The provided list was made by the claimant's side, so I treated it as unverified:
- known_bars.tsv row for this cell: `22-4-8  15180  derived: .../cwc/d4/i24.8 shortened at 0,1 (00)`. There is no row for 22-4-14.
- known_hashes.tsv: 139117 lines. The object's canonical hash 8631e3d7...45d9 occurs 0 times. No hash rows exist for 22-4-8 or 22-4-14.
- Spot check of the best row: I downloaded https://aeb.win.tue.nl/codes/cwc/d4/i24.8 once (http_code=200, last-modified Fri, 19 Mar 2010 11:04:33 GMT, sha256 b701e02df490a199b190d9505cb86d0f86b418dc768ec889cda47901262ce719). It holds 3 generators and 12 base words. I expanded the orbit myself (my scratch folder, orbit_rev.py). The file numbers coordinates right to left: reading left to right gave 63756 words with distance-2 pairs, which is inconsistent. Right to left gives:

```
n 24 w 8 size 34914 pairs_at_distance_2 0
best shorten (n-1,w) zeros: 23276 ; best shorten (n-1,w-1) ones: 11638
best two-coordinate shortening to (n-2,w): 15180  (n-2,w-1): 8096  (n-2,w-2): 3542
```

  34914 matches the table's A(24,4,8) entry. The best double shortening to (22,4,8) is 15180, the same as the list's row.

Independent neighbour derivation, as the brief asks:
- The table cells that could feed this cell by one-coordinate lengthening or shortening are A(21,4,7) = 6161p, A(21,4,8) = 10767p, A(23,4,8) = 23467p and A(23,4,9) = 41413p. Their mirrors (21,4,14), (21,4,13), (23,4,15) and (23,4,14) are the same table entries. All four are printed without a file link, so Brouwer's site hosts no code to shorten or lengthen.
- Lengthening can give at most 10767 < 16545.
- The hosted d = 4 codes nearest to this cell are i24.8 (computed above: 15180 after two shortenings) and i20.8 (7830 entries, so at most 7830 after two lengthenings).
- Codes with larger d are also valid at d = 4, but the d = 6 row n = 22 gives only A(22,6,8) >= 1829.
- Largest derived value found from hosted files: 15180. 16545 > 15180.

## Problems found

None that affect novelty. Two notes for the record:
- The direct one-step neighbours (n = 21 and n = 23) have no hosted code files, so the one-coordinate derivation could not be run on actual files for them. Lengthening from n = 21 is capped by the table values (at most 10767). For shortening from n = 23, the table's own entry 16527 for this cell is the maintainer's best value, and the table uses label s or sd where shortening gives the best entry.
- The hosted file i24.8 numbers coordinates from the right. This matters only for anyone recomputing the provided list, and the list's value agrees with my computation.

## Reasoning

M = 16545 is strictly greater than:
- the live table's lower bound 16527, read from the page fetched at 2026-12-06T14:16:45Z, which is byte-identical to the claimant's snapshot;
- every value I found in arXiv:2608.13906, arXiv:2607.19550 and newer arXiv papers (none lists this cell);
- every claim in the target repository (none for this cell);
- every derived value from hosted codes (best 15180).

It is at most the Johnson bound 20674, and no tighter upper bound is printed. The size is new.

pass: true
