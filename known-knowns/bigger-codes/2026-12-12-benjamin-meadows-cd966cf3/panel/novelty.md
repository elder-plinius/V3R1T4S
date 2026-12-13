# NOVELTY verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-13T08:32:51Z

## Own checker first

I wrote my own checker (cw.py in my scratch folder) from the definition before looking at verify-it-yourself/, and never used the claimant's checker. It reads 0/1 rows or hexadecimal files, checks weight and distinctness, and checks distance >= 6 exactly through the equivalent condition that two weight-11 words share at most 8 ones: no 9-subset of ones may occur in two words (55 subsets per word). It also takes the minimum distance directly over the first 2000 words as a second check. Mutation check: copies of the object with a pair at distance 4, a word of the wrong weight, and a duplicated word all came out `INVALID`.

Object:

```
cd966cf3bcdf982fe6acb7aa6f4adedf4452e5e8a5c9568e6016fd5eec8017a0  object/A-26-6-11-12729words.txt
file=A-26-6-11-12729words.txt M=12729 wrong_weight=0 distinct=12729 clashing_9-subsets=0 sample_min_dist(first2000)=6
VALID
canonical hash (sorted words, bit j = character j, uint64 little-endian): 5551d636f5255f801e58ed6c306d272eae6ba6c30221ddbed28cdb1d77568f78
```

## 1. Brouwer's table

One curl request at 2026-12-13T08:24:50Z: HTTP 200; Date `Sun, 13 Dec 2026 08:24:51 GMT`; Last-Modified `Sat, 12 Dec 2026 21:11:27 GMT`; Content-Length 132946; sha256 `5ba1198dcdb518589100468901ef2d3322675a19f36bb7e704495fdf4e1f63b2`. This is the same page, byte for byte, as the one recorded in the-record-we-beat/RECORD.md.

Lower bounds from the A(n,6,w) section (columns w = 4..14; the table lists w up to n/2, so the mirror cell A(26,6,15) does not appear separately and equals A(26,6,11)):

| n | w=10 | w=11 | w=12 | w=13 |
|---|---|---|---|---|
| 24 | 4301 Moe - 12186 | 5376 BHLÖ - 14682 | 5716 Mi - 15906 | (not listed, w > n/2) |
| 25 | 6600 BHLÖ - 19037 | 8761 Piv - 24630 | 9915 Piv - 30587 | (not listed) |
| 26 | 9025 Dz - 28893 | **12724 Ali - 42017 Mo** | 15128 Sma - 50169 S | 16378 Piv - 61174 |
| 27 | 13338 Dz - 43529 | 19344 Ol - 66078 KKT | 24921 Hor - 84573 KKT | 28134 Hor - 91079 KKT |
| 28 | 19227 Hor - 63756 | 29484 Nu - 104230 KKT | 40237 JX - 142117 | 49510 JX - 164219 KKT |

In the page source the cell is a table cell with a link to cwc/d6/a26.6.11.12724H on the text 12724, superscript Ali, then -42017 with superscript Mo. Label references: "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."; Mo: B. Mounits, T. Etzion & S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195. The only note in the d = 6 section that names this cell is the group code "A(26,6,11) >= 11660 (g)", listed among codes that "were obtained by polishing a nice group code". The gs construction note gives an average class size of C(26,11)/651 = 11868.1 for n = 26. Both are far below 12729.

The hosted code a26.6.11.12724H (HTTP 200, Last-Modified Thu, 10 Dec 2026 15:34:08 GMT, sha256 b83cad4c...0ad59b) is valid with 12724 words by my checker.

## 2. Papers

- arXiv:2608.13906 (Echols; abstract page and PDF both HTTP 200). Table 1's d = 6 entries are A(21,6,5), A(43..59,6,5), A(30,6,6), A(34,6,6), A(35,6,6), A(20,6,8) and A(22,6,8). There is no entry for A(26,6,11) or A(26,6,15).
- arXiv:2607.19550 (Lysenstoen; HTTP 200). It covers A(23,6,10) and A(24,6,10). The only n = 26 mention is A(26,6,8); nothing for this cell.
- An arXiv API search (two queries, newest first) turned up these 2025-2026 lower-bound papers, each read as PDF: 2611.24958 (thirteen codes, cells A(16..62,4,*) and A(29,6,5)); 2610.24025 (prescribed automorphisms; it names A(26,6,9) but not this cell); 2603.00174 (Rosin); 2612.10234. None gives a value for A(26,6,11) or A(26,6,15).

## 3. Other public sources

- DenysPiven/constant-weight-codes, codes/d6/: holds a26.6.11.12723, .12724 and .12727. Its 12727-word file is valid (12727 words) and has the same 12727 words as the code of pull request #1439 once the coordinate order is reversed. The site's data/table.json gives lo 12724 and hi 42017 for this cell; data/records.json lists 12723 (Piven), 12724 (masoud-al) and 12727 (Piven). The repository's pull requests (4 in total): #55, masoud-al, "Raise A(26,6,11) to 12724", closed. Nothing at 12729 or above.
- masoud-al's public repositories (27): constant-weight-codes holds a26.6.11.12723 only for this cell; graph-codes has no file for it.
- AlexOnGidhup/improved-code-bounds: only covering codes, a ternary packing and unconfirmed DNA/ternary constant-weight codes. No binary A(26,6,11).
- Zenodo record 24708014 (Carder, 2026-12-01): fifteen codes for d = 6 and 8 (A(24,6,8), A(25,6,8), A(27,6,8), A(28,6,8), A(29,6,8), A(30,6,6), A(49,6,6) and d = 8 cells). Nothing for this cell.
- Zenodo search for "A(26,6,11)": 0 hits. My first request returned HTTP 400 because I asked for page size 50; the corrected request (size 25) returned HTTP 200.
- GitHub repository search for "A(26,6,11)": 1 hit, unrelated (a hardware adapter).

## 4. Claims in the target repository

On main: TROPHY_CASE.md lists A(26,6,11) >= 12222 (row 12). The main tree (14696 entries, not truncated) has one file for this cell, known-knowns/bigger-codes/codes/A26_6_11_12222.txt. known-knowns/constant-weight-codes/ has nothing for it. GitHub issue search for "A(26,6,11)" returned 8 results and for "A(26,6,15)" the same 8: #1276 (12335, closed), #1316 (12504, closed), #1364, #1384, #1396, #1425, #1439, #1445. The pulls API (newest 100, #1346 to #1447) shows no other claim on the cell.

| PR | author | opened (UTC) | state | size by my checker | sha256 of object | shared with object (as written / one file reversed) |
|---|---|---|---|---|---|---|
| #1364 | Denys Piven | 2026-12-07T20:39:27Z | closed 2026-12-10, draft, not merged | 12544 (not downloaded) | | |
| #1384 | Denys Piven | 2026-12-08T07:19:09Z | closed 2026-12-10, draft, not merged | 12723 (not downloaded) | | |
| #1396 | masoud-al | 2026-12-09T09:13:53Z | open, draft | 12724, VALID | 64163152...edf18d7 | 9098 / 24 |
| #1425 | Benjamin Meadows | 2026-12-11T00:09:24Z | open, draft | 12726, VALID | 3156e8ed...0bd1df7 | 12397 / 27 |
| #1439 | Denys Piven | 2026-12-12T11:11:56Z | open, draft | 12727, VALID | 9bdf29da...700584f5a1 | 25 / 9045 |
| #1445 | Benjamin Meadows | 2026-12-12T22:18:58Z | open, draft | 12728, VALID | 43f8fbcb...4f519161 | 12434 / 27 |

I downloaded each object once, from the head commit of the pull request's branch; all four requests returned HTTP 200. #1439 writes its words in the reverse coordinate order of the others, so the 9045 figure is the like-for-like count. #1364 and #1384 each carry the closing comment "Superseded by #1396 (a larger code for the same cell)." The #1396 code has exactly the words of the table's 12724H code (12724 shared).

Credits in the package: the authors, dates, sizes and states of all six pull requests match the API. The description of #1364 matches its text: it observed that the hosted 12504-word code admits the word 001F003F, and it reached 12544 by ruin and recreate with an independent-set re-solve. I checked that observation myself on the hosted a26.6.11.12504H (HTTP 200, sha256 3a9312aa...eef58c130, valid, 12504 words): the word 001F003F has distance 6 to the code, and an exhaustive count finds exactly one addable word, that same word. The package's other share counts (9098 with 12724H, 10125 with 12504H, 12434 with #1445, 12397 with #1425, 9045 with #1439) all match my counts.

The statement that the codes of #1425 and #1445 are earlier states of the package's own run is consistent with the evidence. The #1425 object's header line reads `--seed 4 --rounds 9751 ... round 9751 M=12726`, and the #1445 header reads `--seed 4 --rounds 18662 ... round 18662 M=12728`. how-we-built-it/logs/original-rr-seed4-run.log has `IMPROVE round 9751 M 12726` and `IMPROVE round 18662 M 12728`. how-we-built-it/rebuild.sh pins the stage-3 output to sha256 43f8fbcb..., the sha256 of the #1445 object, and logs/rebuild-run.log reports that hash. The seed-7 log starts at `start M 12728` and has `IMPROVE round 18105 M 12729`. #1445 and #1425 share 12510 words. I did not re-run the search.

## 5. Local lists

known_bars.tsv: 9 rows for 26-6-11, the largest being 12728 (the #1445 branch, listed there as a pending pull request); no rows for 26-6-15. known_hashes.tsv: 195 rows for 26-6-11, the largest being 12504; none for 26-6-15. The object's canonical hash 5551d636... is not listed (grep count 0).

## 6. Derived codes

(a) Neighbouring hosted codes, each downloaded once (all HTTP 200):

- a25.6.11.8761H: valid, 8761 words. Appending a 0 gives 8761.
- i25.10a (orbit format, 6600 words): valid once characters are read as points numbered from the right. Appending a 1 gives 6600.
- a27.6.11.19344H: valid. Shortening (keep the 0s at one coordinate, delete it) gives between 11440 and 11466 depending on the coordinate; the largest is 11466.
- a27.6.12.24921H: valid. Shortening (keep the 1s) gives 11076 at every coordinate.

The largest derived code is 11466, which matches the largest shortening listed in known_hashes.tsv.

(b) A C program (standard library) on a Linux x86-64 machine enumerated all 7726160 weight-11 words of length 26 and counted those at distance at least 6 from every code word. Mutation check: the 12728-word code with one word removed gave `addable=1`, and that one word was the removed word. Results:

```
c12724 code_words=12724 words_enumerated=7726160 addable=0
c12726 code_words=12726 words_enumerated=7726160 addable=0
c12727 code_words=12727 words_enumerated=7726160 addable=0
c12728 code_words=12728 words_enumerated=7726160 addable=0
c12729 code_words=12729 words_enumerated=7726160 addable=0
c12504 code_words=12504 words_enumerated=7726160 addable=1
```

The 12728-word code of #1445 and the 12727-word code of #1439 are both maximal: no word can be added, so the largest addable set is 0 and neither gives 12729 or more trivially. The same holds for the table's 12724-word code and the 12726-word code of #1425. The 12504-word code gives 12505, which matches the observation in #1364.

(c) Other trivial routes. The complement cell is the same cell. The older hosted codes for this cell (11660 group code, 12206, 12222, 12225, 12335, 12504) are all smaller, and the gs average is 11868. Lengthening and shortening from the A(27,6,15) and A(25,6,14) mirrors give the same sizes as in (a). None reaches 12729.

## Problems found

None that affect novelty. One minor point of wording: README.md says Echols and Lysenstoen "list no value for this cell above 12504". In fact neither lists any value for this cell. That is true as stated but understated.

## Reasoning

The largest value found or derived for A(26,6,11) = A(26,6,15) from every source is:

- the table: 12724
- the papers: none
- other public sources: 12727 (Piven's repository and site)
- claims in the repository: 12728 (#1445, open)
- trivial derivations: 11466, plus 0 addable words to the 12724, 12726, 12727 and 12728 codes

12729 is strictly greater than all of these and below the upper bound 42017. The object is valid by my own checker, and its canonical hash is not among the known hashes. The 12728-word code it extends is a claim by the same contributor, from the same search run, and is not published in the table.

pass: true
