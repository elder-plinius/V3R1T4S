# NOVELTY verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-23T02:00:52Z

## Summary

The object object/A-26-6-11-13920words.txt has 13920 words. I checked it with my own programs: length 26, weight 11, all words distinct, minimum distance 6. That size is strictly greater than every value I found or derived for A(26,6,11) and its mirror cell A(26,6,15). The table's lower bound is 13887 (label Smi), the largest repository claim is 12750 (#1517), and the largest value from any other public source is 12750. The largest value that follows trivially from hosted codes is 13887: Smith's hosted code, which is maximal. The size is below the table's upper bound 42017. I wrote all my checks from the definition. I did not read or run the claimant's checker (verify-it-yourself/).

## 1. The table (Brouwer, Andw.html)

One curl request at 2026-12-23T01:09:12Z: HTTP 200, Date `Wed, 23 Dec 2026 01:09:13 GMT`, Last-Modified `Mon, 21 Dec 2026 20:43:07 GMT`, Content-Length 133813, ETag `"20ab5-6632ae7bd20d4"`, sha256 `c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf`. The sha256 matches the one in the-record-we-beat/RECORD.md, so this is the same page the claimant read.

The cell A(26,6,11), as it appears in the page source:

```
<td><a href="cwc/d6/a26.6.11.13887H">13887</a><sup>Smi</sup>-42017<sup>Mo</sup></td>
```

- Mirror cell A(26,6,15): the A(n,6,w) table only lists w <= n/2 (columns 4 to 14), so A(26,6,15) is not printed separately. By complement it is the same cell: 13887 to 42017.
- Label entry: "Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes."
- Upper bound entry: "B. Mounits, T. Etzion & S. Litsyn ... Advances of Math. in Communications 1 (2007) 173-195, show ... A(26,6,11) ≤ 42017."
- Note on this cell: the comments of the d=6 section list "A(26,6,11) ≥ 11660 (g)" (code i26.11) among the group codes that were later polished. That is below the current bound.

A(n,6,w) rows for n = 24 to 28, w = 10 to 13, as given on the page:

| n | w=10 | w=11 | w=12 | w=13 |
|---|---|---|---|---|
| 24 | 4301 Moe - 12186 | 5376 BHLÖ - 14682 | 5716 Mi - 15906 | (beyond n/2) |
| 25 | 6600 BHLÖ - 19037 | 8817 Smi - 24630 | 9915 Piv - 30587 | (beyond n/2) |
| 26 | 9025 Dz - 28893 | 13887 Smi - 42017 Mo | 15754 Smi - 50169 S | 16378 Piv - 61174 |
| 27 | 13338 Dz - 43529 | 19344 Ol - 66078 KKT | 24921 Hor - 84573 KKT | 28134 Hor - 91079 KKT |
| 28 | 19227 Hor - 63756 | 29484 Nu - 104230 KKT | 40237 JX - 142117 | 49510 JX - 164219 KKT |

I also read the "Values of A(n,8,7)" table (n = 29 to 37: 374 Ban-617, 414 Por-681, 480 Bo-863, 515 Ha-992, 565 Ban-1079, 627 Joy-1175, 693 Joy-1445, 797 Por-1620, 918 Ban-1776). It has no bearing on this cell.

## 2. arXiv

- arXiv:2608.13906 (Echols), PDF read as text: its only d = 6 rows are (21,6,5), (20,6,8) and (22,6,8). It gives no value for A(26,6,11) or A(26,6,15).
- arXiv:2607.19550 (Lysenstoen): it covers A(23,6,10) and A(24,6,10) plus two other cells. It gives no value for this cell.
- Search for newer papers. I ran two arXiv API queries, `all:"constant weight codes"` and `abs:"constant-weight" AND abs:"lower bound"`, both sorted by date. From the 2025 to 2026 hits I read the papers that report lower bounds: 2611.24958 (thirteen cyclic orbit codes, all with d = 4 except (29,6,5)), 2610.24025 (prescribed-automorphism search: no A(26,6,11) row), 2603.00174 (Rosin), 2611.00173 (A(19,6,8) upper bound) and 2612.10234. None gives a value for A(26,6,11) or A(26,6,15). The pattern searches matched nothing in any of them.

## 3. Other public sources

- github.com/DenysPiven/constant-weight-codes
  - codes/d6 holds this cell's codes of 12723, 12724, 12726, 12727, 12741 and 12750 words, and nothing larger.
  - codes/d8 has no file for this cell.
  - The latest commits (2026-12-22 table sync, and 2026-12-21 "Add A(26,6,11) >= 12750 ...") show nothing larger.
  - Its four pull requests (#4, #17, #55 "Raise A(26,6,11) to 12724", #64) are all merged and at most 12724.
- Its site's data files:
  - data/records.json lists this cell at 12723, 12724, 12726, 12727, 12741 and 12750 at most.
  - data/table.json mirrors the table: lo 13887 (Smi), hi 42017.
- github.com/masoud-al: six public repositories (stipcv, graph-codes, aur, diy-rna-pcr, misc, dotfiles-arch). None holds constant-weight code records.
- github.com/Musab-Banat/constant-weight-codes-records, codes/: 34 files, none for A(26,6,11) or A(26,6,15). His other repositories (Lean or analysis projects, plus oeis-contributions and bsd_rank2) have no constant-weight code records.
- Warren Smith: a GitHub repository search for "Warren Smith" constant weight codes returned 0 results. I found no public repository of his.
- github.com/verifyhash/coding-theory-records/releases has 54 release folders. The only constant-weight one is 185-record-constant-weight-code-a28-8-11-3879. None is for this cell.
- GitHub code search for "a26.6.11" returned 54 files: V3R1T4S packages, the DenysPiven files, and copies of the table page in other repositories. None holds a code for this cell above 12750. A repository search for "A(26,6,11)" returned 0 results.
- Zenodo: I ran one search, `"binary constant weight"` (best match, 27 hits). It needed three attempts: the first two answered HTTP 400 because of my own query syntax and page size. One record lists A(27,6,11) 19344 (10.5281/zenodo.23776838). None lists a value for A(26,6,11) or A(26,6,15).

## 4. Claims in the V3R1T4S repository

I ran one GitHub pull-request search each for "A(26,6,11)", "A(26,6,15)", "26,6,11" and "26,6,15". They returned the same 11 claim PRs, plus #1509, which is a claim on A(28,8,11):

| PR | title value | state |
|---|---|---|
| #1276 | 12335 | closed, draft |
| #1316 | 12504 | closed, draft |
| #1364 | 12544 | closed, draft |
| #1384 | 12723 | closed, draft |
| #1396 | 12724 | open, draft |
| #1425 | 12726 | closed; its package is on main |
| #1439 | 12727 | closed, draft |
| #1445 | 12728 | closed, draft |
| #1448 | 12729 | closed, draft |
| #1460 | 12741 | closed; its package is on main |
| #1517 | 12750 | closed 2026-12-22, merged: false |

- The one issue search I tried returned HTTP 422 (invalid query syntax). The PR searches above cover the claim titles.
- TROPHY_CASE.md (main), row 12: A(26,6,11) ≥ 12222.
- INDEX.csv files under known-knowns/: the tree of main has 398. I downloaded all 30 under known-knowns/bigger-codes. Code search over every INDEX.csv in the repository for "26;6;11", "26;6;15" and "26,6,11" agrees with what I found there. The only rows for this cell are:
  - 12726: 2026-12-10 package
  - 12741: 2026-12-13 package
  - 12222: bigger-codes/INDEX.csv

The object files of #1460 and #1517, downloaded once each and checked with my own checker:

| file | sha256 | M | valid (weight 11, distinct, min distance 6) | weight-11 words that can be added | shared with object, as written | shared with object, coordinates reversed |
|---|---|---|---|---|---|---|
| #1460 (main) | 5c2342dc...bd207 | 12741 | yes | 0 | 23 | 18 |
| #1517 (head commit 152361bd) | 1c261257...dc6ab6 | 12750 | yes | 0 | 22 | 19 |

The package says the object is not derived from these codes. That fits the counts: about 0.2% of the object's words are shared with each, while it shares 13597 words with Smith's code. It also fits the logs:
- how-we-built-it/logs/original-rr-seed106-run.log starts at `start M 13887`.
- how-we-built-it/logs/original-rr-seed201-run.log starts at `start M 13918` and logs `IMPROVE round 227 M 13920`.
- how-we-built-it/rebuild.sh pins the hosted start file's sha256 at a4e03c8a...91422, which equals my download.

## 5. Local lists (read-only, last updated 2026-12-16)

- known_bars.tsv: the largest value for 26-6-11 is 12729.
- known_hashes.tsv: the largest value for 26-6-11 is 12504.
- The object's canonical hash, computed by the stated rule, is ca5f5676749e3d4044faf8b121a206cf8a25d002ac399a44e0216cef9dcb11c8 (1f99d9fd... with coordinates reversed). Neither is listed.
- My hashing matches the list's rule: it reproduces the listed hash of i26.11 (e7f5ef43...) and of a27.6.11.19344H (068f5e53...).

## 6. Derived codes

Downloads, one request each, from the table's cwc/d6/ folder:

| file | sha256 | words |
|---|---|---|
| a26.6.11.13887H | a4e03c8a2dc02bf86363d0ecd443c9dbbb40fd891bf543984b44c876f5691422 | 13887 |
| a25.6.11.8817H | e6e4845cf02d59fca520f0428a7f39f041293d0e6b522efea07058b96a43e1df | 8817 |
| i25.10a (the page's A(25,6,10) code; orbit description) | 4d94063c095fe06eca01167586a1fa73031f3fe23dab3b639751f1d2477a5acc | 6600 after expansion |
| a27.6.12.24921H | 0825214234907388b701a1475f8d251e5a498f39d168f3ff3582d8b324cb9339 | 24921 |
| i26.11 | 90f02560902c2ec7f12e35433228fdebf2439c54321fd1a73d8ee30b9c86a55c | 11660 after expansion |

- a27.6.11.19344H: the one request to the table's site returned no HTTP response (curl status 000, 0 bytes). I did not retry that URL.
  - Instead I took the same file name from the original deposit, Zenodo 10.5281/zenodo.23776838, and from a public GitHub mirror of the table's code files. The mirror's index records that file with sha256 38c256e1...68037. Both copies are byte-identical, with that sha256.
  - Its canonical hash, 068f5e53..., is the one known_hashes.tsv lists for the table's own URL. So this is the code the table hosts, or was hosting by 2026-12-16 at the latest.
- My checker found every code valid (weight, distinctness, minimum distance 6).
- For the orbit files (i25.10a, i26.11), only the reading where the last character is coordinate 0 gives the stated sizes 6600 and 11660 with distance 6. The other reading gives distance 2.

(a) Lengthening and shortening into length 26, weight 11 (lengthening appends one coordinate; shortening keeps the words with a fixed value at one coordinate and deletes it, trying every coordinate):

| source | operation | largest A(26,6,11) code |
|---|---|---|
| A(25,6,11) 8817 | append 0 | 8817 |
| A(25,6,10) 6600 | append 1 | 6600 |
| A(27,6,11) 19344 | keep words with 0 at coordinate i, over all 27 coordinates | 11466 (counts from 11440 to 11466) |
| A(27,6,12) 24921 | keep words with 1 at coordinate i | 11076 at every coordinate |

The other two lengthenings (8817 with a 1, 6600 with a 0) change the weight and leave the cell.

(b) Smith's hosted 13887-word code is valid. An exhaustive count over all C(26,11) = 7726160 weight-11 words finds **0** at distance ≥ 6 from all its words, so the code is maximal: no word can be added to it. The object is also maximal (0 addable words).

(c) Other trivial derivations:
- i26.11 (11660, the table's "nonmax" group code) has exactly 2500 addable words. Their conflict graph (distance < 6) has 11250 edges in 2 components. A clique partition into 633 cliques bounds how many can be added together to at most 633. So this code gives at most 12293. A greedy pass adds 524.
- Averaging over coordinates using the published sizes alone gives at most:
  - 11868 from the gs bound C(26,11)/651
  - 11463 from A(27,6,11)
  - 11076 from A(27,6,12)
  - 10608 from A(28,6,11) 29484
  - 10219 from A(28,6,12) 40237
  - 10216 from A(28,6,13) 49510
- Extending the lengthened 25-length codes is a search problem, not a trivial derivation: 232785 words can be added to 8817 with a 0 appended, and 528552 to 6600 with a 1 appended.

All exhaustive counts and pair checks ran as my own C program on a Linux x86-64 machine (my scratch folder, scripts/cw.c and scripts/addable_list.c). A mutation check showed the checker catches real faults:
- A planted copy of the object with one pair at distance 4 gave `pairs_below_d=7 min_distance=4 INVALID`.
- A copy with one word removed gave `addable ... =1`.

## Problems found

None that bear on novelty. Two notes:
- The table's live copy of a27.6.11.19344H could not be fetched. I used byte-identical copies whose hash matches the list's earlier read of the table's own URL.
- The orbit-file coordinate order is reversed relative to the 0/1 rows. This does not affect any count.

## Reasoning

- Repository claims and public codes: 13920 > 12750, the largest claim on this cell (#1517, closed). It is also greater than every public code I found outside the table (at most 12750).
- Table and papers: 13920 > 13887, the table's lower bound (Smith, label Smi). No arXiv paper, the Echols and Lysenstoen papers included, gives a larger value.
- Derived codes: the best trivial derivation is Smith's 13887 code itself, which is maximal. All shortenings and lengthenings of the hosted neighbouring codes give at most 11466, and the i26.11 code can reach at most 12293.
- Upper bound: 13920 ≤ 42017.
- Provenance: the object shares 13597 words with Smith's code. This matches the package's own statement that the object descends from that code and makes no claim of a new construction. It is a 33-word improvement on the hosted code.

pass: true
