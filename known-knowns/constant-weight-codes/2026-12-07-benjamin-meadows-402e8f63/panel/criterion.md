# CRITERION verdict: constant-weight-codes, cell A(76,14,8)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:55:40Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once with curl at 2026-12-07T20:52:39Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry has id constant-weight-codes. A script in my scratch folder compared its fields with the text quoted in the brief, character by character:
  - success_criterion identical: True (582 characters each)
  - verification_method identical: True (413 characters each)

## 2. My own all-pairs check

I wrote this check from the verification method before reading anything in verify-it-yourself/. It stores the words as Python ints, asserts weight 8 by popcount, checks that all words are distinct, and computes popcount(x ^ y) for every pair.

- object/A-76-14-8-90words.txt sha256 402e8f63009c9fca24981af86feb8a318a1971841f386035bf914fbd66f644f6 (matches the claim)
- M = 90, every word has length 76 and only 0/1 characters, every weight is 8, all 90 words are distinct
- pairs checked 4005, minimum distance 14 (distribution 14: 3126, 16: 879). d = 14 is even.
- All 76 coordinates are used by at least one word.

After that I ran the claimant's checker (verify-it-yourself/check_cw.py and planted_bugs.py, with a standard-library Python 3). It printed the same sha256, 4005 pairs, the same distance distribution, minimum distance 14 and PASS, in 0.018 s wall time. All three planted bugs were rejected, and the last line was PASS.

## 3. The table cell and the bar

I fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-12-07T20:52:40Z: HTTP 200, 131721 bytes, sha256 60020fb9c3d685ffd3a7e27b85a04725c9c4d23b1bdd0feac9a6c494a6bb1d14. This is the same sha256 as the page recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

Section "Values of A(n,14,8)", the row for n = 61 to 76, as it appears in the page source:

```
<td>57-61</td><td>...58</a><sup>Sa</sup>-62</td><td>63.</td><td>72.</td>
<td>-73</td><td>-74</td><td>-75</td><td>-76</td>
<td>...77</a>.<sup>Bo</sup></td>
<td>-78</td><td>80<sup>s</sup>-87</td><td>89-90</td>
<td>-91</td><td>-92</td><td>-93</td><td>-95</td>
```

So n = 72 shows 89-90, n = 73, 74, 75 and 76 show -91, -92, -93 and -95, and the A(76,14,8) cell prints only the upper bound 95. The note reads: "We have 89 ≤ A(72,14,8) ≤ 90, where the lower bound follows by deleting the points of one line from AG(2,9), and removing a point from the eight lines parallel to it." The d = 14 tables print only w ≤ 16, so the mirror cell A(76,14,68) has no entry of its own. Its value equals A(76,14,8) by complement symmetry, so considering the mirror cell gives no other bar. A search of the page source found upper-bound-only cells (`<td>-N</td>`) only in this row, for n = 65 to 68, 70 and 73 to 76. The page has no sentence that explains this notation.

How I read "the lower bound shown at verification time in the (n,d,w) cell":
- Taken literally, the cell shows no lower-bound number. The criterion still has a definite meaning here, because of the table's own layout. The upper-bound-only cells appear only in runs that directly follow a cell with a known lower bound: n = 65 to 68 follow A(64) = 72, n = 70 follows A(69) = 77, and n = 73 to 76 follow A(72) ≥ 89. A(n,d,w) is non-decreasing in n (append a zero coordinate). Read this way, the blank lower bound is the value carried from the left, and for n = 76 that value is 89. The page describes itself as giving "the best known lower (and upper) bounds" for every cell, which supports this reading.
- 89 is also the most demanding bar the page supports for this cell. No lower bound printed for any n ≤ 76 in the w = 8 row is above 89. The other trivial route, appending a 1 coordinate to an A(75,14,7) code, gives at most floor(75/7) = 10. Any non-vacuous reading of the criterion for this cell therefore gives a bar of at most 89, and M = 90 is strictly greater than all of them. A reading that treats the bar as undefined would make the criterion vacuous, not stricter, and the claimant did not use one. I therefore conclude that the criterion applies to this cell, with bar 89, without stretching its wording.
- M = 90 > 89, and 90 ≤ 95 (the tabulated upper bound). It is also consistent with A(72,14,8) ≤ 90.

Other sources, one request per URL (curl), all HTTP 200:
- arXiv:2608.13906 (William Echols, "New lower bounds for constant-weight codes via seeded bit-swap tabu search"): Table 1 lists d = 6, 8, 10, 12 and 14. Its d = 14 rows are only (29,14,13), (30,14,13), (34,14,14) and (38,14,14). It has no A(76,14,8) and no n = 76 entry.
- arXiv:2607.19550 (Christian Lysenstøen): only A(23,6,10) and A(24,6,10).
- Newer papers: an arXiv API query (https://export.arxiv.org/api/query, phrases "constant weight" / "constant-weight", newest first, 60 results, HTTP 200) listed papers up to 2026-12-04. The ones that give lower bounds on A(n,d,w) are arXiv:2611.24958 (cells with d = 4 and 6 only) and arXiv:2610.24025 (d = 6 and 8 only). I read both PDFs: neither mentions n = 76 or d = 14. The rest are upper bounds (2611.00173, A(19,6,8)), asymptotic results (2610.10973, 2611.26226, 2608.20287) or unrelated papers. I found no value at or above 90 for this cell. Limit: this search covers arXiv papers whose title or abstract uses those phrases.

## 4. Package text

The scope sentence (README.md, first paragraph under "## What") states: a 90-word (76,14,8) code; the cell "shows no lower bound of its own and the upper bound 95"; the comparison is with 89, from the A(72,14,8) code padded with four zero coordinates; and "90 exceeds 89 and does not exceed 95". It states the bar plainly and claims no more than is established. The wording "the largest size the table gives for this cell is 89" is a derived value rather than a printed one, but the same sentence says where it comes from, so it is not misleading.

Facts checked against the object, the logs, the code and the live page:
- The quoted page sentence was found by program, after whitespace normalisation, in the page, in README.md and in the-record-we-beat/RECORD.md, and as text in how-we-built-it/COMMANDS.md.
- The RECORD.md page sha256 and length (131721) match my fetch.
- The start code: I ran how-we-built-it/ag29_start.py 76 4 in my scratch folder. Its output has sha256 c5c043372c88af09675dd4b827d2a8a5d720552aec25ce40a40b5c2a89556e50 (as stated), 89 distinct weight-8 words and minimum distance 14. The line counts in COMMANDS.md are correct: 45 lines through a deleted point, 44 other lines, plus L, out of 90.
- Counts I recomputed:
  - one-swap pool 48416 (log: 48416)
  - GF(2) span dimension 75 (log: 75)
  - the object shares 0 words with the start code (stated: none)
  - distance distribution 14: 3126, 16: 879 (as in RUN_IT_YOURSELF.md)
  - the step number 2,047,637 matches both tabu logs
- The search options described in COMMANDS.md match how-we-built-it/cwcsearch.c: --scan with K = min(scan, number of conflicting words), --add-samples default 2000 with an early stop at zero conflicts, a tenure of 10 plus 0 to 10, aspiration when a move leaves no conflict, --span-maxdim default 24, and no clock read.
- (b) Run times: README.md, RUN_IT_YOURSELF.md and COMMANDS.md all state 103.8 CPU seconds, which equals how-we-built-it/logs/rebuild-run.log. COMMANDS.md correctly says that the original logs record no times. "Under a second" for the checker agrees with my 0.018 s.
- (a) The package holds no copy of anyone else's code. The start code is generated by how-we-built-it/ag29_start.py, and the page hosts no file for the 89-word code.
- Credits:
  - A. E. Brouwer is credited with the page URL and the AG(2,9) construction, and the page's sentence is quoted.
  - Rosin, arXiv:2603.00174, is credited for the bit-swap tabu search. That paper exists ("Automated Discovery of Improved Constant Weight Binary Codes", Christopher D. Rosin), and Echols cites it as the source of the tabu search.
  - Echols, arXiv:2608.13906, is credited for the seeded variant.
- (e) A grep over every file in the package found none of: AI system, model or company names, host names, local absolute paths, e-mail addresses. It also found none of the words "solved", "first ever", "breakthrough" or "world record".

## Problems found

- Minor: how-we-built-it/logs/original-exchange.log records `start=s1.txt`, while COMMANDS.md gives `--start start.txt` as "the commands of the object". The package does not record whether the original run's s1.txt was byte-identical to the output of ag29_start.py. This is not material: the exchange log output is identical to the replay's, and the replay (how-we-built-it/logs/rebuild-run.log) reproduces the object byte for byte from the scripted start code. It is still a small mismatch between the logs and the command text.
- Nothing material is overstated.

## Reasoning

The object meets every condition in the success criterion:
- 90 distinct words, each of length 76 and weight 8
- all pairwise distances ≥ 14, with d even
- M ≤ 95
- M strictly greater than 89, the only lower bound the page supports for this cell under its own layout and under monotonicity in n
- no value at or above 90 in Echols, Lysenstøen or the newer arXiv papers I found
- the mirror cell A(76,14,68) considered

The package states the bar plainly, credits its sources and does not overstate.

pass: true
