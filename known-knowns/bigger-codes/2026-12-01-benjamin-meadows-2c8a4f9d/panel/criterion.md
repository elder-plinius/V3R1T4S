# CRITERION verdict: constant-weight-codes, cell A(26,8,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T05:11:17Z

## 1. Bank entry, compared by program

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-01T05:08:58Z: HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry has id constant-weight-codes. A Python script in my scratch folder compared its `success_criterion` and `verification_method` with the text quoted in the review brief, as whole strings: `success_criterion equal 582 582`, `verification_method equal 413 413`. The criterion I judge against is the bank's current text.

## 2. Own all-pairs check (written from the verification method before I read verify-it-yourself/)

- `shasum -a 256 object/A-26-8-11-2049words.txt` gives 2c8a4f9d6f470a2cffe3bf1f4aae7e8b5ea654997e2856141cab17672fd9b2d3, the hash in the claim.
- My script (standard-library Python, words stored as Python ints, `bin(x).count('1')` as popcount) skips the one `#` line, asserts every line is 26 characters of 0/1, asserts weight 11 for every word and distinctness, and computes popcount(x ^ y) for every pair. Output: `M 2049 weights all 11 distinct 2049 min_dist 8 pairs_below_d 0 pairs 2098176`.
- Mutation check of my own script: a copy with a duplicated word fails with AssertionError, and a copy with a word at distance 2 reports `min_dist 2 pairs_below_d 1`. The script rejects both.
- Only after that did I run the claimant's `sh verify-it-yourself/run_checks.sh`. It printed minimum distance 8 over all 2098176 pairs, margin 5, rejected all three planted bugs, and ended with `PASS`. Its distance distribution (8:260517 ... 22:262) agrees with my result that no pair is below 8.

## 3. Table cell and mirror (one plain curl of the page)

- Fetched https://aeb.win.tue.nl/codes/Andw.html at 2026-12-01T05:09:01Z: HTTP 200, 130741 bytes, sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef. This is the same sha256 as the claimant's fetch in the-record-we-beat/RECORD.md, so the page has not changed since then.
- In the section "Bounds on A(n,8,w)", row n = 26, the columns run w = 5..13. The w = 11 cell reads `<td><a href="cwc/d8/a26.8.11.2044H">2044</a><sup>Ol</sup>-5208<sup>KT</sup></td>`. The lower bound is 2044 (label Ol: Antoine Olivier, emails 2026-10-10/19/22) and the upper bound is 5208 (label KT: Kim and Toan, arXiv:1212.3467).
- Mirror: A(26,8,15) = A(26,8,11) by complement. The table lists only w up to n/2 = 13, so the w = 15 cell is the same printed cell and has no separate entry. The package says so (README "Compared to" row, RECORD.md).
- d = 8 is even. 2049 > 2044, so the improvement is strict, with a margin of 5. 2049 <= 5208, so the code is within the upper bound. d is not 4, so the table prints an upper bound. As an extra check I computed the nested Johnson bound, which gives A(26,8,11) <= 7970. That is weaker than 5208, and 2049 is below both.
- arXiv values the criterion names:
  - Echols, arXiv:2608.13906, HTML fetched once at 2026-12-01T05:11:09Z, HTTP 200. Its results table has the row `26 8 11 2037 2042 +5`, so Echols' value is 2042 < 2049. README's statement "Echols ... lists 2042" is true.
  - Lysenstoen, arXiv:2607.19550 (abstract page, HTTP 200): the title names only A(23,6,10) and A(24,6,10), which agrees with README's "lists no value for it".
  - Newer arXiv papers: I ran one arXiv API query at 2026-12-01T05:10:33Z (HTTP 200) for abstracts containing "constant weight" and "code", newest first. Two papers improve table cells:
    - 2610.24025: d = 6 cells only, per its abstract.
    - 2611.24958, thirteen codes: its HTML (HTTP 200) has a Table 1 with d = 4 and d = 6 rows only, and the string "26,8" does not appear in it.
  - I found no arXiv value for A(26,8,11) at or above 2049.

## 4. Package statements and scope

- Scope sentence (first paragraph under "## What"): every fact in it checks out against the object or the live pages. That covers 2049 distinct words, length 26, weight 11, minimum distance 8, the complement cell, lower bound 2044, upper bound 5208, and the fetch time with a matching page hash. The sentence claims only that the code exceeds the lower bound and stays within the upper bound, and that is what is established.
- Other checkable statements:
  - "shares 1672 of its 2049 words with the start code": I fetched https://aeb.win.tue.nl/codes/cwc/d8/a25.8.11.1722H once (HTTP 200). Its sha256 91777ed1fbe39ba6b307874724a6c4c189d0b24f9d9861b064e71daebd371148 matches RECORD.md, and the file holds 1722 distinct weight-11 words of length 25. Appending a 0 at the end of each word and intersecting with the object gives `1672`.
  - "1018 CPU seconds": how-we-built-it/logs/original-runs.tsv sums to `1018.5`.
  - "5 chained runs", and the first run reaching 2045 = 1722 + 323: consistent with how-we-built-it/chain.tsv (sizes 2045..2049).
  - The table credits the start code's cell to Echols (label E, row 25, w = 11: `1722<sup>E</sup>`), and Echols' paper lists `25 8 11 1702 1722`.
- Credits:
  - Start code author: William Echols, credited.
  - Table entry author: Antoine Olivier, credited.
  - Method authors: Rosin (arXiv:2603.00174, CWBC) and Echols (arXiv:2608.13906), credited. Their abstract pages (HTTP 200) confirm the titles and authors.
  - Upper-bound authors Kim and Toan and the table maintainer Brouwer are also named.
- Banned wording: a case-insensitive grep for solved, first ever, breakthrough, world record, record-breaking, unprecedented and first time over all .md files, the object and INDEX.csv found nothing.
- "## Not claimed" makes no claim of optimality, new method, maximality or symmetry, and says the code is not yet in the table. All of this is accurate.

## Problems found

- None material.
- Minor: HOW_WE_FOUND_IT.md says "The novelty review in panel/ reports its own check", but the package has no panel/ folder at review time. I take this as a reference to review files that are added when the package is published. It does not affect the criterion.
- Procedural note on my own run: I ran one read-only `git status` in the package folder by mistake. It returned no output and changed nothing.

## Reasoning

The object is an explicit list of 2049 distinct weight-11 binary vectors of length 26 with all pairwise distances >= 8, checked over all pairs by my own script. d = 8 is even. 2049 is strictly greater than the lower bound 2044 in the live table cell, which also covers the complement cell A(26,8,15). It is strictly greater than Echols' 2042 and than any value I could find in Lysenstoen or in newer arXiv papers. It does not exceed the tabulated upper bound 5208. The package's scope sentence and its other checkable statements are true, the required parties are credited, and no overstated wording is used.

pass: true
