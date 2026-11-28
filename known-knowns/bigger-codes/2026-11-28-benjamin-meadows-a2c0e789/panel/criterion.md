# CRITERION verdict: constant-weight-codes, cell A(27,8,12)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T19:21:26Z

## 1. Bank entry compared with the brief's quotation

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-11-28T19:18:59Z, HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry has id constant-weight-codes. A program in my scratch folder compared its fields with the brief's quoted text, character by character:
  - success_criterion equal: True (582 characters on each side)
  - verification_method equal: True (413 characters on each side)

## 2. Own all-pairs check (written from the verification method before I read verify-it-yourself/)

My script parses each 0/1 line as a Python int, asserts length 27, alphabet 0/1, popcount == 12 for every word, checks that all words are distinct, and computes popcount(x ^ y) for every pair.

- sha256 of object/A-27-8-12-3393words.txt: a2c0e7892bc8ecfc6339f531c63fd01bb753f4273849f62e3c409e76a7bb134d (matches the claim and INDEX.csv)
- one `#` header line, then 3393 words. All have length 27 and weight 12, and all are distinct.
- M = 3393; pairs checked 5754528 (= 3393*3392/2); minimum distance 8
- distance histogram: 8:649397 10:297536 12:2434306 14:970222 16:1118441 18:233242 20:49326 22:770 24:1288

I read the claimant's checker only after this. Its expected output in RUN_IT_YOURSELF.md shows the same histogram, and its pass condition is `lb < m <= ub`.

## 3. Table cell, mirror and bounds

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-11-28T19:19:12Z, HTTP 200, Last-Modified Fri, 27 Nov 2026 22:15:29 GMT, ETag "1fe2e-6614965db526b", Content-Length 130606, sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189. This is the same page, byte for byte, that the-record-we-beat/RECORD.md records from the claimant's fetch.
- Section "Bounds on A(n,8,w)", row 27, column w=12, located by parsing the table header: `<a href="cwc/d8/a27.8.12.3387H">3387</a><sup>Mea</sup>-10460<sup>KT</sup>`. Lower bound 3387, upper bound 10460.
- Mirror cell A(27,8,15): the table lists only w up to 13 for n = 27 (column headers 5..14, row 27 ends at w=13), and the page has no a27.8.15 link (count 0). By complement symmetry the mirror cell's value is the same 3387-10460. The package states the mirror (README "so also A(27,8,15) at least 3393 by complement"; RECORD.md notes the mirror is not listed separately).
- d = 8 is even. 3393 > 3387 (margin 6) and 3393 <= 10460. Since d = 8, the table prints an upper bound, so a Johnson-bound computation was not needed.
- Legend on the page: "Mea: Benjamin Meadows, A(30,12,9) ≥ 45 and more (emails, 2026-11-26,27)"; "KT: Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1". These match what the package says.

## 3b. arXiv papers named in the criterion, and newer ones

- arXiv:2608.13906 (Echols; abs and PDF each fetched once, HTTP 200): Table 1 row `27 8 12 3335 3337 +2`, so Echols lists 3337 for this cell. There is no row for 27 8 15. 3393 > 3337. I did not open the code repository the paper points to. The README's figure of 3337 is confirmed from the paper's own table.
- arXiv:2607.19550 (Lysenstøen; abs and PDF each fetched once, HTTP 200): the paper deals with d = 6 cells and has no A(27,8,·) value, as the README says.
- Newer papers: one arXiv API query (abstracts containing "constant-weight" and code*, newest first, 40 results, fetched 2026-11-28T19:20:18Z, HTTP 200). The first request went to the http address and got a 301; the request to the https address is the one counted here. Three later papers in the area: 2611.24958, 2610.24025 and 2611.03682 (PDFs each fetched once, HTTP 200). Their only A(n,8,w) cells are A(28,8,6), A(29,8,8) and A(32..39,8,8). None of them gives a value for A(27,8,12) or A(27,8,15). This is a keyword search, not an exhaustive survey of arXiv.
- I also sent one stray request to an unrelated arXiv URL. I discarded its output and drew nothing from it.

## 4. Package statements

The scope sentence (the first paragraph under "## What") claims 3393 distinct words of length 27, weight 12 and minimum distance 8. It says the mirror cell follows by complement, and that the size exceeds 3387 and does not exceed 10460 in the cell as recorded from the table fetched at 2026-11-28T17:43:24Z. Every part of it is established above, and the sentence claims nothing beyond that.

Other checkable statements:
- Start code: fetched https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H once at 2026-11-28T19:20:47Z, HTTP 200, Content-Length 27105, sha256 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe, matching RECORD.md and RUN_IT_YOURSELF.md. It decodes (hex) to 3387 distinct weight-12 words with minimum distance 8. The object shares exactly 3143 words with it, as the README states (with the bit order reversed the overlap is only 3, so this orientation is the right one).
- 5754528 pairs: correct.
- CPU time: how-we-built-it/logs/original-runs.tsv sums to 1543.7 s, matching "1544" in the README and "1543.7" in HOW_WE_FOUND_IT.md. The seeds and step counts in chain.tsv match that log.
- Credits: A. E. Brouwer (table and hosted start code); Benjamin Meadows (author of the start code and of the table entry, label Mea); Rosin, arXiv:2603.00174, and the CWBC repository (the tabu-search method); Echols, arXiv:2608.13906 (the seeded variant); Lysenstøen, arXiv:2607.19550; Kim and Toan (upper bound, label KT). Everyone the brief requires is credited.
- Wording: a case-insensitive search for solved, first ever, breakthrough, world record, record-breaking and unprecedented found nothing. "optimal" appears only in the "Not claimed" lines ("Not an optimal code", "Not optimal").
- "## Not claimed" and HOW_WE_FOUND_IT.md's "What was not established" disclaim optimality, symmetry, maximality and a new method. They also state that the code is not yet in Brouwer's table. These disclaimers are accurate.

## Problems found

None material. One minor point: the README says rebuild.sh needs "roughly the original CPU time above", but the package's own replay record (RUN_IT_YOURSELF.md, how-we-built-it/logs/rebuild-run.log) shows step CPU times summing to 2880.8 s, about 1.9 times the 1543.7 s of the original. The difference depends on hardware, and the size and validity claim does not rest on it.

## Reasoning

The bank text matches the brief exactly. My independent all-pairs check confirms 3393 distinct length-27, weight-12 words with minimum distance 8. The live table, identical to the claimant's snapshot, shows 3387-10460 for the cell, and the mirror cell carries the same bound by complement. The named arXiv papers (3337 and no value) and the newer ones I found do not reach 3393. The scope sentence and the other checkable statements are true, the required credits are present, and the package uses none of the listed overclaiming words. The criterion holds for this object and cell.

pass: true
