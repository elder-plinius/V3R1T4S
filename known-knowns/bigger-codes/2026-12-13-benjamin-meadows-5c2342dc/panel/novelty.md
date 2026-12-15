# NOVELTY verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-14T04:57:14Z

## Object under review

- object/A-26-6-11-12741words.txt, sha256 `5c2342dce5c2c8fb86db41ae6841d574fef65822d316d875609031ca835bd207` (matches INDEX.csv). The review brief names the object as "A-26-6-11-12734words.txt". The package holds no such object file: its object is the 12741-word file above, and the 12734-word file is how-we-built-it/start-12734words.txt, the input to the rebuild. The brief's claim line also reads "A(26,6,11) >= 12741". I reviewed the 12741-word object.
- I wrote my own checker from the definition before I opened verify-it-yourself/. It is a Python script plus a C program in my scratch folder. Result: 12741 words, all distinct, all of weight 11, and all 81160170 pairs checked. Distance histogram: 6:987426, 8:4592201, 10:14722437, 12:24490660, 14:22036202, 16:11156471, 18:2815084, 20:345873, 22:13816. Minimum distance is 6.
- The C checker uses a second method: for each word it looks up every weight-11 word at distance 2 or 4. It found 0 close pairs in the object. Mutation check: a copy with one word replaced by a word at distance 4 from another word was rejected (8 ordered close pairs found; the all-pairs method found minimum distance 4).
- Sorted-word-set hash, in the convention of the reference list: `f3dca3574c98f758aa58b92ef05865bd264826b71e1ed4b169cd9d165afea4f1`.

## 1. Brouwer's table

- One curl request, made at 2026-12-14T04:47:32Z. HTTP 200. Date: Mon, 14 Dec 2026 04:47:33 GMT. Last-Modified: Sun, 13 Dec 2026 21:22:48 GMT. Content-Length: 133358. sha256 `0732e366413fd984c2373c35e1cb0a4c98d205b5e319e1845c3d7c24b054d39d`. This is byte-identical to the page in the-record-we-beat/RECORD.md: same sha256, same Last-Modified, same ETag.
- A(n,6,w) for n = 24 to 28 and w = 10 to 13, as I read them in the page source:
  - n=24: w=10 4301 (Moe), w=11 5376 (BHLÖ), w=12 5716 (Mi); the row ends at w=12.
  - n=25: w=10 6600 (BHLÖ, orbit file i25.10a), w=11 8761 (Piv), w=12 9915 (Piv).
  - n=26: w=10 9025 (Dz), **w=11 `<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>`**, w=12 15128 (Sma), w=13 16378 (Piv).
  - n=27: w=10 13338 (Dz), w=11 19344 (Ol), w=12 24921 (Hor), w=13 28134 (Hor).
  - n=28: w=10 19227 (Hor), w=11 29484 (Nu), w=12 40237 (JX), w=13 49510 (JX).
- Mirror cell: the table lists only w <= n/2, so A(26,6,15) is the same entry: lower bound 12724, upper bound 42017.
- Notes in the d=6 section about this cell: one only, "A(26,6,11) ≥ 11660 (g)", a polished group code (i26.11). That is below 12724.
- Label references: "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes." The Mo label is the Mounits, Etzion and Litsyn paper on upper bounds via association schemes and linear programming.
- The hosted code a26.6.11.12724H (HTTP 200, Last-Modified Thu, 10 Dec 2026 15:34:08 GMT, sha256 `b83cad4c…ad59b`) checks valid with 12724 words. The object shares 9051 words with it, as the package states.

## 2. arXiv

- arXiv:2608.13906 (Echols): Table 1 lists 124 cells. Its d=6 entries are w = 5, 6 and 8 only. There is no A(26,6,11) or A(26,6,15) entry.
- arXiv:2607.19550 (Lysenstoen): the cells it mentions are A(18,6,5/6/8/10), A(23,6,10/11), A(24,6,8/10/12) and A(25..28,6,8). Nothing for this cell.
- arXiv API search, newest first (abstract contains "constant weight" and code*). The 2025-2026 papers on lower bounds are 2611.24958, 2610.24025, 2603.00174 and 2610.10973. None contains a (26,6,11) or (26,6,15) entry. 2610.24025 lists A(27,6,12) ≥ 24804, which is below the table's 24921. arXiv:2611.00173 (Chang) is about upper bounds.

## 3. Other public sources

- github.com/DenysPiven/constant-weight-codes, codes/d6/: holds a26.6.11.12723, .12724 and .12727. The 12727 file is the same word set as the object of #1439 once one of the two is read with its coordinates reversed. Its only pull request on this cell is #55 (12724, closed).
- The site's data/records.json lists 12723, 12724 and 12727 for this cell. Its data/table.json gives 12724-42017. The maximum from this source is 12727.
- masoud-al public repositories: the forks constant-weight-codes (codes/d6 holds a26.6.11.12723 only, last push 2026-12-09) and V3R1T4S. Nothing above 12724.
- github.com/AlexOnGidhup/improved-code-bounds: 146 paths, all covering codes, packing codes, ternary constant-weight codes and DNA codes. No binary A(26,6,11) file.
- Zenodo record 24708014 (Carder, 2026-12-01): 15 codes for d=6 and d=8. For d=6 they are A(24,6,8), A(25,6,8), A(27,6,8), A(28,6,8), A(29,6,8), A(30,6,6) and A(49,6,6). Nothing for this cell.
- Zenodo search. My first two requests returned HTTP 400 because my page size was too large ("Page size cannot be greater than 25"). With size 25, the search for the cell strings returned total 0. A search for "constant-weight codes" returned 55 records; none of the 25 newest mentions this cell.
- GitHub repository search for "constant-weight codes" returned 35 repositories. I listed the file trees of six relevant ones: thibaud360, owhs, jboisclair1, Calera-Labs bt011, AK-Khan02 and Alphoenixx. None has a 26-6-11 or 26-6-15 file.
- Maximum value found in public sources: 12727.

## 4. Repository claims (V3R1T4S)

- Main branch: TROPHY_CASE.md has A(26,6,11) ≥ 12222 only. known-knowns/bigger-codes/INDEX.csv lists 12222 (codes/A26_6_11_12222.txt). known-knowns/constant-weight-codes/ has no folder for this cell (the full main tree was not truncated).
- Pull requests found by searching "A(26,6,11)" and "A(26,6,15)" (9 results each, the same set): #1276 (12335, closed), #1316 (12504, closed), #1364, #1384, #1396, #1425, #1439, #1445 and #1448.
- States and authors from the pulls API (states as of 2026-12-15T15:20:18Z):
  - #1364: Denys Piven, opened 2026-12-07, closed 2026-12-10, 12544.
  - #1384: Denys Piven, opened 2026-12-08, closed 2026-12-10, 12723.
  - #1396: masoud-al, opened 2026-12-09, open (draft), 12724.
  - #1425: Benjamin Meadows, opened 2026-12-11, merged 2026-12-14T13:41:56Z, 12726. It is the previous best for this cell in the repository; the object exceeds it by 15 words and the table by 17.
  - #1439: Denys Piven, opened 2026-12-12, open (draft) as of 2026-12-15T15:20:18Z, 12727.
  - #1445: Benjamin Meadows, opened 2026-12-12, closed 2026-12-13T17:26:56Z, 12728.
  - #1448: Benjamin Meadows, opened 2026-12-13, closed without merging on 2026-12-14T05:19:06Z (as of 2026-12-15T15:20:18Z), 12729.
- I downloaded each object once, from the head commit of its pull request. Each checked valid with my checker, at the claimed size. The last column is the number of words shared with the object:
  - #1396: sha256 `6416315…`, 12724 words, shares 9051. Same word set as the table's 12724H.
  - #1425: sha256 `3156e8ed…`, 12726 words, shares 12021.
  - #1439: sha256 `9bdf29da…`, 12727 words, shares 26 as written and 9002 with one file's coordinates reversed. #1439 is written in the reversed convention: it shares 24 words with 12724H as written and 12448 reversed.
  - #1445: sha256 `43f8fbcb…`, 12728 words, shares 12044.
  - #1448: sha256 `cd966cf3…`, 12729 words, shares 12160.
- Credits check: the README and RECORD.md give authors, opening dates, sizes and states that match the API.
- #1364 credit check. I downloaded the old hosted 12504H once (still served; its hash prefix 040e3bc1 matches the reference list). The word 001F003F has weight 11 and minimum distance 6 to all 12504 words, so the observation credited to #1364 holds. The description of #1364's method in the package matches #1364's own text: words matching a random coordinate pattern are removed and the region is re-solved as a maximum independent set problem. The object shares 10025 words with 12504H, as stated.
- "Earlier states of our own runs" check. These are consistent with the objects and the logs:
  - The header of the #1425 object reads "--seed 4 --rounds 9751 … M=12726", #1445 reads "--seed 4 --rounds 18662 … M=12728", and #1448 reads "--seed 7 --rounds 18105 … M=12729".
  - logs/original-rr-seed4-run.log first reaches 12726 at round 9751 and 12728 at round 18662. logs/original-rr-seed7-run.log reaches 12729 at round 18105.
  - logs/stage5-replay-run.log starts from sha256 cd966cf3…, the #1448 object, and ends at the 12734-word start file, sha256 5c0e1801…, which matches how-we-built-it/start-12734words.txt.
  - The overlaps fall as you go back along the chain: 12311 with the 12734 code, 12160 with #1448, 12044 with #1445, 12021 with #1425, 11813 with #1448's 12717 start code.
  - The overlap with #1439, another contributor's independent line, is much lower: 9002.

## 5. Local reference lists

- known_bars.tsv, cell 26-6-11: values 12504, 12544, 12548, 12723, 12724 (twice), 12726, 12727, 12728 and 12729. The largest is 12729 (#1448). There is no 26-6-15 entry.
- known_hashes.tsv, cell 26-6-11: 195 rows. The largest M is 12504 (the hosted 12504H itself).
- I confirmed my hash convention against this list: my shortenings of a27.6.11.19344H at coordinates 18, 21 and 24 reproduce the listed hashes 6b1c60fe…, 60f7e98d… and 793088c5….
- The object's hash f3dca357… is not listed in either file, and neither is its file sha256 (grep count 0).

## 6. Derived codes

(a) Lengthening and shortening, with each hosted file downloaded once. All four check valid: i25.10a expands under its group to 6600 words (point p is character 24-p), 8761H has 8761, 19344H has 19344 and 24921H has 24921.
- A(25,6,10), append a 1: 6600.
- A(25,6,11), append a 0: 8761.
- A(27,6,11), shortened on 0 at the best coordinate: 11466. Sizes over all 27 coordinates range from 11440 to 11466.
- A(27,6,12), shortened on 1: 11076 at every coordinate.
- The other two lengthenings give weight 10 or 12, not 11, and so do the other two shortenings.

(b) Words that could be added. I ran an exhaustive count over all 7726160 weight-11 words with a C program on a Linux x86-64 machine. Result: 0 addable words for #1448 (12729), 0 for #1439 (12727) in either coordinate convention, and 0 for the object. All three codes are maximal, so neither #1448 nor #1439 gives anything above its own size by adding words.
- Sanity checks on the same program: #1448 with one word removed has exactly 1 addable word. The object with 3 words removed has 4 addable words, of which at most 3 fit together (exact search), so it returns to 12741.

(c) Unions. For two codes A and B, the largest code inside A ∪ B is |A ∪ B| minus a maximum matching of the conflict graph between A\B and B\A. I computed it exactly (Hopcroft-Karp). Results:
- All pairs among the table's 12724 code and the codes of #1425, #1439 (both conventions), #1445 and #1448: at most 12729.
- Two lengthened A(25) codes together: 9412.
- Combinations of the two shortened A(27) codes and the lengthened codes: at most 11466.
- No trivial derivation from published or claimed codes reaches 12741. The largest value from any source or derivation is 12729.

## Problems found

- None that affect novelty.
- Minor: the review brief names the object file as A-26-6-11-12734words.txt, which is not the package's object (see above). The package itself is consistent: its README, INDEX.csv, object file and sha256 all agree on 12741 words.
- The package's own 12734-word input code is not claimed or published anywhere I found. It is smaller than the object in any case.

## Reasoning

- M = 12741. It is strictly greater than every value I found or derived for A(26,6,11) and its mirror A(26,6,15):
  - the table: 12724 (a margin of 17 words);
  - Echols, Lysenstoen and the newer arXiv papers: no value for this cell;
  - other public sources: at most 12727;
  - every claim in the repository: at most 12729; the previous best merged in the repository is #1425, 12726 (a margin of 15 words);
  - the reference lists: at most 12729;
  - lengthening, shortening and union derivations: at most 12729.
- 12741 is also not above the upper bound 42017.
- The object is a valid code by my own checks. Its word set is new: it is not in the hash list, and its largest overlap with any published code is 12160 words.

pass: true
