# NOVELTY verdict: constant-weight-codes, cell A(25,6,9)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-23T07:18:58Z

## Summary

The claimed size M = 4303 is strictly greater than every value I found or could derive for A(25,6,9) (= A(25,6,16)). The largest of those is 4260. It is also below the table's upper bound of 12620. I found no claim on this cell, pending or closed, in the repository. The one public attempt elsewhere, an issue in the Piven repository, reported that it stayed at 4260.

## Own checker (written before reading verify-it-yourself/)

I wrote my own checker (cw.py in my scratch folder) from the definition and ran it before I opened verify-it-yourself/. It reads 0/1 rows (character j = bit j), checks that every word has weight w, that the words are distinct, and the distance of every pair. It also computes the canonical hash in the known_hashes.tsv convention.

- object/A-25-6-9-4303words.txt: sha256 `45a040e18a067e4754b1f03aa3b617bd509ad47db673697936cb23898ac68c5d`. Result: `(True, 'M=4303 n=25 w=9 mind=6')`. Over all pairs: `9255753 [(6, 272157), (8, 957831), (10, 2548037), (12, 3032767), (14, 1871192), (16, 521596), (18, 52173)]`.
- Three planted faults, each rejected: a word at distance 4 from another (`distance 4 at 5,200`), a word of the wrong weight (`1 words of wrong weight`) and a duplicated word (`duplicates`).
- Canonical hash of the object: `e3ed08aa3ce99080ac7628737380ec20c65f7cd56d3940aa6c61cca3753d6596`.
- The hosted start code a25.6.9.4260H: `(True, 'M=4260 n=25 w=9 mind=6')`. The object shares 3837 of its words with it (hex read with the first hex digit as coordinate 0), as the package states.

Afterwards I read verify-it-yourself/check_cw.py. It is a full pairwise check, and its distance distribution matches mine.

## 1. The table (Andw.html)

One curl request at 2026-12-23T06:57:58Z. Results: HTTP 200; Date `Wed, 23 Dec 2026 06:57:58 GMT`; Last-Modified `Mon, 21 Dec 2026 20:43:07 GMT`; Content-Length 133813; sha256 `c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf`. The sha256 is the same as in the-record-we-beat/RECORD.md.

What the table gives, section "Bounds on A(n,6,w)", for w = 8 to 11:

| n | w=8 | w=9 | w=10 | w=11 |
|---|---|---|---|---|
| 23 | 1458 Mi - 3162 | 2331 Mi - 5819 | 3008 Mi - 7521 | 3650 Piv - 7953 |
| 24 | 1925 Mi - 4554 | 3080 BHLÖ - 8432 | 4301 Moe - 12186 | 5376 BHLÖ - 14682 |
| 25 | 2649 Car - 5581 | **4260 sb - 12620** | 6600 BHLÖ - 19037 | 8817 Smi - 24630 |
| 26 | 3604 Piv - 7891 | 5998 Piv - 16122 | 9025 Dz - 28893 | 13887 Smi - 42017 Mo |
| 27 | 4831 Car - 10027 | 8326 Ali - 23673 | 13338 Dz - 43529 | 19344 Ol - 66078 KKT |

- The cell's source: `<td><span class="nw"><a href="cwc/d6/a25.6.9.4260H">4260</a><sup>sb</sup></span>-12620</td>`.
- The page's text for the label: "sb: shortened code (from code of length n+1 and weight w), using explicit inspection."
- The mirror cell A(25,6,16) has no entry of its own, because the table lists only w ≤ n/2. By complement it is the same cell.
- The page has no note on this cell. One general note bears on it: the gs construction gives A(n,6,w) ≥ C(n,w)/M with M = 624 for n = 25. That is C(25,9)/624 = 2042975/624 ≈ 3274, well below 4303.
- Older versions of the table are kept on the same site: Andw.html-old to Andw.html-old6, Last-Modified 2017-03-17 to 2026-12-15. All six show `4260<sup>sb</sup>` for this cell.

## 2. arXiv

- **Echols, arXiv:2608.13906.** The PDF's text has no "25, 6, 9" or "25, 6, 16". The d = 6 rows of its Table 1 cover only (20,6,8), (21,6,5), (22,6,8), (30,6,6), (34,6,6), (35,6,6), (43,6,5), (44,6,5), (54,6,5), (55,6,5), (56,6,5), (58,6,5) and (59,6,5).
- **Lysenstoen, arXiv:2607.19550.** No value for this cell. Its cells are A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8).
- **Newer papers.** I ran one arXiv API search (constant weight codes in title or abstract, newest first, 129 results) and read the 2025 to 2026 hits. I checked four relevant newer papers:
  - 2611.24958 (thirteen codes with cyclic orbit certificates)
  - 2610.24025 (Dzoba, prescribed-automorphism search)
  - 2603.00174 (automated discovery)
  - 2612.10234

  None gives A(25,6,9) or A(25,6,16). 2610.24025 mentions only A(26,6,9) ≥ 5600 under an affine group, below the table.
- **Not read: the 1990 table paper by Brouwer, Shearer, Sloane and Smith.** Its copy on a third-party site did not download: the first request got a 302 redirect with an empty body, and a header request hung. I stopped there. Brouwer's table is built on that paper and keeps its values. Its "lost codes" section says all such cells have been recovered, and the cell reads 4260 in every table version back to 2017.

## 3. Other public sources

**The table's code directory, cwc/d6/** (listing HTTP 200):

- For n = 25, w = 9 the only file is a25.6.9.4260H (2010-04-18).
- For the neighbour cells: a24.6.8.1925H; a24.6.9.3013H and i24.9a; a26.6.9.5760H, 5761H, 5986H, 5997H and 5998H; i26.9 and i26.9_5700 (the two are the same file); a26.6.10.9025H and i26.10.
- No newer or alternative A(25,6,9) file exists.

**Brouwer's own pages.** The codes/ index lists no other constant-weight page beyond Andw.html, its old versions and andw.html. andw.html (2010, "Some constant weight codes") does not contain 4260 or any 43xx value. A web search restricted to his site for "25,6,9" found nothing.

**Piven repository** (github.com/DenysPiven/constant-weight-codes):

- Its codes/d6/ folder (54 files) has no A(25,6,9) file. Its a26.6.9.5997 and 5998 files have the same canonical hashes as the table's 5997H and 5998H.
- The last 30 commits and all 4 pull requests do not touch this cell.
- Its site (data/table.json) lists the cell as `"lo": 4260, "hi": 12620, "lsrc": ["sb"]`.
- Issue #41, "Claim A(25,6,9)", was opened and closed on 2026-12-08. Its closing comment reads: "The best verified size stayed 4,260. No submission."

**masoud-al.** The constant-weight-codes repository has no A(25,6,9) file; it has a26.6.9.5998 only. Its V3R1T4S fork has 7 claim branches, and none touches 25-6-9 or 25-6-16.

**Musab-Banat/constant-weight-codes-records.** codes/ has 34 files, none for n = 25 or d = 6 at n ≤ 26.

**verifyhash/coding-theory-records.** releases/ has 54 folders. The only constant-weight one is for A(28,8,11).

**williamechols/cwc-seeded-tabu-search.** codes/ has no 25_6_9 file and no file for any of the neighbour cells.

**Zenodo.** One search: "constant weight code", publication date in 2026, 10 records. None is for this cell. The 94-improvement collection points to a repository with no A(25,6,9) file, and its improvements are all published in the table.

**GitHub search.**

- Code search for "A(25,6,9)": 1 hit, an unrelated ASP test file.
- Issue search across GitHub: only the Piven issue #41 above.
- Repository search ("constant weight codes", 53 results): I scanned the file trees of 10 constant-weight code repositories. The only A(25,6,9) file was a mirror copy of a25.6.9.4260H.

## 4. Repository V3R1T4S

- **TROPHY_CASE.md:** no entry for A(25,6,9) or A(25,6,16).
- **INDEX.csv files:** the main-branch tree has 398 INDEX.csv files under known-knowns/. The 41 under constant-weight-codes/ and bigger-codes/ list 40 cells, none of them A(25,6,9) or A(25,6,16). No file path anywhere in the tree contains 25-6-9 or 25-6-16 in any separator form.
- **Issue and pull request search:** "A(25,6,9)", "A(25,6,16)", "25,6,9" and "25,6,16" each gave total_count 0. As a control, "A(26,6,9)" returned #1382 and #352.
- **Recent pull requests:** search indexing can lag, so I also listed the 200 most recent pull requests directly (#1343 to #1545, up to 2026-12-23T04:56Z) and the 100 most recent issues. None names this cell.
- **Neighbour cell A(26,6,9), checked with my own checker:**
  - #1382 (open), object/A-26-6-9-5998words.txt, file sha256 e9cf40f9…: `M=5998 n=26 w=9 mind=6`, valid. Largest shortening: 4258 (coordinate 25).
  - #352 (closed, merged 2026-10-17), object/A26_6_9_5997.txt, file sha256 6be5a215…: `M=5997 n=26 w=9 mind=6`, valid. Largest shortening: 4260 (coordinate 0).

## 5. Local lists (dated 2026-12-16)

- known_bars.tsv has one row for 25-6-9: 4260, the hosted code itself. It has no 25-6-16 row.
- known_hashes.tsv has 4260 as its largest 25-6-9 value: four rows, from a25.6.9.4260H itself and shortenings of 5760H, 5761H and 5997H.
- The object's canonical hash e3ed08aa… is not listed (grep count 0).

## 6. Derived codes

**(a) Lengthening and shortening, over every coordinate and both bit values as the weights allow.**

- A(26,6,9) codes, words with a 0 at one coordinate:

  | code | words | largest shortening |
  |---|---|---|
  | 5760H | 5760 | 4260 |
  | 5761H | 5761 | 4260 |
  | 5986H | 5986 | 4256 |
  | 5997H | 5997 | 4260 |
  | 5998H | 5998 | 4258 |
  | i26.9 | 5700 | 4200 |

  I expanded i26.9 myself from its generators and base words. With the coordinates read right to left, it gives 5700 words at minimum distance 6.
- A(26,6,10) codes, words with a 1 at one coordinate: 9025H gives 3477. i26.10 expands to 8810 words and gives 3750.
- A(24,6,8) 1925H with a 1 appended gives 1925. A(24,6,9) 3013H with a 0 appended gives 3013. i24.9a (3080 words, my expansion, minimum distance 6 checked) with a 0 appended gives 3080.

**(b) Words that could be added to the hosted 4260-word code.** A C program of my own, run single-threaded at nice 12 on a Linux x86-64 machine, went through all 2042975 weight-9 words of length 25. Result: `M=4260 ... mind=6 enumerated=2042975 free=0`. No weight-9 word is at distance ≥ 6 from all of the code's words, so the code is maximal and cannot be extended.

**(c) Shortening plus filling.** As a further trivial derivation, I took every shortening listed in (a) of size ≥ 4200 (and the 9025H and i26.10 weight-9 shortenings), including the two pull-request codes. For each, I counted every addable weight-9 word, then found an exact maximum independent set among those words (branch and bound, every run finished exactly). The largest totals:

| shortening | words | addable | best addition | total |
|---|---|---|---|---|
| 5986H at coordinate 0 | 4256 | 8 | 4 | 4260 |
| 5998H and #1382 at coordinate 25 | 4258 | 5 | 2 | 4260 |
| i26.9 at coordinate 25 | 4200 | 600 | 60 | 4260 |
| 5760H, 5761H, 5997H and #352 | 4260 | 0 | 0 | 4260 |
| i26.10 at coordinate 25 | 3750 | 600 | 60 | 3810 |
| 9025H at every coordinate | 3477 | 24 | 24 | 3501 |

The maximum over all 36 runs is 4260. Other observations:

- The same exhaustive count on the object gives `free=0`: the 4303-word code is also maximal. The package says it did not check this.
- The rule A(n-2,d-2,w-1) ≥ A(n,d,w) on the page only lowers n, so it gives no lower bound for this cell.

## Problems found

None that affect novelty.

- The trivial derivations from public codes all stop at 4260.
- The Piven project site marks the cell `"recent": true`, but its value is still 4260.
- The 1990 table paper is the one source I could not read (see section 2). It cannot hold a value above the table's 4260.

## Reasoning

Every published value, hosted code, public repository code, pending or closed claim, and one-step derivation I found for A(25,6,9) or A(25,6,16) is at most 4260. That includes shortening the best codes of the neighbour cells and then filling them as far as possible. The object is a valid 4303-word code: I checked it independently, and its hash is in no list of known codes. 4303 is strictly greater than 4260, by 43, and does not exceed the upper bound of 12620. The claim is new.

pass: true
