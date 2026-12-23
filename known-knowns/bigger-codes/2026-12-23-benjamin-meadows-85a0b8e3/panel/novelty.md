# NOVELTY verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-23T10:12:51Z

## Object

- object/A-26-6-11-13926words.txt, sha256 `85a0b8e3e58624b2f67326524b0a873bd252dfe93c48fa65fe7a067cbabde1a4` (matches INDEX.csv).
- I wrote my own checker from the definition before looking at anything in verify-it-yourself/ (I did not open that folder at any point). Words are read as ints, bit j = character j. The checker checks weight 11, length 26 and distinctness, then the exact criterion: for weight-11 words, distance < 6 holds exactly when two words share 9 or more ones, so every 9-subset of the ones of every word must be distinct. A separate plain all-pairs popcount loop is a cross-check.
- Result: 13926 words, all weight 11, all distinct, 9-subset test `True ok`, brute-force minimum distance over all pairs `6`. The same check was repeated in C on a Linux x86-64 machine (`code size 13926 brute-force min distance 6`).
- Mutation check of my checker: a planted distance-2 word, a planted distance-4 word, a wrong-weight word and a duplicate were each rejected, and the clean code was accepted.
- 13926 <= 42017 (the upper bound): the size does not exceed the upper bound.

## 1. Brouwer's table

- `curl` of https://aeb.win.tue.nl/codes/Andw.html at 2026-12-23T10:03:02Z: HTTP 200, Date `Wed, 23 Dec 2026 10:03:03 GMT`, Last-Modified `Mon, 21 Dec 2026 20:43:07 GMT`, Content-Length 133813, sha256 `c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf`.
- A(n,6,w) table as I read it, w = 10, 11, 12, 13:
  - n=24: 4301 Moe-12186 | 5376 BHLÖ-14682 | 5716 Mi-15906 | (no entry)
  - n=25: 6600 BHLÖ-19037 | 8817 Smi-24630 | 9915 Piv-30587 | (no entry)
  - n=26: 9025 Dz-28893 | **13887 Smi-42017 Mo** (link cwc/d6/a26.6.11.13887H) | 15754 Smi-50169 S | 16378 Piv-61174
  - n=27: 13338 Dz-43529 | 19344 Ol-66078 KKT | 24921 Hor-84573 KKT | 28134 Hor-91079 KKT
  - n=28: 19227 Hor-63756 | 29484 Nu-104230 KKT | 40237 JX-142117 | 49510 JX-164219 KKT
- Mirror cell A(26,6,15): the table lists only w <= n/2 (the n=26 row ends at w=13), so A(26,6,15) = A(26,6,11) by complementation and has the same bounds, 13887-42017. There is no separate entry larger than that.
- Notes on this cell: the Mo reference (Mounits, Etzion and Litsyn, Adv. Math. Commun. 1 (2007)) shows A(26,6,11) <= 42017. The "polished group codes" note lists A(26,6,11) >= 11660 (g, file i26.11). The gs-partition note gives an average class of C(26,11)/651 = 7726160/651, about 11868. Both are below 13926.
- Label entry: "Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes."

## 2. arXiv

- arXiv:2608.13906 (Echols, v1 14 Aug 2026): the only d=6 cells in its table have w = 5, 6 and 8, and its only n=26 entries have d = 8 or 10. It has no value for A(26,6,11) or A(26,6,15).
- arXiv:2607.19550 (Lysenstoen, v1 21 Jul 2026): it covers A(23,6,10), A(24,6,10), A(23,6,11) and some d=6, w=8 cells. It has no value for A(26,6,11) or A(26,6,15).
- Newer papers: I ran two arXiv API searches (constant-weight in abstract or title; "constant weight codes" plus "bound"), sorted by date, and fetched the relevant 2026 papers: 2611.24958 (thirteen improved codes, cyclic orbit certificates), 2610.24025 (prescribed-automorphism search), 2612.10234 and 2610.10973. None of them gives a value for this cell. 2610.24025 mentions n=26 only for A(26,6,9). There is no arXiv value at or above 13926.

## 3. Other public sources

- DenysPiven/constant-weight-codes: codes/d6 holds a26.6.11 files of 12723, 12724, 12726, 12727, 12741 and 12750 words, and nothing larger. The latest commits (to 2026-12-22, a table sync) add nothing larger for this cell. Its 4 pull requests (#4, #17, #55 = 12724, #64) are all closed. On its site, data/records.json lists only those six files for this cell, and data/table.json has lo 13887, hi 42017, Smi/Mo, linking to the table's 13887 code.
- masoud-al: 6 public repositories (stipcv, graph-codes, aur, diy-rna-pcr, misc, dotfiles-arch). None holds constant-weight codes.
- Musab-Banat/constant-weight-codes-records codes/: no n=26, d=6 file (its only n=26 file is a26.8.12.3111H).
- Warren Smith: a repository search for constant-weight codes found the GitHub user warrensmith-omega (36 public repositories; a profile on his site omegaprotocol.org links to it). Only one repository is about codes, mathematical-constructions (one branch, main). It covers only A(28,10,7) >= 40 and A(28,10,10) >= 225, and points to the table's files. His site's cases page does not mention this cell or 13887. A web search found no other code of his for this cell.
- verifyhash/coding-theory-records releases/: 54 release folders. The only constant-weight one is 185-record-constant-weight-code-a28-8-11-3879, and none is for this cell.
- Zenodo search for "constant weight code" (12 hits): no 2026 record names A(26,6,11) or A(26,6,15).
- GitHub code search for "A(26,6,11)" (41 results) and for a26.6.11 in file paths (19 results). The results were copies of the table, the V3R1T4S claim packages, the Piven files above, older table files in a mirror (12206 to 12724), and one 12206-word seed file. Nothing has 13926 words or more.
- A papex.org page for this cell does not exist (HTTP 404).

## 4. V3R1T4S repository

- TROPHY_CASE.md row 12: A(26,6,11) >= 12222.
- INDEX.csv files on main that name this cell: known-knowns/bigger-codes/INDEX.csv (12222), 2026-12-10-benjamin-meadows-3156e8ed (12726) and 2026-12-13-benjamin-meadows-5c2342dc (12741). The maximum on main is 12741.
- GitHub searches (one request each) for "A(26,6,11)", "A(26,6,15)", "26,6,11" and "26,6,15" gave 13, 12, 13 and 12 results. All were pull requests, and there were no issues. The claims on this cell, with state as read now:
  - #1276: 12335, closed
  - #1316: 12504, closed
  - #1364: 12544, closed
  - #1384: 12723, closed
  - #1396: 12724, open draft
  - #1425: 12726, merged 2026-12-14
  - #1439: 12727, closed
  - #1445: 12728, closed
  - #1448: 12729, closed
  - #1460: 12741, merged 2026-12-16
  - #1517: 12750, closed 2026-12-22, not merged
  - #1544: 13920, open draft, not merged
  - #1509 is about another cell (A(28,8,11)).
- #1544 object, taken from the head commit 38b8fe0c... of its head branch claim/2026-12-23-benjamin-meadows-1db9969f: sha256 `1db9969f...`, 13920 words, valid with my checker. It shares 13185 words with the object as written and 28 with coordinates reversed.
- #1517 object, taken from the head commit 152361bd...: sha256 `1c261257...`, 12750 words, valid. It shares 23 words with the object as written and 16 reversed.
- Ancestry. how-we-built-it/logs/original-orb-run.log starts from "start code 13887 words" (15 full G-orbits) and ends at 21 orbits, 13135 words. logs/original-rr-seed202-run.log starts from "start M 13135", fills to 13854, and ends "RESULT start 13135 best 13926 rounds 20000". Neither log has any input other than the 13887-word code, so the statement that #1544's code is not an ancestor is consistent with the logs. The object and #1544 share 13131 words that are also in the 13887-word code, plus 54 words that are not in it. That is plausible for two searches from the same start code, and it does not contradict the logs.
- Overlap with the hosted 13887-word code (hex expanded to 26 binary digits, most significant digit first = coordinate 0): 13163 shared as written, 28 reversed, 763 object words not in it, 724 of its words not in the object. These match README.md.

## 5. Local lists

- known_bars.tsv: the largest value for 26-6-11 is 12729 (PR #1448). There is no 26-6-15 row.
- known_hashes.tsv: 195 rows for 26-6-11, the largest 12504. My set-hash function reproduces the listed hash for the table's 27-6-11 19344-word code. The object's set hash `7fab5a9072a04d69...` is not listed, and neither is the 13887-word code's (`f6ae260c...`). The lists date from 2026-12-16, which is why steps 3 and 4 above were needed.

## 6. Derived codes

Hosted files, each downloaded once, HTTP 200, each valid with my checker:
- i25.10a: 6600 words (orbit file; a row character k is coordinate n-1-k)
- a25.6.11.8817H: 8817 words
- a27.6.11.19344H: 19344 words
- a27.6.12.24921H: 24921 words
- a26.6.11.13887H: 13887 words, sha256 `a4e03c8a...`

(a) Lengthening and shortening:
- A(25,6,10) with a 1 appended: 6600 (any insert position)
- A(25,6,11) with a 0 appended: 8817
- A(27,6,11), words with 0 at coordinate i, then deleted: at most 11466 (i=8; range 11440 to 11466)
- A(27,6,12), words with 1 at coordinate i, then deleted: 11076 at every i

(b) A C program run on a Linux x86-64 machine enumerated all 7726160 = C(26,11) weight-11 words. It counted those at distance >= 6 from every word of the 13887-word code: **0 addable**. As a control, the same code with one word removed gave exactly 1 addable word (the removed one). The same count on the object also gave 0, so the object is maximal by single-word addition.

(c) The union of the two lengthened n=25 codes (weight 11 with a 0 and weight 10 with a 1 appended), taking the largest compatible subset exactly with a bipartite maximum matching (König): 9426 as hosted, 9421 with one code reversed. The polished group code i26.11 has 11660 words and the gs-partition average is about 11868. All are below 13926.

## Problems found

None.

## Reasoning

The largest value I found or derived for this cell is 13920 (open draft PR #1544, same contributor, not an ancestor of the object according to the logs). After that come the table's 13887 (Smith), which no single word can extend, the repository's other claims (at most 12750) and the trivial derivations (at most 11868). The papers, Zenodo, the named repositories and Smith's own public pages list nothing at or above 13926. 13926 is strictly greater than every one of these values and does not exceed the upper bound 42017. The object's word set is not in either hash list, and it differs from the 13920-word and 13887-word codes in 741 and 763 words respectively.

pass: true
