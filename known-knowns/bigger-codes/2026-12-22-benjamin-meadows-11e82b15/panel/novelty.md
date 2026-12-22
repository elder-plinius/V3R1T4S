# NOVELTY verdict: constant-weight-codes, cell A(27,8,13)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-22T14:02:37Z

## 1. The table (one curl request)

- URL: https://aeb.win.tue.nl/codes/Andw.html, requested at 2026-12-22T13:52:02Z (`date -u`).
- HTTP status 200; Date `Tue, 22 Dec 2026 13:52:02 GMT`; Last-Modified `Mon, 21 Dec 2026 20:43:07 GMT`; Content-Length 133813 (body 133813 bytes); ETag `"20ab5-6632ae7bd20d4"`.
- sha256 of the body: `c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf`. Same page, same Last-Modified and same hash as the package's snapshot in the-record-we-beat/RECORD.md.

The table section "Bounds on A(n,8,w)" around the cell, copied from the page source:

| n \ w | 12 | 13 | 14 |
|---|---|---|---|
| 26 | 3108 Šim - 6741 S | 3588 sb - 7080 S | (not listed, w > n/2) |
| 27 | 3399 Fra - 10460 KT | **4094 Nu - 11897 KKT** | (not listed, w > n/2) |
| 28 | 4962 Pl - 17008 KT | 6848 g - 21148 KT | 6398 Sta - 22710 S |

The cell in the source: `<td><a href="cwc/d8/i27.13">4094</a><sup>Nu</sup>-11897<sup>KKT</sup></td>`. The row for n = 27 stops at w = 13, so the page does not list the mirror cell A(27,8,14) on its own. Under complement symmetry it equals A(27,8,13), so it has the same bounds, 4094 to 11897.

Notes on this cell:
- A visible comment in the "Nu" reference entry lists "A(26,8,13) ≥ 3588, A(27,8,13) ≥ 4094".
- There are two HTML comments in the source after the table: "BSSS has ... A(27,8,13) ≥ 3923" and "njas still has A(27,8,14) ≥ 3923, but A(27,8,14) = A(27,8,13) ≥ 4094".
- A third commented line, inside an HTML comment that opens at source line 3839, reads "A(27,8,13) ≥ 4094: tpack d8 k13 v27 < psl23ppp".
- The page contains none of the strings 4128, 4126, 4124, 4119 or 4112.

The label entries:
- Nu: Kari J. Nurmela, Markku K. Kaikkonen and Patric R. J. Östergård, "New constant weight codes from linear permutation groups", IEEE Trans. Info. Theory 43 (1997) 1623-1630.
- KKT: Byung Gyun Kang, Hyun Kwang Kim and Phan Thanh Toan, "Improved linear programming bounds on sizes of constant-weight codes", arXiv:1108.5104v1.

## 2. arXiv

- arXiv:2608.13906 (Echols, "New lower bounds for constant-weight codes via seeded bit-swap tabu search", v1, 14 Aug 2026). I downloaded the PDF (HTTP 200) and read Table 1 as text. Its rows for n = 27, d = 8 are w = 8 (775), 9 (1029), 10 (1727) and 12 (3337). It has no row for A(27,8,13) or A(27,8,14).
- arXiv:2607.19550 (Lysenstøen, v1, 21 Jul 2026). PDF HTTP 200. It covers A(23,6,10) and A(24,6,10). The only places n = 27 appears in the text are an unrelated "27 beyond our best" and A(27,6,8). There is no value for this cell.
- Newer papers: I ran two arXiv API searches, abs:"constant weight codes" and abs:"constant-weight codes", both sorted by submission date, 60 results each, HTTP 200. Two lower-bound papers from 2025-2026 turned up that are newer than the two above. I downloaded both and searched their text:
  - arXiv:2611.24958, "Thirteen Improved Binary Constant-Weight Codes with Explicit Cyclic Orbit Certificates". Its cells are all d = 4 or d = 6, and none is this cell.
  - arXiv:2610.24025, "New lower bounds for binary constant-weight codes from prescribed-automorphism search ...". Its values are for d = 6 (A(27,6,11), A(27,6,12), A(27,6,13), A(28,6,9), A(28,6,10)). The only d = 8 cell it mentions is A(28,8,6). No value for A(27,8,13) or A(27,8,14).
  - The other 2025-2026 results are not lower-bound tables for binary constant-weight codes: upper bounds, Steiner systems, insertion-deletion codes, kissing numbers and similar.

## 3. Other public sources

The unauthenticated GitHub REST API answered 403 to my first seven requests. The body read "API rate limit exceeded" for this machine's address. I did not retry those URLs. I read the same repositories through an authenticated read-only GitHub API client, and the site and raw files with plain curl requests (all HTTP 200).

- DenysPiven/constant-weight-codes: codes/d8 holds files for 26-8-9, 26-8-12 (3140), 27-8-10, 27-8-11, 27-8-12 (3399, 3400, 3401, 3425), 28-8-9, 28-8-10, 28-8-11, 28-8-12, 28-8-14 (6398), 31-8-6, 31-8-8, 36-8-7, 45-8-7 and 45-8-8. There is no file for 27-8-13 or 27-8-14. Its 4 pull requests (all states) cover A(27,6,9), A(26,6,11), A(24,4,5) and A(25,4,6).
- The site denyspiven.github.io/constant-weight-codes: data/records.json has no record with n = 27, d = 8 and w = 13 or 14. data/table.json gives the cell as lo 4094 and hi 11897 (Nu, KKT, fetched 2026-12-22).
- thibaud360/constant-weight-codes: cwtable/records holds 27-8-11, 27-8-12, 28-8-9, 28-8-10, 28-8-11 and 31-10-14. cw32 and ca are other projects. There is nothing for this cell.
- RafaTyro/Constant-weight-code-records: codes/ lists 73 hex files. None is for n = 27 with d = 8.
- verifyhash/coding-theory-records: releases/ has 54 folders. The only constant-weight one is 185-record-constant-weight-code-a28-8-11-3879. Nothing for this cell.
- masoud-al: a repository search of the user returns 6 repositories, none about constant-weight codes (stipcv, graph-codes, aur, diy-rna-pcr, misc, dotfiles-arch). The repository masoud-al/constant-weight-codes, which the package names, exists and was listed directly. Its codes/d8 holds 26-8-9, 27-8-12 (3400), 28-8-10, 28-8-11 and 28-8-14 (6398). Nothing for this cell.
- Zenodo: my first two query URLs were rejected with HTTP 400 because the page size was too large (a request validation error, not a refusal). The search `q="A(27,8,13)"` with size 25 returned HTTP 200 and total 0.
- GitHub code search:
  - `"A(27,8,13)"`: 18 hits. All are copies of the table page or of the hosted i27.13 file, or the table data of the DenysPiven site. None is a new code.
  - `"27,8,13" OR "27_8_13" OR "27.8.13" OR "27-8-13"` across GitHub: 0 hits.

No public code for this cell with more than 4094 words was found, so there was nothing above 4094 to check with my own checker.

## 4. The claims repository (elder-plinius/V3R1T4S)

- TROPHY_CASE.md (main, raw, HTTP 200, 31306 bytes) has constant-weight rows for A(27,8,10), A(27,8,11), A(28,8,9), A(28,8,11), A(28,8,12) and A(28,8,14) ≥ 6359. It has no row for A(27,8,13) or A(27,8,14). known-knowns/bigger-codes/INDEX.csv lists the same d = 8 cells and nothing for this cell.
- known-knowns/constant-weight-codes/ has 11 claim folders and known-knowns/bigger-codes/ has 29. A code search of the repository for "27;8;13", "27_8_13", "27.8.13" and "27-8-13" returned 0 hits. A search for "27,8,14" returned 0. A search for "27,8,13" hit only files under known-knowns/eaqecc-qutrit-codetables-gaps/, which concern quantum codes, not this cell.
- Pull request searches in the repository returned 0 for "A(27,8,13)" and 0 for "A(27,8,14)". The first page of the pulls API (100 most recent, all states) has no title naming either cell.
- Neighbouring cells: "A(28,8,13)" 0 hits, "A(26,8,13)" 0 hits. "A(28,8,14)" matched only #1529, which claims A(28,8,12) ≥ 4968. #1510 claims A(26,8,12) ≥ 3140 (see section 6).

This agrees with the package's statement in README.md and RECORD.md that the repository has no claim on this cell.

## 5. Local lists

- known_bars.tsv: the largest value for 27-8-13 is 4094 (the hosted i27.13 code itself). There is no entry for 27-8-14.
- known_hashes.tsv: 253 rows for 27-8-13, the largest 4094. Its hash `77214bb62dd77ba1ea12d58086af0691f9811f9366e35f0e78e56352b00d9659` is reproduced exactly by my expansion of i27.13, with the words in the hosted rows' character order. The next largest is 3824 (i28.13 shortened). There are no rows for 27-8-14.
- The object's set hash, computed by my checker under the stated convention (no complementing, since 13 < 13.5), is `21c076d979c6caf919dd4ff768dda93f54a8bc21b3125409905481194ee93089`. It is in neither list.

## 6. Derived codes

I downloaded each hosted code once (all HTTP 200):

| code | Last-Modified | sha256 |
|---|---|---|
| i27.13 | Sun, 21 Mar 2010 | e7874f59a1c28f9f74ba68d7301c13a3dace2f3b5cdb8ea75902930265c1560e |
| i28.13 | Tue, 20 Apr 2010 | c7ef6796cab56d6f6cb1b76e7686a6c8c303180af738f389a3e21d6f940a06f5 |
| a28.8.14.6398H | Mon, 07 Dec 2026 | ebd41b91540cc96d799e1a1846a344ff1be2e3744e9f2993c4fd0234fdc9fbd1 |

I expanded the orbit files by closing each representative under the listed permutations.
- i27.13: when character j is read as point j, the orbits give 36432 words and do not form a valid code. When character j is read as point 26 - j, they give 4094 words of weight 13 with minimum distance 8, as RECORD.md says.
- i28.13: the reversed reading gives 6848 words of weight 13 with minimum distance 8 (the direct reading gives 11640 words).
- a28.8.14.6398H: a hex list of 6398 words of weight 14 with minimum distance 8, checked with my checker.

(a) Shortening: keep the words with a fixed value at one coordinate and delete that coordinate. I tried all coordinates and both values.
- i28.13, value 0: the largest weight-13 code has **3824** words (coordinate 24). Value 1 gives weight-12 codes of at most 3196 words, which is another cell.
- a28.8.14.6398H, value 1: the largest weight-13 code has **3204** words. Value 0 gives at most **3204** weight-14 words, the mirror cell.

These match RECORD.md (3824 and 3204).

Lengthening:
- Appending a coordinate to the A(26,8,13) code (3588, sb) gives 3588 words.
- Appending a coordinate to the A(26,8,12) code (3108, Šim) gives 3108 words. The open pull request #1510 and a file in the DenysPiven repository claim A(26,8,12) ≥ 3140, which would give 3140.

All of these are below 4094.

(b) Extending the table's 4094-word code. I wrote a C program (standard library only) and ran it on a Linux x86-64 machine. It enumerates all 20058300 weight-13 words of length 27 and tests each against every code word. The output was `code_words=4094 enumerated=20058300 in_code=4094 addable=0`. No word can be added, so the table's code gives nothing beyond 4094 trivially. The same program on the object gave `code_words=4128 enumerated=20058300 in_code=4128 addable=0` (15.9 s), so the object is also maximal. That is a side fact which the package leaves unchecked.

(c) Other trivial derivations I considered:
- Complement symmetry: it maps A(27,8,14) to this cell with the same values.
- The V3R1T4S code for A(28,8,14) has 6359 words, fewer than the hosted 6398 code. Shortening it gives at most 6359 · 14 / 28 on average. I did not expand it; I estimated it would fall far below 4094.
- Joining an A(26,8,13) code (last coordinate 0) with an A(26,8,12) code (last coordinate 1) could reach 3588 + 3108 = 6696 words. It needs every cross pair to be at distance at least 7 on the first 26 coordinates. That is a construction, not a consequence of published values, and no published instance of it exists.

I found no trivial derivation reaching 4095 or more.

## Own checks (written before reading verify-it-yourself/)

I wrote my own checker (mycheck.py in my scratch folder) from the definition and ran it on object/A-27-8-13-4128words.txt. It reads one header line starting with `#`, then words as Python ints. It found:
- 4128 words, all of length 27 over {0,1} and weight 13;
- all distinct;
- minimum distance over all 8518128 pairs equal to 8, with 0 pairs below 8 in a separate pair count.

The file's sha256 is `11e82b15214b7f87c88e19f0cca50c69d7c527e2dbde656c3bdb747530f42352`, which matches README.md and INDEX.csv. Two planted copies were rejected: a word with two bits swapped gave minimum distance 6, and a duplicated word failed the distinctness check.

The object shares 3459 words with the table's 4094-word code, which matches the package. 4128 ≤ 11897, the upper bound.

Only after these checks did I look at verify-it-yourself/ (run_checks.sh and check_cw.py). I compared only its arguments (claimed size 4128, bounds 4094 and 11897, expected sha256), and they agree with the above.

## Credits in the package

The package credits these sources accurately against what I read:
- the Nu label and its authors for the 4094 code, and the KKT label for 11897;
- the absence of values in Echols and Lysenstøen;
- the absence of a claim in V3R1T4S;
- the derived values 3824, 3204, 3588 and 3108.

## Problems found

None that affect novelty. Three minor points:
- The unauthenticated GitHub API refused with a rate limit (403), so those reads went through an authenticated read-only API client instead.
- My first two Zenodo query URLs failed request validation (HTTP 400, page size); the third, valid search returned 0.
- RECORD.md does not mention the A(26,8,12) ≥ 3140 claim, which lengthens to 3140. That is still far below 4094 and does not change anything.

## Reasoning

4128 is strictly greater than:
- the table's lower bound 4094, in the cell and, by complement symmetry, in the mirror cell A(27,8,14);
- every value in the named and newer arXiv papers, none of which lists this cell;
- every public code or claim found (largest: 4094);
- every value derived by shortening the neighbouring hosted codes (at most 3824) or by lengthening (at most 3588, or 3140 with the pending claim);
- what the table's code gives by adding words (0 addable words).

It is not above the upper bound 11897, and the object's hash is not among the known hashes.

pass: true
