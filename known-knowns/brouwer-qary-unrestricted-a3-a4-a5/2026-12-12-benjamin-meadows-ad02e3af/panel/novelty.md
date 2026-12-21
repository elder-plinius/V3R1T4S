# NOVELTY verdict: brouwer-qary-unrestricted-a3-a4-a5, cell A3(16,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T04:48:54Z

## Object checked

- object/A3-16-5-24057words.txt, `shasum -a 256`: `ad02e3af44ab64bd12322309ecb52ce41b10475ac483b42f226973a2f5d6d3b8` (matches the brief).
- My own counting script (standard library, run with `-I`, written from the definition before and without opening verify-it-yourself/, which I did not open at all): `words 24057 distinct 24057 lengths [16] alphabet ['0', '1', '2']`. So M = 24057.
- Pairwise minimum distance is outside this role and I did not recompute it. No computation ran on the Linux machine; nothing was left running.

## 1. Live table

- `curl` of https://aeb.win.tue.nl/codes/ternary-1.html at 2026-12-12T04:42:50Z (local `date -u`): HTTP 200, `date: Sat, 12 Dec 2026 04:42:51 GMT`, `last-modified: Fri, 04 Dec 2026 09:52:01 GMT`, `content-length: 10352`, sha256 `2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef`. This is the same sha256 and Last-Modified as in the-record-we-beat/RECORD.md.
- Header row columns d = 3..15. Row `16ub`: 1240029, 424001, **77217** (d = 5), ... Row `16lb`: 1062882, 216513, **19683** (d = 5), 6561, ... So for A3(16,5) the table gives lb 19683 and ub 77217, with no `=`.
- Introduction: standard definitions only. Notes under the table: I read every note. None mentions A3(16,5). The ones that touch nearby cells are: Laaksonen and Östergård (ICMCTA 2017) A3(15,5) >= 7812; "A3(14,8) >= 123, A3(15,5) >= 7929 (email, 2026-10-17)"; GST 2006 upper bounds, including A3(15,5) <= 29213 and A3(16,6) <= 27356; and A3(16,7) >= 1458 and A3(16,8) >= 486 (email 2026-12-03). The source has no HTML comments.
- Contents page https://aeb.win.tue.nl/codes/ternary.html: HTTP 200, Last-Modified Thu, 07 Sep 2017 11:17:33 GMT, sha256 `895968891154bdf65bce5e386a8b5954eaea3f4dee6d05d49f28a82de9bb8f26`. It has a title, the 1998 citation and "with a few later improvements", and no values.

## 2. Bounds derived from neighbouring cells (live table)

| step | source cell (table value) | value for A3(16,5) |
|---|---|---|
| lengthening A3(16,5) >= A3(15,5) | A3(15,5) lb 7929 | 7929 |
| shortening A3(16,5) >= ceil(A3(17,5)/3) | n = 17 not in table | none |
| puncturing A3(16,5) >= A3(17,6) | n = 17 not in table | none |
| A3(16,5) >= A3(16,6) | A3(16,6) lb 6561 | 6561 |
| even/odd distance relation | none holds for q = 3 in general | none |
| other relations on the page (Aq(n+1,d) <= q Aq(n,d), Aq(n+1,d+1) <= Aq(n,d)) | these give upper bounds only: 3 x 29213 = 87639 and A3(15,4) ub 149585 | no lower bound |

Largest derived lower bound: 7929, far below M = 24057. M is also below the printed upper bound 77217 and below both derived upper bounds.

## 3. Literature and other public sources (searched 2026-12-12 UTC)

- Laaksonen's results page https://www.cs.helsinki.fi/u/ahslaaks/codes/ (HTTP 200). Its ternary results from ICMCTA 2017 are A3(13,4), A3(14,4), A3(15,4), A3(15,5) >= 7812, A3(15,6), A3(16,7) >= 1026 and A3(16,8) >= 387. Nothing for A3(16,5).
- ICMCTA 2017 (LNCS 10495). The Springer chapter page answered HTTP 303 to one plain request, so I did not open the chapter itself. I read the open copy of the conference presentation instead (pdfs.semanticscholar.org, HTTP 200, PDF). Its results list is the same as above, with nothing for A3(16,5).
- Cryptography and Communications 11 (2019) 881-889, open copy from aaltodoc.aalto.fi (bitstream HTTP 200: the PDF plus the repository's text extraction). Table 1, "Bounds on A3(n,d) for n <= 16, d <= 11", row 16, column d = 5, reads **77217 / 19683**. That is the same as the live table, and this cell is unmarked, which the table footnote explains as "from Brouwer, Hämäläinen, Östergård, Sloane".
- Bogdanova and Östergård. The search returned their quaternary paper ("Error-correcting codes over an alphabet of four elements") and the ternary constant-composition paper. Neither covers unrestricted A3(16,5). The search also found the older ternary table of 1993 (Vaessens, Aarts, van Lint), which the 1998 table supersedes.
- https://github.com/AlexOnGidhup/improved-code-bounds (GitHub API: last pushed 2026-11-25, 146 tree entries, tree not truncated). Its only unrestricted ternary entry is codes/packing/A3_15_5__8748.txt (A_3(15,5) >= 8748). Lengthening gives A3(16,5) >= 8748. Its README has no A_3(16,5) value.
- codetables.de, q = 3, n = 16. k = 9 has lb 5 and ub 5, so a [16,9,5] code exists, which gives 19683 words. k = 10 has lb 4 and **ub 4**, so no linear [16,10,5] ternary code exists. The largest linear value for this cell is therefore 3^9 = 19683. Any linear code of length 17 or more that shortens to length 16 with d >= 5 and at least 3^10 words would be a [16,10,>=5] code, which that upper bound excludes.
- Zenodo record 24979638 (API HTTP 200, "Linear Code Records over GF(2)-GF(9) ...", 2026-12-08). I downloaded the zip. Its GF(3) list (submissions/tier1_magma_verified/tier1_gf3.json) has 91 records with n >= 89 and k between 10 and 15. None is length 16, and none can shorten to a length-16 code with d >= 5 and 3^k >= 24057. The Tier-2 files cover only GF(8) and GF(9).
- Zenodo REST API searches (all HTTP 200). `"A_3(16,5)"`: 0 hits. `"A3(16,5)"`: 0. `"A_3(15,5)"`: 0. `"ternary codes" "minimum distance 5"`: 15 hits, none about unrestricted ternary code sizes. `title:(ternary AND codes)`: 13 hits, none on A3(n,d) lower bounds. `"general ternary codes"`: 0. `"(16,M,5)"`: 3 hits, unrelated. `title:("error-correcting codes" AND "lower bounds")`: 1 hit, linear GF(9) and quantum codes. The broader free-text queries (`"ternary code" lower bound`, `football pool code ternary`, `quiniela`, `"A_q(n,d)" ternary lower bounds`, and others) turned up nothing relevant in their first 15-25 results. My first attempt at the title queries used page size 30, which the API refuses with a 400 validation error (limit 25). I repeated them at 25. That was my parameter error, not a refusal of access. The Zenodo web search page (zenodo.org/search) answered 200 with only its script shell; its results come from the same API I queried.
- arXiv API, sorted by submission date, entries since 2019 inspected. `all:"A_3(16,5)"`: 0. `abs:"A_3(n,d)"`: 0. `abs:"ternary codes" AND abs:"lower bounds"`: trifferent codes and RM subcodes only. `abs:"football pool"`: two covering-code papers. `abs:"q-ary codes" AND abs:"lower bounds"`, `abs:"A_q(n,d)"`, `abs:"error-correcting codes" AND abs:"new lower bounds"`, `abs:"unions of cosets" AND abs:codes`, and `ti:ternary AND ti:codes AND ti:bounds`: none gives a value for unrestricted A3(16,5).
- General web search. `"A3(16,5)" ternary code`: no results. `"A_3(16,5)"`: one unrelated hit. `ternary code length 16 minimum distance 5 lower bound 19683`: the table, codetables and older papers, with no other value. A football-pool search found a blog of distance-5 pool systems (mixed doubles and triples, at most 14 matches), which does not concern length 16.

The largest published value or trivial consequence I found for A3(16,5) is 19683, from the table, the 2019 table and the linear [16,9,5] code. Through lengthening, A3(15,5) values give 7929 (table), 8748 (GitHub repository) and 10206 (merged repository claim below). All of these are below 24057.

## 4. Repository check (V3R1T4S, read-only)

- TROPHY_CASE.md on main (HTTP 200, 31306 bytes): no ternary or A3 entry.
- known-knowns/brouwer-qary-unrestricted-a3-a4-a5/ on main holds one package, dated 2026-12-09 with hash suffix fba75cd6. It is A3(15,5) >= 10206, which lengthens to 10206 < 24057.
- GitHub search `repo:elder-plinius/V3R1T4S is:pr "A3(16,5)"` returned 2 results; `"brouwer-qary"` returned 7; `is:pr "(16,5)"` returned 2; `"24057"` and `"A_3(16,5)"` returned 0. The only pull request on this cell is **#1403**: open, created 2026-12-10, A3(16,5) >= 23328, with 0 issue comments, 0 review comments and 0 reviews. 23328 < 24057, so per the brief this earlier smaller claim does not stop novelty. #1402 (merged) is the A3(15,5) >= 10206 claim above. #1438 (open) is A3(12,5) and unrelated.

## 5. Neighbouring cells

From the object's per-place symbol counts (my script): places 0 and 1 have one symbol with 6561 words and two symbols with 8748; every other place has 8019 of each symbol. The largest shortened code is 8748 words (place 0, symbol 0).

| step | cell | value from this code | live table lb | improves the table? |
|---|---|---|---|---|
| shortening | A3(15,5) | 8748 | 7929 | yes against the table, but not new: below the merged repository value 10206 and equal to the GitHub repository's 8748 |
| puncturing | A3(15,4) | 24057 | 83106 | no |
| smaller distance | A3(16,4) | 24057 | 216513 | no |
| lengthening / shortening into n = 17 | A3(17,*) | | not in table | n/a |

The "Neighbouring cells" section of README.md gives the same numbers (8748 / 7929, 24057 / 83106, 24057 / 216513), claims none of them, and correctly cites the merged 10206 and the GitHub repository's 8748.

## Problems found

None. The Springer chapter page answered 303 and I did not follow it. The paper's results were covered by the open presentation, the results page and the 2019 journal table, which contains the 2017 results.

## Reasoning

M = 24057 is above the live lower bound 19683 and at or below the upper bound 77217. It is above every value I could derive by one standard step from the table (largest 7929). It is above every published or deposited value I found for A3(16,5): the 2019 table's 19683, and the linear bound of at most 19683 implied by codetables' upper bound d <= 4 for [16,10]. It is above every lengthened A3(15,5) value I found (8748 and 10206), and above the only other claim on this cell in the repository (open PR #1403, 23328). No arXiv, Zenodo or general web source gives a value for A3(16,5) at or above 24057.

pass: true
