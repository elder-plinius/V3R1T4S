# NOVELTY verdict: brouwer-qary-unrestricted-a3-a4-a5, cell A3(16,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T03:34:15Z

## Claim under review

A3(16,5) >= 23328 (M = 23328), object/A3-16-5-23328words.txt. Table lower bound at the claimant's fetch 19683, upper bound 77217.

## 0. Object sanity (my own check, written from the definition before reading verify-it-yourself/)

My script (my scratch folder, mycheck.py, standard library) reads the object, skips the `#` line, and for every one of the 1820 sets of 4 places deletes those places and tests that the 23328 shortened strings are all distinct (two words at distance at most 4 agree on at least 12 places, so they would collide for some 4-set). Output:

```
sha256 f987085d9204033c72c32ebc557d735cc4ef5d045365525bc2ac4ae2583e1c0f
header lines 1
M 23328 distinct 23328
lengths {16} alphabet {'2', '1', '0'}
4-subsets with collision (distance<=4 pair exists): 0
```

So the file is 23328 distinct words in {0,1,2}^16 with minimum distance at least 5, matching the stated sha256. I did not read or run the claimant's checker; the Linux machine was not needed for this role and was not used.

## 1. Live table (one plain curl request each)

https://aeb.win.tue.nl/codes/ternary-1.html, fetched 2026-12-10T03:25:17Z (my `date -u` just before the request):

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Thu, 10 Dec 2026 03:25:18 GMT |
| Last-Modified | Fri, 04 Dec 2026 09:52:01 GMT |
| Content-Length | 10352 |
| sha256 | 2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef |

This is byte-identical to the page recorded in the-record-we-beat/RECORD.md (same sha256 and Last-Modified). Header row gives columns d = 3..15; rows `16ub` and `16lb`, third entry (d = 5): **ub 77217, lb 19683**. The source has no HTML comments (`grep -c '<!--'` gives 0). The introduction only states the trivial cases d > n, d = n, d = 1, d = 2 and the ub/lb/`=` convention. I read every note under the table: the later improvements concern A3(6,3), A3(7,3), A3(8,3), A3(7,4)..A3(10,4), A3(14,4), A3(13,4), A3(10,7), A3(11,7), A3(12,7), A3(13,7), A3(13,8), A3(14,8), A3(14,9), A3(14,10), A3(15,10), A3(16,10), the Gijswijt-Schrijver-Tanaka upper bounds (including A3(15,5) <= 29213 but nothing for A3(16,5)), A3(10,3) and A3(16,3) upper bounds, A3(16,11), the Laaksonen-Östergård 2017 lower bounds (A3(13,4), A3(14,4), A3(15,4), A3(15,5) >= 7812, A3(15,6), A3(16,7), A3(16,8)), A3(14,8) >= 123 and A3(15,5) >= 7929 (email 2026-10-17), A3(15,10) >= 31 and A3(16,11) >= 21, A3(16,11) = 27, A3(16,7) >= 1458 and A3(16,8) >= 486 (email 2026-12-03). **No note names A3(16,5).** The page says the table is the one of Brouwer, Hämäläinen, Östergård and Sloane (1998).

Contents page https://aeb.win.tue.nl/codes/ternary.html: HTTP 200, Last-Modified Thu, 07 Sep 2017 11:17:33 GMT, sha256 895968891154bdf65bce5e386a8b5954eaea3f4dee6d05d49f28a82de9bb8f26; it only says the page is the ternary part of the 1998 tables "with a few later improvements" and links the table. Nothing on A3(16,5).

## 2. Derived bounds from neighbouring cells of the live table

| step | source cell (live lb) | value for A3(16,5) |
|---|---|---|
| lengthening A3(16,5) >= A3(15,5) | A3(15,5) lb 7929 | 7929 |
| shortening A3(16,5) >= ceil(A3(17,5)/3) | n = 17 not in table | none |
| puncturing A3(16,5) >= A3(17,6) | n = 17 not in table | none |
| distance increase A3(16,5) >= A3(16,6) | A3(16,6) lb 6561 | 6561 |
| direct sum A3(a,5) x A3(16-a,5) (largest: A3(11,5) = 729 times A3(5,5) = 3) | table cells | 2187 |
| even/odd distance relations | none apply for q = 3; the page states none | none |
| mixed binary/ternary table N(m,n,5) with m+n = 16 (a mixed code is a ternary code) | https://aeb.win.tue.nl/codes/23codes.html (HTTP 200, Last-Modified Tue, 08 Dec 2026 13:14:42 GMT, sha256 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7) states its tables stop at m+n <= 14 | none |
| linear codes (codetables.de, below) | best [16,k,5]_3 has k = 9 | 3^9 = 19683 |

Largest derived value: **19683** (the table value itself, a linear [16,9,5] code). M = 23328 exceeds it by 3645.

## 3. Literature and deposits (searched 2026-12-10 UTC, one request per URL)

- Laaksonen and Östergård, "New lower bounds on q-ary error-correcting codes", Cryptography and Communications 11 (2019) 881-889. Open copy from aaltodoc (item page HTTP 200; PDF via https://aaltodoc.aalto.fi/server/api/core/bitstreams/9dad65a3-7198-4b0d-8a5b-9420265f095a/content, HTTP 200, 375443 bytes, sha256 2caa0e5af323b88ead187cbaef24004346a93776a7ca75895e74fc347fd7ea29). Its Table 1 (bounds on A3(n,d), n <= 16) gives for n = 16, d = 5: upper 77217, lower **19683**, unmarked, i.e. from the 1998 table. No new bound for this cell.
- Laaksonen and Östergård, ICMCTA 2017 (LNCS 10495, pp. 228-237): the Springer chapter page https://link.springer.com/chapter/10.1007/978-3-319-66278-7_19 answered 303 (redirect, not followed). Its ternary results are listed on Antti Laaksonen's page and in the Brouwer note: A3(13,4), A3(14,4), A3(15,4), A3(15,5) >= 7812, A3(15,6), A3(16,7), A3(16,8). Nothing for A3(16,5); the 2019 journal paper, which includes the 2017 results, also gives 19683.
- Antti Laaksonen's results page https://www.cs.helsinki.fi/u/ahslaaks/codes/ (HTTP 200, 2431 bytes): ternary list as above; no A3(16,5).
- Bogdanova and Östergård: web search returned their papers on ternary constant-composition codes, quaternary codes (with Brouwer and Kapralov) and quinary codes; none gives an unrestricted A3(16,5) bound. Vaessens, Aarts and van Lint (1993, a table for A3(n,d)) predates and is superseded by the 1998 table.
- codetables.de, https://www.codetables.de/BKLC/Tables.php?q=3&n0=1&n1=20&k0=1&k1=20 (HTTP 200): row n = 16 gives d = 5 for k = 9 and d = 4 for k = 10 (single values, so exact); rows n = 17, 18, 19 give d = 5 only up to k = 10, 11, 12, each of which shortens to [16,9,5]. Largest linear code: 3^9 = 19683.
- Zenodo record 24979638 ("Linear Code Records over GF(2)-GF(9) ...", 2026-12-08): downloaded the zip into its own folder. Its 91 GF(3) Tier-1 records all have n >= 89 (none with n <= 40); its bundled codetables snapshot gives [16,9]: d 5-5, [16,10]: 4-4, [17,10]: 5-5, [17,11]: 4-4, [18,11]: 5-5, [19,12]: 5-5. No ternary linear code that gives 3^k >= 23328 at length 16.
- Zenodo REST API (https://zenodo.org/api/records?q=...&size=25&sort=mostrecent; a first attempt with size=50 was refused with HTTP 400 because of the page size, then repeated with size=25, HTTP 200): `"A_3(16,5)"` 0 hits; `"A3(16,5)"` 0; `"A_3(n,d)"` 0; `"ternary-1.html"` 0; `"general ternary codes"` 0; `"A_3" AND "ternary" AND "Brouwer"` 0; `"quiniela" AND "distancia"` 0; `"ternary codes" "minimum distance 5"` 14 hits (titles read: Reed-Muller weight spectra, LCD ternary codes, Goppa code, edit-correcting codes, others; none on unrestricted A3(16,5)); `title:ternary AND title:codes AND "lower bound"` 1 hit (ternary non-overlapping codes of length 19, unrelated); `"ternary code" "lower bound"` and the codetables/GF(3) query matched thousands of unrelated recent records (first 25 titles read, none relevant). The Zenodo search UI page (https://zenodo.org/search?q=%22A3(16%2C5)%22) returned HTTP 200 but is a script-rendered shell; the API results above are the evidence.
- arXiv API (export.arxiv.org, sorted by submission date, descending): `abs:"ternary codes" AND abs:"lower bounds"` 7 results (trifferent codes, Reed-Muller subcodes, a 2009 channel paper); `all:"A_3(16,5)"` 0; ternary + "minimum distance" + "error-correcting" 4 (unrelated); `abs:"football pool"` 2 (covering codes); `abs:"q-ary codes" AND abs:"new lower bounds"` 2 (covering codes); `abs:"nonlinear codes" AND abs:ternary` 1; `abs:"A_q(n,d)"` 12 (newest 2612.10234, codes with consecutive even distances, and 2610.19960, asymptotic redundancy for fixed d; neither gives a value for A3(16,5)); error-correcting + lower bounds + ternary 1; Brouwer + table + codes 9 (binary and constant-weight codes). No A3(16,5) value anywhere.
- General web search (several phrasings including "A_3(16,5)", "A3(16,5)" ternary, length 16 distance 5 19683, "23328" ternary code distance 5, quiniela/free1x2 distance-5 searches): the only hits with numbers are the Brouwer pages and the Laaksonen-Östergård paper. "23328" occurs on the mixed page only as N(5,9,3) >= 23328 (distance 3, unrelated). A football-pool blog page on distance-5 systems (quinielandia, 2011) concerns 14-match pools, not length 16. A public GitHub repository of the A3(15,5) >= 7929 improvement credited in the table (Oscar Sanchez, code-table-improvements) lists 27 ternary/mixed codes; its ternary_mixed README has no A3(16,5) entry.

No published or deposited value for A3(16,5) at or above 23328 was found; the largest found is 19683.

## 4. The V3R1T4S repository named in the brief

- TROPHY_CASE.md on main (raw.githubusercontent.com, HTTP 200, 100 lines): no ternary, q-ary or A3(16,5) entry.
- known-knowns/brouwer-qary-unrestricted-a3-a4-a5 on main (GitHub contents API): HTTP 404; the known-knowns listing (HTTP 200, 93 entries) has no folder with brouwer, qary or ternary in its name.
- Pull request search (GitHub search API, HTTP 200 each): `is:pr "A3(16,5)"` 0; `is:pr "A_3(16,5)"` 0; `is:pr "brouwer-qary"` 4 (all closed 2026-11-20: A4(12,8), A4(12,7), A3(15,10), A4(11,7)); `is:pr ternary` 115 (mixed binary/ternary and matrix-multiplication claims; none for A3(16,5)).

No existing or pending claim on this cell there.

## 5. Neighbouring cells

My shortening count (shorten.py in my scratch folder) over all 48 choices of place and symbol: maximum 8748 at place 0 symbol 2 (also place 1 symbols 0, 1 and place 2 symbols 0, 1); other counts 5832, 7290, 7776, 8019.

| step | cell | value from this code | live table lb | improves? |
|---|---|---|---|---|
| shortening | A3(15,5) | 8748 | 7929 | yes (by one step) |
| puncturing | A3(15,4) | 23328 | 83106 | no |
| distance reduction | A3(16,4) | 23328 | 216513 | no |
| lengthening / n = 17 cells | outside the table | | | n/a |

This matches the README "Neighbouring cells" table exactly (8748, 7929; 23328, 83106; 23328, 216513), and the README claims none of them (it says A3(15,5) is the object of a separate claim with a larger code). Correct.

## Problems found

None. (Side remarks, not affecting novelty: the Springer chapter page answered 303 and was not followed; the 2017 results were checked through the 2019 paper, Laaksonen's page and the table note instead.)

## Reasoning

The live table lower bound is 19683 = 3^9 from the 1998 table, no note on the page touches the cell, the 2019 Laaksonen-Östergård tables keep 19683, codetables.de shows that no ternary linear code of length 16 and distance 5 has more than 3^9 words, no derived step from neighbouring cells (largest 7929 by lengthening, 6561 by distance increase) or from the mixed table reaches it, and no arXiv, Zenodo, web or V3R1T4S source has a value for this cell. M = 23328 is strictly greater than every value found (largest 19683, margin 3645) and does not exceed the upper bound 77217.

pass: true
