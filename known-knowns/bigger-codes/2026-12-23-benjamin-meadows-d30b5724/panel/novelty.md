# NOVELTY verdict: constant-weight-codes, cell A(25,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-23T04:39:37Z

## Summary

The object object/A-25-6-11-8847words.txt (sha256 d30b572451758c05d994f3fe980ba3b53961fc22e23f0a85c7e82020defa77f0) is a valid code of 8847 words: length 25, weight 11, minimum distance 6. That is strictly more than every value I found or derived for A(25,6,11) or its mirror A(25,6,14). The largest such value is the table's 8817 (label Smi, Warren Smith). The largest claim in the repository is 8761 (pull request #1371). It is also below the table's upper bound of 24630.

My own checks (scripts in my scratch folder) were written from the definition before I looked at the claimant's checker. I did not use verify-it-yourself/ at all.

## 1. The table (Brouwer, Andw.html)

One plain curl request, made at 2026-12-23T04:24:17Z (from `date -u`):

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Wed, 23 Dec 2026 04:24:18 GMT |
| Last-Modified | Mon, 21 Dec 2026 20:43:07 GMT |
| Content-Length | 133813 (body 133813 bytes) |
| ETag | "20ab5-6632ae7bd20d4" |
| sha256 | c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf |

These values match the claimant's RECORD.md: same sha256, same Last-Modified.

The A(n,6,w) table as I read it, rows n = 23 to 27, columns w = 9 to 13. Cells are lower bound and label, then the upper bound; columns run to w <= n/2.

| n | w=9 | w=10 | w=11 | w=12 | w=13 |
|---|---|---|---|---|---|
| 23 | 2331 Mi - 5819 | 3008 Mi - 7521 | 3650 Piv - 7953 | (not listed, w > n/2) | |
| 24 | 3080 BHLÖ - 8432 | 4301 Moe - 12186 | 5376 BHLÖ - 14682 | 5716 Mi - 15906 | |
| 25 | 4260 sb - 12620 | 6600 BHLÖ - 19037 | **8817 Smi - 24630** | 9915 Piv - 30587 | (not listed) |
| 26 | 5998 Piv - 16122 | 9025 Dz - 28893 | 13887 Smi - 42017 Mo | 15754 Smi - 50169 S | 16378 Piv - 61174 |
| 27 | 8326 Ali - 23673 | 13338 Dz - 43529 | 19344 Ol - 66078 KKT | 24921 Hor - 84573 KKT | 28134 Hor - 91079 KKT |

- The cell in the page source reads `<td><a href="cwc/d6/a25.6.11.8817H">8817</a><sup>Smi</sup>-24630</td>`.
- The mirror cell A(25,6,14) has no entry of its own, because the table lists only w <= n/2. By complement it equals A(25,6,11), so 8817 is the bar for it too.
- The reference entry for the label reads "Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes."
- One other note names this cell. In "Several of the above ugly codes were obtained by polishing a nice group code", the page gives "A(25,6,11) ≥ 8125 g" (hosted as cwc/d6/i25.11). Line 140 of the page mentions A(25,6,10), not this cell.
- Bar to beat: 8817. 8847 > 8817, and 8847 <= 24630.

## 2. arXiv

- arXiv:2608.13906 (Echols). I parsed its HTML full text: 124 table entries, matching the abstract's count. Its d = 6 entries are (21,6,5), (43,6,5), (44,6,5), (54,6,5), (55,6,5), (56,6,5), (58,6,5), (59,6,5), (30,6,6), (34,6,6), (35,6,6), (20,6,8) and (22,6,8). Its only n = 25 entries are (25,10,12) and (25,8,11). Nothing for A(25,6,11) or A(25,6,14).
- arXiv:2607.19550 (Lysenstoen). The full text names A(18,6,5/6/8/10), A(23,6,10), A(23,6,11), A(24,6,8), A(24,6,10), A(24,6,12) and A(25..28,6,8). Nothing for A(25,6,11) or A(25,6,14).
- Newer papers. My one export.arxiv.org API query answered HTTP 429, so I stopped for that URL. I then read two arXiv search listings with seek: "constant-weight codes" (94 results) and "constant weight code lower bounds" (69 results). The 2025-2026 papers on constant-weight lower bounds in those listings are arXiv:2611.24958, 2610.24025, 2603.00174, 2611.03682 (kissing numbers, weight 8) and the two above. I fetched the full HTML texts of 2611.24958, 2610.24025 and 2603.00174 and parsed every A(n,d,w) mention and every table row:
  - 2610.24025 names only n = 23, 24, 26, 27, 28 and 29 cells for d = 6.
  - 2611.24958 has one n = 25 row, which is (25,4,6).
  - 2603.00174 has n = 25 rows only for d = 8 and d = 10.

  None of them gives a value for A(25,6,11) or A(25,6,14).

## 3. Other public sources

- **DenysPiven/constant-weight-codes**
  - codes/d6 (GitHub API, 54 entries) holds a25.6.11.8734 and a25.6.11.8761 (.txt and .json), and nothing larger for this cell.
  - The latest commits run up to 2026-12-22T13:02:49Z ("Sync table from Brouwer's page"); none adds a code for this cell.
  - It has 4 pull requests, all closed, none for this cell.
  - Issue #53 "Claim A(25,6,11)" (closed 2026-12-08) ends with "Best verified size stayed 8,761. No submission."
  - The site denyspiven.github.io/constant-weight-codes (data/table.json and data/records.json) gives the cell as 8817 (Smi) - 24630. It lists records of 8734 and 8761 for this cell.
- **masoud-al** (27 public repositories)
  - masoud-al/constant-weight-codes codes/d6 holds a25.6.11.8734 and a25.6.11.8761 only.
  - The fork masoud-al/V3R1T4S has 7 claim branches. Their head commits concern A(27,6,9), A(24,4,5), A(25,4,6), A(26,6,11), A(26,6,12) (two branches) and A(27,6,9). None is for this cell.
- **Musab-Banat/constant-weight-codes-records**: codes/ has 34 entries and no file for A(25,6,11) or A(25,6,14).
- **Warren Smith (label Smi)**
  - A GitHub user search for "Warren Smith" returned 31 accounts. Among them is warrensmith-omega, named "Warren Smith", whose repository mathematical-constructions says Brouwer's table credits him as Smi.
  - All 53 of his public repositories were listed. The only coding-theory one is mathematical-constructions, which holds checkers for A(28,10,7) ≥ 40 and A(28,10,10) ≥ 225 (7 files, no code files). His profile README lists N(5,5,5), N(6,5,5), N(8,5,5), A(28,10,10) and A(28,10,7) only.
  - His site's cases index (omegaprotocol.org/cases/) lists one coding case, a28-10-7, and nothing for n = 25.
  - A web search for "Warren Smith" with constant-weight code A(25,6,11) found nothing beyond Brouwer's page.
  - Result: no public Smith code for this cell other than the hosted 8817.
- **verifyhash/coding-theory-records**: 54 release folders. The only constant-weight one is 185-record-constant-weight-code-a28-8-11-3879, so nothing for this cell.
- **Zenodo**
  - Record 23776838 (Olivier, 2026-10-29) lists A(25,6,11) 8718 -> 8720 and holds file a25.6.11.8720H.
  - Record 23570164, which the web search surfaced, redirects to 23776838.
  - A search for "constant weight code" sorted newest gave 12 hits. None names A(25,6,11) or A(25,6,14) in its title, description or file names. Record 25421299 (94 improvements) gives no n = 25, d = 6 value.
- **GitHub repository searches**
  - The search for "A(25,6,11)" returned 0 results.
  - The search for "constant weight codes" returned 53 results. I listed the trees of the plausible repositories: thibaud360, owhs, RafaTyro, antoine-olivier and HeywoodGeblomi had no file for this cell; jboisclair1 holds a25.6.11.8698 only. TheBenMeadows/brouwer-cwc-mirror, a mirror of the table site, holds a25.6.11 files of 8697, 8698, 8718, 8720, 8733 and 8761 only.
- **Web search for "A(25,6,11)"**: pull request #567, Piven issue #53, Olivier's Zenodo and research pages (8720), and pull request #1460 (a claim for A(26,6,11)). Nothing at 8847 or above.

## 4. Claims in the V3R1T4S repository

- **TROPHY_CASE.md** (main at commit f74d96a764569e8c1b6c59984784c593bca07cc4), row 8: A(25,6,11) ≥ 8718.
- **INDEX.csv files under known-knowns/**: all 398 fetched at that commit, every request HTTP 200. The only row for this cell is known-knowns/bigger-codes/INDEX.csv: "A(25,6,11)", 8718, with code codes/A25_6_11_8718.txt. No row for A(25,6,14).
- **GitHub issue/PR searches** on the repository:
  - "A(25,6,11)" gave 8 results and "25,6,11" gave 8. The claims on this cell among them are #1371, #567 and #437. The others (#1276, #1316, #1448, #1460, #1517) are A(26,6,11) claims.
  - "A(25,6,14)" gave 2 results and "25,6,14" gave 2, both #1371 and #437.
  - No issue is a claim on this cell.
- **The three claims**

| PR | title | state | value | my check of its object | words shared with the object (as written / coordinates reversed) |
|---|---|---|---|---|---|
| #437 | [claim] constant-weight-codes: A(25,6,11) >= 8720 (table 8718) | closed 2026-11-03, not merged | 8720 | not downloaded (brief asks for #567 and #1371) | - |
| #567 | [claim] constant-weight-codes: A(25,6,11) >= 8734 (table 8718; public claim 8720) | open, draft, not merged | 8734 | object/CANDIDATE_M8734.txt from head a99d43b23ba9: valid, M=8734, min distance 6, sha256 f9f280613ee2a5c500220a9f022d35d83264a14f96d940c9a517a15cebdf6fde | 0 / 25 |
| #1371 | [claim] constant-weight-codes: A(25,6,11) >= 8761 (table 8733; PR #567 8734) | open, draft, not merged | 8761 | object/A-25-6-11-8761words.txt from head 9f10a431d9ae: valid, M=8761, min distance 6, sha256 00948243a8eb93be79a56ae5cc6af8f705b898e3b3bc6670d21ff63c0e29c588 | 1 / 25 |

The object shares 4 words with the hosted 8817-word code as written and 0 with its coordinates reversed. These overlap counts are the same as the claimant's.

## 5. Local lists (dated 2026-12-16)

- known_bars.tsv: largest for 25-6-11 is 8733 (the hosted a25.6.11.8733H). Its other row is 8720 (Olivier, Zenodo). It has no row for 25-6-14.
- known_hashes.tsv: 293 rows for 25-6-11 and 25-6-14. The largest M is 8733.
- I computed the object's hash in that format: eebefa9adcbe2bc32da31737046d44354e736702e175f1c5cf59f76b0584d591, or 4931473926dbd939413c064a14c6666fc61624d6f3c91dd32070a4991eef3ee6 with coordinates reversed. Neither is listed.
- My hash function reproduces the listed hash of a24.6.10.4301H (f4cde97a2766fd6f...), so it follows the same format.

## 6. Derived codes

### (a) Neighbour codes the page links

Each was downloaded once. Each was checked valid with my checker before being used.

| source code | M (checked valid) | derivation | largest A(25,6,11) code |
|---|---|---|---|
| a24.6.10.4301H | 4301 | lengthen (append a 1) | 4301 |
| i24.11a (orbit file, expanded) | 5376 | lengthen (append a 0) | 5376 |
| a26.6.11.13887H | 13887 | shorten: every coordinate, value 0 kept | 8672 (coordinate 0) |
| a26.6.12.15754H | 15754 | shorten: every coordinate, value 1 kept | 8423 (coordinate 0) |

For the orbit files (i24.11a, i25.11), reading character j as coordinate n-1-j gives the stated sizes and valid codes. Reading it the other way gives invalid codes (minimum distance 2).

### (b) Words that could be added to the hosted 8817-word code

I wrote my own C program (standard library only) and ran it single-threaded on a Linux x86-64 machine (Package id 0 at 62.0 C before starting). For every word of the code it marks all weight-preserving neighbours at distance 0, 2 and 4. It then counts the weight-11 words of length 25 left unmarked.

Output: `code_words=8817 weight_11_words=4457400 addable=0`

Mutation check: with the code's first word removed, the program reported `addable=2`, and the removed word was among the two. So the hosted code is maximal, and no word can be added to it.

### (c) Other trivial derivations

- The group code i25.11 the page cites: 8125 words, valid.
- Older hosted codes for this cell (8697, 8698, 8718, 8720, 8733, 8761, seen in the mirror listing): all smaller.
- Complement gives A(25,6,14) the same values. The w = 14 codes of length 26 (and w = 15) are complements of the w = 12 and w = 11 codes of length 26. Shortening those is already covered by trying both values at every coordinate in (a).
- Nothing reaches 8847.

## Problems found

None that bear on novelty.

- My one arXiv API query answered HTTP 429. I did not retry it. Instead I covered newer papers through the arXiv search listings and full texts, as listed in section 2.
- Novelty evidence from public sources is only as complete as the searches named above. A code sent privately to Brouwer and not yet hosted cannot be seen; the page I read was last modified 2026-12-21.

## Reasoning

| source | largest value for A(25,6,11) / A(25,6,14) |
|---|---|
| the table (lower bound, Smi) | 8817 |
| trivial derivations from hosted neighbour codes | 8672 at most |
| the hosted 8817 code | maximal (0 addable words) |
| claims in the repository (open draft #1371) | 8761 |
| other public sources | 8761 at most |
| the two named papers and newer arXiv papers | no value |
| local lists | 8733 |

The object is a valid 8847-word code, so it exceeds all of these by at least 30 words. It is not among the known hashes. It stays below the upper bound 24630. Therefore M = 8847 is new.

pass: true
