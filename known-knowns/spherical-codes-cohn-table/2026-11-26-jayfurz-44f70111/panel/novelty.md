# Novelty check: a polynomial for row (3,98) of the table of spherical codes

context: subagent (fresh context; given only the claim folder and this role's instruction)

This session was given, at start-up, an index of the operator's private workflow notes (a memory index); I did not open it or any file it names and did not use it.

Role: NOVELTY. Question: is a minimal polynomial (or an exact algebraic description from which it follows at once) for the cosine, angle, distance or diameter of the best known arrangement of 98 points on the sphere in 3 dimensions already public, and does the table still lack it?

Short answer: the table still lists no polynomial for the row, and I found no public source that gives one. The most relevant public work (the repository credited in CLAIM.md item 12) records for this row "no polynomial of degree <= 30"; the claimed polynomial has degree 86.

All requests below were single plain requests of the form
`curl -sS -L --max-time 120 -A "V3R1T4S-novelty-skeptic/1.0 (honest single fetch)" -o FILE -w '%{http_code} %{size_download}' URL`
(no cookies, no retries; the UTC time was taken with `date -u` just before each request). The two table requests of section 1 are logged in fetch/fetch_log.txt of my scratch folder; every other request (time, URL, status, bytes, sha256) is in web_log.txt there: 93 lines, 90 with HTTP 200, 2 with HTTP 400, 1 with HTTP 403 (both kinds explained in section 8).

## 1. Status source: the table, fetched once each

```
2026-11-26T13:46:48Z https://spherical-codes.org/plain HTTP 200 368603 bytes sha256 247067a85f75ee7adc010683dd76751d7bb4f9e1a5f3c41e093c285d63f2686f
2026-11-26T13:46:48Z https://spherical-codes.org/ HTTP 200 2858100 bytes sha256 12b5769e35a39375ca2262462dfaaa533cf16d0656609e318cee38bae9f8253b
```

Response headers of the two requests: `date: Thu, 26 Nov 2026 13:46:48 GMT`, `last-modified: Thu, 26 Nov 2026 13:46:41 GMT` (plain) and `date: Thu, 26 Nov 2026 13:46:49 GMT`, `last-modified: Thu, 26 Nov 2026 13:46:42 GMT` (index). No block, no challenge page.

What the two files say about row d = 3, N = 98 (output of my own parser, rowcheck.py in my scratch folder):

```
lines starting with '3,98,': ['3,98,0.931239991046']
  number of comma fields: 3 fields: ['3', '98', '0.931239991046']
rows: 14603 rows with a non-empty 4th field: 666
d=3 rows with polynomial: [7, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 24, 25, 26, 27, 30, 31, 32, 38, 42, 48, 50, 52, 120, 180, 270, 300]
'*' in the 3,98 line: False
rows with cosine field equal to 0.931239991046 : ['3,98,0.931239991046']
index row: <tr id="3-98"><td>3</td><td><a href="/coordinates/3/98">98</a></td><td><a href="/code/3/98">0.931239991046</a></td><td>N. J. A. Sloane, with the collaboration of R. H. Hardin, W. D. Smith, and others, <cite>Tables of spherical codes</cite>, 1994–1996.</td></tr>
in row: '&ast;' 0 '*' 0 '<math' 0 'olynomial' 0 'needs more' 0
in index: '&ast;' 33 '<math' 645 'Minimal polynomial' 94 'needs more optimization' 0
```

So at 2026-11-26T13:46:48Z the row reads: cosine 0.931239991046; no polynomial (the line of /plain has 3 fields, no 4th; the index row holds no formula); no star.

The row's own information page, one request: `2026-11-26T13:58:20Z https://spherical-codes.org/code/3/98 HTTP 200 801 bytes sha256 859191c4d4f72d06343222e16fc280b87f50eede0d8cd066bc175098de68f00b`; `cmp` says it is identical to the claim's data/code_3_98.html. It lists the cosine, the coordinates link and the Sloane reference, nothing else.

Comparison with the claim's copies (data/plain.txt and data/index.html, fetched 2026-11-26T11:25:10Z by the claim's record): the table changed in between, but not in this row.

```
plain lines differing from the claim's copy: 4
< 3,1016,0.993203858070
> 3,1016,0.993203782683
< 3,1020,0.993233125952
> 3,1020,0.993233094450
< 4,580,0.938823945057
> 4,580,0.938823488172
< 5,632,0.874339664844
> 5,632,0.874338010358
index lines differing from the claim's copy: 4
```

The index page states the table's own standard for a listed polynomial: "in some cases the table lists the minimal polynomial of the cosine of the minimal angle, in which case a code with this exact angle has been proved to exist" and "You can access a plain text table here, which includes all minimal polynomials".

## 2. The maintainer's other pages and data sets

| time (UTC) | URL | status, bytes | what I read |
|---|---|---|---|
| 2026-11-26T13:50:13Z | https://cohn.mit.edu/spherical-codes/ | 200, 143743 | table "with up to to 32 points"; my parser: `table rows with (n, N): 273 ; largest N: 32 ; rows with N = 98: []` |
| 2026-11-26T13:50:14Z | https://cohn.mit.edu/minimal-polynomials/ | 200, 141740 | 216 rows (spherical and real projective), largest N is 32; my parser: `any row with N=98: []` |
| 2026-11-26T13:50:15Z | https://dspace.mit.edu/handle/1721.1/142661 | 200, 565968 | description: "for up to 32 points on spheres or 16 lines through the origin"; files readme.pdf and angles.toml (not downloaded: the range excludes 98 points) |
| 2026-11-26T13:50:15Z | https://dspace.mit.edu/handle/1721.1/153543 | 200, 598314 | description: "It archives the data from https://spherical-codes.org"; the page names data-1.txt to data-12.txt and shows sizes 88.42 MB and 205.01 MB for two of them; NOT downloaded (see section 8) |

The reference list of the first page calls Buddenhagen and Kottwitz, "Multiplicity and symmetry breaking in (conjectured) densest packings of congruent circles on a circle", an "undated preprint" with no link; I could not read it (section 8).

## 3. This repo: TROPHY_CASE.md, known-knowns, open pull requests

Pinned local copy (commit 7aca3835635e5323b48cdf3b5b59fcde502cab28, dated 2026-10-13T15:12:17-07:00): `grep -n -i 'spherical\|tammes\|cohn\|minimal polynomial\|kissing\|3,98\|d3_n98'` on TROPHY_CASE.md (30486 bytes) gives no line; known-knowns/ holds bigger-codes, biggest-graphs, faster-matrix-multiplication, lehmer-past-10-to-the-50, robustbench-cifar100-stronger-attack, vnncomp-2026-unsolved-instances (no spherical codes); the only file there that mentions spherical codes is bank/targets.json (the target entry, with the partial win p3 quoted in CLAIM.md).

Live repository:

- `2026-11-26T13:47:49Z https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/TROPHY_CASE.md HTTP 200 31306 bytes sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113`: the same grep gives no line.
- File listing of main (`2026-11-26T13:57:23Z`, git/trees/main?recursive=1, HTTP 200, tree f2cff8486110c3c7b305eb2571a8b05be29279d2, 9160 entries, not cut): known-knowns/spherical-codes-cohn-table/ holds 8 result folders; their file names name the rows 29x60, 30x62, 27x56, 7x365, 6_256, 31_64, 29_727 (one folder has no row in its file names). None is in dimension 3; `spherical paths naming (3,98): []`.
- Open pull requests: 6 pages of `https://api.github.com/repos/elder-plinius/V3R1T4S/pulls?state=open&per_page=100` (first page at 2026-11-26T13:47:48Z, pages 2 to 6 at 13:57:00Z to 13:57:10Z; 100, 100, 100, 100, 100 and 77 items). My scan of every title and body:

```
open pull requests listed in all pages: 577 numbers from 9 to 1251
those whose title or body mentions spherical codes, Tammes, a minimal polynomial, (3,98) or 0.93123999:
   #524 2026-10-19 [claim] packomania-hyperspheres-hsp4-hsp6: hsp4 N=170 radius 0.2156450594684 (live 0.215589695168)
   #626 2026-10-23 [claim] spherical-codes-cohn-table: (25, 650) c* = 0.242535404106 (beats 0.242872702057)
   #822 2026-10-29 [claim] fmm-catalogue-small-format-rank: <13,14,15> rank 1644 over Q (main criterion), tables 1681, merged 1645
   #1048 2026-11-10 [bank] Kissing numbers in dimensions 5–7: exact values and certified upper bounds
```

  Only #626 is a claim on this target, and it is a better code for (25, 650), not a polynomial.
- Search over open and closed issues and pull requests (api.github.com/search/issues, repo:elder-plinius/V3R1T4S): "spherical-codes-cohn-table" 28 items, "spherical codes" 29 items, "Tammes" 3 items, "minimal polynomial" 2 items (#807 and #722, closed claims of better codes for (6,256) and (6,575)), "0.931239991046" 0 items, "0.9312399910" 0 items. No item concerns row (3,98) or a polynomial for any row of dimension 3.

Result: nothing in this repo, merged or open, gives this row's polynomial or any result of the p3 kind for it.

## 4. The public repository credited in CLAIM.md item 12

Repository https://github.com/arhancanli/quantavane-spherical-codes (created 2026-11-01T14:27:39Z, pushed 2026-11-21T12:29:00Z, one branch, 0 issues; file listing of HEAD at 2026-11-26T13:49:04Z: tree 953ae61c0c8854cd1c12310bad9f119e28917470, 45993 entries, not cut).

The five copies in the claim's data/ are byte-identical to the repository's files today (git blob id of each copy computed by me and compared with the listing):

```
certify/census/results_v4/d3_n98.json            git blob id of the claim's copy equals the repository tree's id: True  (status: LOCALMIN)
certify/census/strict_v4/d3_n98.json             git blob id of the claim's copy equals the repository tree's id: True  (status: no polynomial for the cosine)
certify/paper_v9/recog/out_all/d3_n98.json       git blob id of the claim's copy equals the repository tree's id: True  (status: no polynomial of degree <= 30)
certify/census/exact_v4/strict/d3_n98.json       git blob id of the claim's copy equals the repository tree's id: True  (status: coordinates not recognised as exact)
certify/paper_v6/phase2/out_open/d3_n98.json     git blob id of the claim's copy equals the repository tree's id: True  (status: reduced system not square (51 equations, 49 unknowns))
c_interval_30: ['931239991045569111426495204617', '931239991045569111426495204618'] ; first 30 decimals of result/cosine.txt: 931239991045569111426495204617 ; equal to the lower end: True
c_digits of the paper_v9 file has 60 digits; equal to the first 60 decimals of result/cosine.txt: True ; first differing position: None
```

Commit dates from the commits API (one request per path): 2026-11-07T16:13:48Z for both census files (as CLAIM.md says) and 2026-11-15T16:40:17Z for the paper_v9 file.

Further files about the row, which the claim's folder does not hold (my listing found 8 files whose name names the row; CLAIM.md names 5):

- certify/paper_v7/verify/out_exact/d3_n98_LOCALMIN_1e-10.json and certify/paper_v8/verify/out_exact/d3_n98_LOCALMIN_1e-10.json (1360 bytes each, both sha256 54b83a323bc7a2b55556ae02cab104bcb4ae471ec52dcfd74d4a5f44e60e54b1): "status": "LOCALMIN", "contacts": 204, "nV": 96, the same "c_interval_30". No polynomial.
- certify/paper_v8/phase2/out_open/d3_n98.json (934 bytes, sha256 99afa027cb0f097480c1f8327d54782ed2a74665352f2e6d8a9ab957f47b5d61, the same bytes as the paper_v6 file the claim holds). No polynomial.
- The per-entry verdict table certify/paper_v9/v10_verdicts.tsv has for the row: `3	98	0	0	local	local	B	1e-10	204	96	931239991045569111426495204617	931239991045569111426495204618 ...` (verdict "local", which the file's header explains as "local (strictness open)").
- certify/paper_v9/exactdata/INDEX.tsv ("one line per exactly described strict code", with the minimal polynomial of the cosine): its rows of dimension 3 are N = 52, 10, 12, 14, 15, 16, 20, 24, 48, 8, 9. No row for N = 98.
- The preprint attached to the release census-preprint-2026-11 (published 2026-11-16T09:00:11Z; census_preprint_2026-11.pdf 356335 bytes sha256 31ebcf19c0ce5583270f2b8611d9978b8cc160760800a92484e49c66fcd0921d; supplement 240209 bytes sha256 e0357466a49a571c5b5c76b56097e6264c58d63d6dd10943d3c30a9afac4b667): after `pdftotext -layout`, a search for "(3,98)", "3, 98", "N = 98" gives no line in either text; the paper says the minimal polynomial of the cosine is sought with "degree at most 30" (text lines 694 to 698), and certify/paper_v9/VERIFY_v9.md says "the survey of the 630 open entries (2,000 bits, LLL degree <= 30)".

What this means for novelty. Public before this claim, for this very configuration: 96 points in contact with 204 contact pairs and 2 rattlers, a certified enclosure of the cosine to 30 decimals with an interval existence test ("krawczyk": true) and a certificate of a local optimum, 60 decimals of the cosine, a symmetry group of order 6, and the statement that no polynomial of degree at most 30 was found. Not public there: any polynomial for the cosine. The claimed polynomial (degree 86) lies outside the degree range that work searched, so the two do not contradict each other and the claim's object is not in that repository. The claim credits this work under the label KNOWN and says so in item 12; its sentence "it may hold further files about the row" is right (three more files, the verdict table and the preprint, listed above); none of them changes the picture.

## 5. Other sources that could hold such a polynomial

Opened and read:

- arXiv:2610.19988 (I. Vahteristo, "New spherical codes by tuning an annealing solver"; arXiv API record fetched 2026-11-26T13:51:30Z): abstract says "From our records, we find 24 codes with an exact algebraic cosine". Its repository https://github.com/ilmari99/Spherical-code-solver (listing at 13:52:25Z, tree faba465090df138bd9945aef7671fd1078f2132c, 46 files) has 24 certificate files named points x dimension: 100x12, 138x12, 154x13, 154x7, 166x9, 174x10, 176x13, 332x8, 46x16, 52x24, 53x24, 56x25, 60x26, 60x28, 64x25, 66x13, 68x11, 69x15, 70x20, 78x12, 78x21, 80x18, 84x16, 87x21. None is in dimension 3.
- arXiv:0805.0776 (J. Wang, "Finding and investigating exact spherical codes"; TeX source fetched 2026-11-26T13:52:32Z, 12642 bytes, sha256 d64fdd3c2f1976f2d301f6e79eb58b82bbafd333e644b6ed2a603d70b206328b): its catalogue covers "dimensions four through eight" and it adds "a single new minimal polynomial in three dimensions, concerning the $22$-point code". Nothing for 98 points.
- https://github.com/chrispbsmolen/spherecert ("Exact certifier for the table of spherical codes", listing at 13:53:29Z; README, results/poly_checks.csv, results/exact_value_entries.csv, results/VERIFICATION.md and results/certify_all.jsonl read): it checks the polynomials the table already lists ("707 of the 707 listed minimal polynomials change sign on [c - 1e-12, c]", snapshot of 2026-11-02) and finds none of its own; the dimension 3 rows of poly_checks.csv are N = 7 8 9 10 12 13 14 15 16 17 18 19 20 22 24 25 26 27 30 31 32 38 42 48 50 52 120 180 270 300. No row for N = 98.
- N. J. A. Sloane's library index, http://neilsloane.com/packings/index.html (2026-11-26T13:53:05Z, HTTP 200, 32225 bytes): the line for this arrangement is ` 3 98 21.3710607` with no other source named (the page says "Arrangements for which no other source is listed are copyright R. H. Hardin, N. J. A. Sloane & W. D. Smith, 1994-1996"; neighbouring lines such as 86, 94 and 99 do name Kottwitz or Buddenhagen). My own value: `arccos(c*) in degrees: 21.3710607358`. The page gives angles and coordinate files; the word "polynomial" occurs 0 times on it.
- Other recent repositories and data sets, by their file listing, README or record description: Volkopat/Spherical-Codes-Records (description: entries "in Dimensions 6 to 31"), ChengJuiYeh/spherical-playground (a web application), maxime-fleury/open-problems-lab (7 kissing certificates), wkusner/kisscrit (README: "N = 12, d = 3"), kryv/spheredd (spherical designs), arhancanli/quantavane-benchmark (codes, no polynomials for this row), antoine-olivier/research-register (dimensions 11 to 17), TheBenMeadows/packing-records (README: 0 lines with "polynomial"), EG-Shiva/Uncharted (better codes), matevz-kovacic/active-model (its N = 98 is "S⁵", that is dimension 6), Zenodo record 10.5281/zenodo.24414185 (CELLS.csv: one row of dimension 3, N = 481; `rows with N=98:` none), 10.5281/zenodo.24398924 (Tammes, N = 5-14 and 24), 10.5281/zenodo.23603269 (kisscrit). None concerns row (3,98).

Index searches for the last 24 months (results judged by title, abstract or description only; I did not open the items other than those named above):

- arXiv API (export.arxiv.org/api/query, submittedDate from 2024-11-26 to 2026-11-26), 8 queries: "spherical codes" 33 results; Tammes 73 (the index also matched "Tamm"); "spherical code" 32; "minimal polynomial" with sphere, spherical or packing 2; "Tammes problem" as a phrase 0; points or circles on a sphere with packing, exact or algebraic; spherical codes or kissing with minimal polynomial, exact, certified or rigorous; author Henry Cohn (the last three: 20 distinct records together). My script listed 108 distinct records for the first four queries and 20 for the last four; none is about an exact value or polynomial for 98 points.
- OpenAlex (api.openalex.org/works, from_publication_date 2024-11-26), 3 queries: "Tammes problem" 81 works, "spherical codes" with "minimal polynomial" 13, packing with "circles on a sphere" 58. None by title about 98 points or about polynomials for rows of the table, other than items already named.
- Zenodo (zenodo.org/api/records), 3 queries: "spherical codes" 51 records (3 pages read), tammes 30 (2 pages read), "spherical code" "minimal polynomial" 159 (first 25 read, sorted by most recent). Relevant ones are named above.
- GitHub repository search (api.github.com/search/repositories), 8 queries: "spherical codes" 20, tammes 27, "spherical-codes.org" in README 11, "spherical codes" "minimal polynomial" in README 1 (spherecert), tammes in README pushed after 2024-11-26 62, tammes "minimal polynomial" in README 1 (kisscrit), "spherical code" exact algebraic 17, "table of spherical codes" 7. Relevant ones are named above.

## 6. Is the result a trivial consequence of something public?

- Same cosine as another row: no. In my fetch of /plain the 12-decimal cosine 0.931239991046 occurs in one row only (`['3,98,0.931239991046']`).
- A root of a polynomial that is already public: no. My program trivial_check.py (mpmath, 320 digits; c* read from result/cosine.txt and cut to 310 digits) evaluated every polynomial of my /plain fetch (666), of the maintainer's page of minimal polynomials (216) and of the credited repository's INDEX.tsv (392) at c* and at 19 simple functions of it (-c, c^2, 2c^2-1, sqrt((1+c)/2), sqrt((1-c)/2), 1-c, 2-2c, sqrt(2-2c), (1-c)/2, 1/c, 2c/(1+c), c/(1+c), (1+c)/2, sqrt(1-c^2), 1-c^2, 4c^3-3c, c/(1-c), (1-c)/(1+c), sqrt((1-c)/(1+c))):

```
claimed polynomial: degree 86 relative size at c*: 10^-310.8
HIT: plain 4,76 at 2c^2-1 relative size 10^-25.7
public polynomials tested: 1274 x 20 arguments; hits below 10^-25: 1
public polynomials with the same coefficient list as the claimed one: []
public polynomials of degree 86: []
```

  The one "hit" is cancellation, not a root (trivial_check2.py): `row 4,76 (table cosine 0.761064664765, degree 56): argument 2c^2-1 = 0.734415841845103 ; q = -3.677e-6 ; Newton step |q/q'| = 0.00062058`, against `claimed polynomial at c*: |p/p'| = 4.7297e-309 (c* cut to 310 digits)`.
- Following at once from the public digits: no. The public digits of the cosine are 30 (certified) and 60; my count for the claimed polynomial is `degree 86 ; number of nonzero coefficients 87 ; height has 28 digits` and `(D+1)*log10(2H+1) = 2377.8`. The polynomial needs a computation the public work did not do (it stopped at degree 30); that is the kind of result partial win p3 asks for.

## 7. Problems found

1. Credit is incomplete in detail (minor, and CLAIM.md says so itself): the credited repository holds three more files about the row, a per-entry verdict ("local", strictness open) and a preprint with a supplement; they are listed in section 4. They add no polynomial. A filed version should name them, or at least the preprint and the verdict table.
2. The table moves fast: four rows changed between the claim's fetch (11:25:10Z) and mine (13:46:48Z), and the pages carried a last-modified time 7 seconds before my request. Row (3,98) did not change, but its state must be read again right before any filing.
3. Not a novelty matter, noted for the other roles: the table says a listed polynomial means that "a code with this exact angle has been proved to exist". CLAIM.md says it does not show that p is the minimal polynomial of the cosine of an exact code. "Adds a polynomial the table lacks" is therefore true in the sense of a numerically supported candidate, not in the table's own sense of a proved one.

No text I read asked me to do anything; no injection suspected.

## 8. What I did not check, and what could not be read

- A general web search was not available: the session's permission settings refused the search tool. I did not replace it by scraping a search engine. The literature search is therefore the index searches of section 5 (arXiv, OpenAlex, Zenodo, GitHub repositories) plus the named sources.
- GitHub code search needs a login; not done. I could not search all public code for the polynomial's coefficients.
- The data files of https://dspace.mit.edu/handle/1721.1/153543 (data-1.txt to data-12.txt, 88.42 MB and 205.01 MB for the two whose size the page shows) were not downloaded. They archive the table whose live state I read in section 1.
- D. A. Kottwitz, Acta Cryst. A47 (1991): `2026-11-26T13:59:06Z https://doi.org/10.1107/S0108767390011370 HTTP 403 5545 bytes`, a challenge page ("Just a moment..."). Not retried; not read. What I can say from a source I did read: Sloane's index credits Kottwitz on other lines but names no other source on the line of 98 points.
- Buddenhagen and Kottwitz (undated preprint, no public location known to me), Tarnai and Gaspar (journal papers): not opened.
- Two Zenodo requests returned HTTP 400 with the message that the page size cannot be greater than 25; I then used other URLs with size=25. This was a parameter error, not a block.
- Items found by the index searches were judged by title, abstract or description; I opened only those named in sections 4 and 5.
- I did not rerun the claim's own checks (refinement, lattice search, rank): that is for the other roles. My only check of the object itself is that the polynomial of result/polynomial.txt vanishes at the first 310 digits of result/cosine.txt to within |p/p'| = 4.7297e-309.
- One temporary list file was written to the system's temporary folder while I compressed downloads, and deleted at once; everything else I wrote is in my scratch folder and this file. Third-party downloads in my scratch folder that contain words the project's filter rejects are kept compressed, content unchanged.

## Verdict

novelty: CONFIRMED within the limits of section 8. Status page read at 2026-11-26T13:46:48Z: row (3,98) has cosine 0.931239991046, no polynomial, no star. No public source that I could read gives a minimal polynomial or an exact algebraic description for this row; the nearest public work reports that none of degree at most 30 was found and is credited by the claim. The polynomial is not a consequence of a listed one.

pass: true
