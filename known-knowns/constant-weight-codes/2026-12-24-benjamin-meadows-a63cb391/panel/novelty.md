# NOVELTY verdict: constant-weight-codes, cell A(25,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-24T04:01:01Z

## Object checked

I wrote my own checker (my scratch folder, cw.py) from the definition before looking at the claimant's checker, and I did not use verify-it-yourself/ at any point. It runs two independent tests: (1) the subset test, which says two weight-11 words are at distance below 6 exactly when they share 9 ones, so no 9-subset of a support may occur in two words; (2) a full pairwise popcount over all pairs.

- object/A-25-6-11-8867words.txt: sha256 a63cb391d77a928f7c4f16acac1d08cb2a540c4bb80319ce649b5c1aa5ff4c79 (matches INDEX.csv)
- 8867 words, 8867 distinct, every weight 11, subset test passes, 39307411 pairs checked, minimum distance 6.
- Canonical hash (the known_hashes.tsv convention): c3184e45d4dc3d188760d25b609e693782a2b9efc3da4320d6c1402a3fea72d4. To confirm I implemented the convention correctly, I ran it on the Zenodo 8720-word code and got 35a5c3c4..., which matches that code's row in the list.
- Free words (on a Linux x86-64 machine, with my own C program run on all 4457400 weight-11 words): 0 weight-11 words can be added to the object, so it is maximal.

## 1. Brouwer's table

`curl` at 2026-12-24T03:49:32Z: HTTP 200, Date Thu, 24 Dec 2026 03:49:33 GMT, Last-Modified Mon, 21 Dec 2026 20:43:07 GMT, Content-Length 133813, sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf.

A(n,6,w) lower bounds read from the page (upper bounds after the dash):

| n \ w | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|
| 23 | 2331-5819 | 3008-7521 | 3650 Piv-7953 | (mirror w=12 not printed) | |
| 24 | 3080 BHLÖ-8432 | 4301 Moe-12186 | 5376 BHLÖ-14682 | 5716 Mi-15906 | |
| 25 | 4260 sb-12620 | 6600 BHLÖ-19037 | **8817 Smi-24630** | 9915 Piv-30587 | (not printed) |
| 26 | 5998 Piv-16122 | 9025 Dz-28893 | 13887 Smi-42017 | 15754 Smi-50169 | 16378 Piv-61174 |
| 27 | 8326 Ali-23673 | 13338 Dz-43529 | 19344 Ol-66078 | 24921 Hor-84573 | 28134 Hor-91079 |

- Cell A(25,6,11): `8817 Smi - 24630`, linked to cwc/d6/a25.6.11.8817H. The n=25 row stops at w=12, so the page has no separate entry for the mirror cell A(25,6,14). It equals A(25,6,11) by complementation, so its bound is the same 8817.
- Reference for the label: "Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes."
- Note on this cell: the text says "Several of the above ugly codes were obtained by polishing a nice group code. For example, A(25,6,11) >= 8125 (g)" and links cwc/d6/i25.11. I found no other note on the cell.
- 8867 > 8817 and 8867 <= 24630.

## 2. arXiv

- Echols, arXiv:2608.13906 (PDF HTTP 200): I parsed all 124 table rows. Its d=6 rows are (20,6,8), (21,6,5), (22,6,8), (30,6,6), (34,6,6), (35,6,6), (43,6,5), (44,6,5), (54,6,5), (55,6,5), (56,6,5), (58,6,5), (59,6,5). The only rows with n=25 are (25,10,12) and (25,8,11). It has no value for A(25,6,11) or A(25,6,14).
- Lysenstoen, arXiv:2607.19550 (PDF HTTP 200): covers A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8). It has no value for this cell.
- arXiv API search (HTTP 200; abstracts and titles containing "constant-weight" or "constant weight code", newest first, 60 results back to 2026-07-21). I read the full text of the relevant papers from 2025 and 2026: 2611.24958 (Iskandar, thirteen codes, d=6 only (29,6,5)), 2610.24025 (Dzoba, A(n,6,w) cells with n=24,27,28,29) and 2610.10973 (G-invariant Erdős–Hanani). None lists A(25,6,11) or A(25,6,14). The other hits (2612.26472 on nonbinary MDS-like codes, kissing numbers, upper-bound papers) do not concern this cell.

## 3. Other public sources

- DenysPiven/constant-weight-codes: codes/d6 holds a25.6.11.8734 and a25.6.11.8761, and nothing for 25.6.14. Its 30 most recent commits (to 2026-12-22) and all 4 of its pull requests (none on this cell) add nothing for it. Its site data (records.json, table.json) lists 8734 and 8761, and the table cell 8817 Smi.
- masoud-al: 27 repositories. In the constant-weight-codes fork, codes/d6 holds the same 8734 and 8761. In the V3R1T4S fork, all 7 claim branches are on other cells (A(27,6,9), A(24,4,5), A(25,4,6), A(26,6,11), A(26,6,12) twice, A(27,6,9)).
- Musab-Banat/constant-weight-codes-records: codes/ holds 33 code files, none for n=25 d=6.
- Warren Smith: the GitHub user search for "Warren Smith" found the account warrensmith-omega. Its mathematical-constructions repository checks only A(28,10,7) >= 40 and A(28,10,10) >= 225, and its profile README lists no d=6 code. omegaprotocol.org/cases/ has no d=6 case. A web search turned up nothing larger for this cell. I found no published Smith code for this cell other than the table's 8817.
- verifyhash/coding-theory-records: 54 release folders. The only constant-weight one is 185-record-constant-weight-code-a28-8-11-3879.
- Zenodo: a search for "constant weight code" with a 2026 publication date returned 11 records, none with a file for this cell. Record 25421299 (94 improvements, v1.3 zip) holds no 25-6-11 file. The record at doi 10.5281/zenodo.23776838 holds a25.6.11.8720H; I downloaded it and checked it: 8720 words, valid.
- GitHub code search: "A(25,6,11)" returns only V3R1T4S files and copies of the table. Searching paths for "a25.6.11" finds Piven's 8734 and 8761; a mirror of the table archive with 8697H, 8698H, 8718H, 8720H, 8733H and 8761H; and a seed file a25.6.11.8697.txt. The largest is 8761.

## 4. V3R1T4S

- TROPHY_CASE.md: row 8, A(25,6,11) >= 8718.
- All 398 INDEX.csv files under known-knowns/ on main (all fetched, all HTTP 200): the only row for this cell is in known-knowns/bigger-codes/INDEX.csv, value 8718.
- The unauthenticated GitHub REST issue search returned 403 (API rate limit) for all four queries, so I did not retry it. I ran the four searches instead as authenticated pull-request searches. "A(25,6,11)" and "25,6,11" each return the same 9 pull requests. Four of them are on this cell: #437, #567, #1371 and #1545. The other five are A(26,6,11) claims. "A(25,6,14)" and "25,6,14" return #437, #1371 and #1545. The issue search tool rejected the literal query (422), and the plain-word query "constant weight code 25 6 11 OR 25 6 14" returned 0 issues.

| PR | title value | state | object | size, my check | shared with object | shared, coordinates reversed |
|---|---|---|---|---|---|---|
| #1545 | 8847 | open, draft | head commit 0a8c8cb, sha256 d30b5724... | 8847, valid (39130281 pairs, min distance 6) | 8444 | 21 |
| #1371 | 8761 | open, draft | head commit 9f10a43, sha256 00948243... | 8761, valid (min distance 6) | 0 | 25 |
| #567 | 8734 | open, draft | head commit a99d43b, sha256 f9f28061... | 8734, valid (min distance 6) | 0 | 24 |
| #437 | 8720 | closed 2026-11-03, not merged | (not downloaded) | 8720 | | |

The 8444 words shared with #1545 fit the stated lineage: #1545 is the package's stage-2 output, by the same contributor, and this claim supersedes it. My curl status line for the #1545 download was not captured, but the file's sha256 matches the value that pull request states.

## 5. Local lists

- known_bars.tsv, 25-6-11: the largest value is 8733 (the table's former a25.6.11.8733H). There is no 25-6-14 row.
- known_hashes.tsv, 25-6-11: 293 rows, largest 8733. The object's canonical hash c3184e45... is not listed.

## 6. Derived codes

(a) Hosted neighbour codes, each downloaded once (all HTTP 200) and checked valid with my checker:

| source | words | derived A(25,6,11) |
|---|---|---|
| a24.6.10.4301H, append 1 | 4301 | 4301 |
| i24.11a (group code; base words read with character i = coordinate n-1-i, the only reading that gives 5376 words at distance 6), append 0 | 5376 | 5376 |
| a26.6.11.13887H, shorten (keep 0), best coordinate | 13887 | 8672 (coordinate 0) |
| a26.6.12.15754H, shorten (keep 1), best coordinate | 15754 | 8423 (coordinate 0) |

The complemented routes to the mirror cell A(25,6,14) give the same counts.

(b) The hosted 8817-word code: an exhaustive count over all 4457400 weight-11 words found 0 addable words, so 8817 is maximal.

(c) Other derivations:
- The 8672-word shortened code has 13 free words. The exact maximum addable set is 11 (all 2^13 subsets checked), giving 8683.
- The hosted 8125-word group code i25.11 has 10575 free words. The greedy fill adds 490, giving 8615. An upper bound from counting 9-subsets allows at most 3691 additions, so it does not exclude 8867, but reaching 8867 would need 742 independent free words. That is a search, not a trivial derivation.
- Union of the n=24 codes as written (i24.11a with 0 appended, a24.6.10.4301H with 1 appended): the exact largest compatible union (bipartite, size minus maximum matching) is 5762.
- Complementation only maps the cell to its mirror at the same size.

Every value found or derived is below 8867. The largest are 8847 (#1545, superseded by the same contributor), 8817 (table) and 8761 (#1371, the largest claim by another contributor).

## Problems found

None that affect novelty. Two limits on the search itself:
- The unauthenticated REST issue search was rate-limited (403). The pull-request search ran authenticated, and the issue search found no issues.
- I could not compare the package's stage-1 8125-word code with the table's i25.11, because the package does not include it. They have different free-word counts (28400 stated versus 10575 measured), so they are different codes. This is outside the novelty of the final M.

## Reasoning

8867 is strictly greater than the table bound 8817 for A(25,6,11), and so for its mirror A(25,6,14). It is greater than every value in the two named arXiv papers (neither lists the cell) and in the newer papers I read, and greater than every public code I found (largest 8761). It is also greater than every code I derived from hosted neighbours (largest 8683 from shortening and filling). It exceeds every claim in the repository: 8847, 8761, 8734 and 8720, plus the trophy value 8718. It does not exceed the upper bound 24630. Its hash is not in the local list. The object is a valid code by two independent checks.

pass: true
