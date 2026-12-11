# CRITERION verdict: constant-weight-codes, cell A(27,8,12)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T03:14:14Z

## 1. Bank entry

One plain curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-04T03:12:00Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.

A script in my scratch folder pulled the two quoted lines out of the review brief and compared them with the entry whose id is constant-weight-codes (exactly one such entry):

```
entries found: 1
success_criterion identical: True len bank 582 len brief 582
verification_method identical: True len bank 413 len brief 413
```

The criterion used below is the live bank text, character for character.

## 2. Own all-pairs check

I wrote my own checker from the verification method before reading or running the claimant's checker (verify-it-yourself/). It reads each 0/1 row as a Python int, asserts length 27 and alphabet {0,1}, popcount == 12 for every word, all words distinct, and computes popcount(x ^ y) for every pair. It was run with a standard-library Python 3 in isolated mode (`-I`).

```
sha256 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53
M 3400
pairs 5778300 min_distance 8
OK
```

`shasum -a 256` of object/A-27-8-12-3400words.txt gives the same hash, ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53, which matches the brief, INDEX.csv and README.md. I also computed the full distance distribution myself. It matches the one printed in RUN_IT_YOURSELF.md exactly:

```
distance distribution: 8:641639 10:307487 12:2418491 14:996521 16:1121597 18:240092 20:50313 22:872 24:1288
```

After my own check I ran the claimant's verify-it-yourself/run_checks.sh once. Its last lines were `PASS`, and all three planted bugs were rejected. That script calls the system `python3` itself, not the interpreter named for this review's own scripts. It writes its planted copies to a temp directory, and nothing in the package changed (checked with find for newer files and for `__pycache__`).

## 3. Table cell, mirror, bounds

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-04T03:12:18Z: HTTP 200, sha256 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7, Last-Modified Thu, 03 Dec 2026 01:01:20 GMT, ETag "1ffbc-661b04c34d3ef", Content-Length 131004. The hash, Last-Modified and ETag are identical to the ones recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

In section "Bounds on A(n,8,w)" the header columns are w = 5..14. Row n = 27 has nine cells (w = 5..13), and the eighth cell (w = 12) is:

```
<td><a href="cwc/d8/a27.8.12.3393H">3393</a><sup>Mea</sup>-10460<sup>KT</sup></td>
```

- Lower bound shown: 3393. M = 3400 > 3393 (strict, margin 7).
- Upper bound shown: 10460 (KT = Hyun Kwang Kim & Phan Thanh Toan, arXiv:1212.3467v1 per the page's legend). 3400 <= 10460. My own recursive Johnson bound J(27,8,12) = J(27,8,15) = 17932, which is consistent with the tabulated 10460 and also not exceeded.
- d = 8 is even.
- Mirror: the table lists only w <= n/2. A(27,8,15) has no separate cell, and by complement it equals the w = 12 cell. Complementing every word gives 3400 words of weight 15 with the same distances, so the mirror cell is covered and holds no other value to beat.

arXiv values (one request per URL):
- arXiv:2608.13906 (Echols, "New lower bounds for constant-weight codes via seeded bit-swap tabu search"), HTML full text fetched at 2026-12-04T03:12:48Z, HTTP 200. Its table row reads `27 8 12 3335 3337 +2`, so 3337 < 3400.
- arXiv:2607.19550 (Lysenstoeen) abstract, HTTP 200: its results are A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8). It has nothing for A(27,8,12).
- Newer arXiv papers: one arXiv API query for "constant weight codes" sorted by submission date (HTTP 200, 2026-12-04T03:12:54Z). It returned two later lower-bound papers, both fetched as HTML (HTTP 200). arXiv:2611.24958 (Adel, thirteen cyclic codes) has a Table 1 with only d = 4 and d = 6 rows. arXiv:2610.24025 (prescribed-automorphism search) names only d = 6 cells plus A(28,8,6) and A(29,8,8). Neither gives a value for A(27,8,12) or A(27,8,15). My search covered that one API query only, not every possible title wording.

The criterion holds: M is strictly greater than the live table's lower bound and every arXiv value I found, and it does not exceed the upper bound.

## 4. Package statements

Facts checked against the object or the live pages:
- 3400 words, length 27, weight 12, minimum distance 8, 5778300 pairs: true (section 2).
- Table cell 3393 / 10460 with labels Mea / KT, and fetch metadata in RECORD.md: true (section 3).
- The legend reads "Mea: Benjamin Meadows, ... (emails, 2026-11-26,27,28, 2026-12-01)", which matches the README's description of the label.
- Start code https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H (one request, HTTP 200, 2026-12-04T03:13:19Z): sha256 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe, Content-Length 27105, Last-Modified Fri, 27 Nov 2026 22:15:29 GMT. All three match RECORD.md. It holds 3387 distinct weight-12 words.
- "the final code shares 3048 of its 3400 words with the start code": my own comparison gives `shared (as read) 3048`, so true.
- Echols lists 3337 for the cell, and Lysenstoen lists no value: true (section 3).
- "3776 CPU seconds in the original": the 13 rows of how-we-built-it/logs/original-runs.tsv sum to 3776.3, so this is consistent with the log. The original runs themselves cannot be checked independently.
- Credits: Brouwer (table and hosted start code), the start code's author (the contributor's own earlier 3387-word code, disclosed as such), the table entry's author (label Mea, the contributor's own 3393-word code from step 6 of the same chain, disclosed), the upper-bound authors (KT, named in the README), Rosin arXiv:2603.00174 and the CWBC repository (method; the arXiv author is confirmed as Rosin, Christopher D.), Echols arXiv:2608.13906 (seeded variant; author confirmed as Echols, William; his repository github.com/williamechols/cwc-seeded-tabu-search is linked from the paper), and Lysenstoen (compared against). All are credited.
- Scope sentence (first paragraph under "## What"): it claims only that this file is 3400 words with these parameters, that 3400 exceeds 3393 and does not exceed 10460 at the stated fetch, and that the complement cell follows. All of this is established. "## Not claimed" disclaims optimality, a new method, maximality, a symmetry group and table listing.
- Banned wording: a case-insensitive grep of the package text for solved, first ever, breakthrough, world record, new record and best known found none. "optimal" appears only in "Not optimal" disclaimers.
- The improvement is over the contributor's own earlier table entry (3393, label Mea). The package states this openly in README.md, RECORD.md and HOW_WE_FOUND_IT.md, and the criterion compares with the value shown, whoever holds it.

## Problems found

- Minor, not material: README.md says rebuild.sh takes "one core, roughly the original CPU time above" (3776 s). The package's own replay, how-we-built-it/logs/rebuild-run.log, reports CPU times summing to 13143.7 s, about 3.5 times as long. COMMANDS.md explains the difference (the original was built with -O3 -march=native, the replay with -O2). This misstates the cost of a rebuild, not anything about the object or the bound.
- None that affect the criterion.

## Reasoning

The live bank criterion matches the brief exactly. My independent all-pairs check confirms 3400 distinct weight-12 words of length 27 with minimum distance 8. The live table cell (unchanged since the claimant's fetch) shows a lower bound of 3393 and an upper bound of 10460, and the mirror cell is covered by complement. The arXiv papers named in the criterion, and the newer ones I found, give nothing at or above 3400 for this cell. Every package statement I could check is true, the credits are complete, and the scope sentence claims no more than is established. The one inaccuracy (rebuild time) does not concern the result.

2026-12-06: The remark above on README.md (rebuild time) refers to its first version; it was fixed in the 2026-12-05 update of README.md.

pass: true
