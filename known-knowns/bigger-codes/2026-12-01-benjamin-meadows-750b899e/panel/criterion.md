# CRITERION verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T05:11:11Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-01T05:09:01Z, HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry with id constant-weight-codes. A Python comparison (string equality) of its success_criterion (582 characters) and verification_method (413 characters) against the text quoted in the brief: both identical.

## 2. My own all-pairs check

Written from the verification method before I opened verify-it-yourself/ (Python standard library; words parsed as Python ints; int.bit_count for popcount; all pairs, no shortcuts). Output on object/A-26-6-11-12504words.txt:

```
sha256 750b899ef2132a708d94adc220dc16cbeebb6fa9733f60a23a198548dee7954d
header lines 1 blank lines 0
M 12504
all weight 11
distinct
pairs 78168756 min distance 6 violations 0
```

Every data line is 26 characters of 0/1. sha256 matches the claim. M = 12504, minimum distance 6, d = 6 is even.

Afterwards I ran the claimant's `sh verify-it-yourself/run_checks.sh`: last line PASS, all three planted bugs rejected. It takes the table bounds as arguments (12335, 42017) and does not fetch the table itself; my own fetch below covers that.

## 3. Brouwer's table

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-12-01T05:09:03Z, HTTP 200, sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef, Last-Modified Mon, 30 Nov 2026 16:59:23 GMT, ETag "1feb5-6618154ef9d4e". The hash, Last-Modified and ETag are the same as in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.
- Section "Bounds on A(n,6,w)", row 26, cell linked to cwc/d6/a26.6.11.12335H: `<td><a href="cwc/d6/a26.6.11.12335H">12335</a><sup>Mea</sup>-42017<sup>Mo</sup></td>`.
- Lower bound 12335 < 12504 (strict, margin 169). Upper bound 42017 >= 12504 (from Mounits-Etzion-Litsyn, whose label text names A(26,6,11) <= 42017). For d = 6 the table prints an upper bound, so no Johnson bound computation is needed.
- Mirror: A(26,6,15) = A(26,6,11) by complement; the table lists only w <= n/2 = 13, so the mirror cell is the same cell and no separate, larger value exists.

## 3b. arXiv papers named in the criterion and newer ones

- arXiv:2608.13906 (Echols, HTTP 200 for abstract and PDF): the PDF text has no row with n = 26, d = 6 and no mention of A(26,6,11) or A(26,6,15).
- arXiv:2607.19550 (Lysenstøen, HTTP 200): only A(23,6,10) and A(24,6,10); no value for this cell.
- arXiv API query for "constant weight" sorted by submission date (HTTP 200). The relevant papers after July 2026, 2611.24958, 2610.24025, 2611.00173, 2610.10973 and 2611.18156 (PDFs, each HTTP 200), contain no value for A(26,6,11) or A(26,6,15). The only 12xxx figures are for A(27,6,10). I found no newer arXiv value at or above 12504 for this cell.

## 4. Package text against the object and live pages

Checked true:
- Scope sentence under "## What": 12504 distinct words, length 26, weight 11, minimum distance 6, above 12335 and not above 42017, with the complement cell A(26,6,15). Each part was confirmed above. It claims no more than this.
- Start code: fetched https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8733H once, HTTP 200, sha256 4aff8c8ef9841f73faef082760a36f3949cb9eda5291461d525eccce506a6e37 (matches RECORD.md), 8733 words of weight 11. With a 0 appended to every word, 8608 of them are in the object, as the README says (with a 0 prepended instead, 11 are).
- In the table, the 8733 cell carries label Cha. The Cha entry names Jiang Chang, arXiv:2611.00173 and emails of 2026-11-05 and 2026-11-10. This matches the Credits.
- Label Mea = Benjamin Meadows, emails 2026-11-26,27,28, as stated. how-we-built-it/chain.tsv step 110 has size 12335, as stated.
- Chain: 279 steps, step 1 size 12226 (= 8733 + 3493), last size 12504. how-we-built-it/logs/original-runs.tsv has 279 FOUND rows summing to 4773.4 CPU s, as stated. The shipped rebuild log ends "search output equals the object ... byte for byte / PASS" (I did not rerun the rebuild; that is outside this role).
- Credits name the table (Brouwer), the start code's author (Jiang Chang), the table entry's author (Mea, the same contributor), the method's authors (Rosin arXiv:2603.00174 / CWBC, Echols arXiv:2608.13906), and Lysenstøen.
- "## Not claimed" disclaims optimality, maximality, a new method and a symmetry group, and says the code is not yet in the table. All consistent.
- A case-insensitive grep of all .md files for solved / first ever / breakthrough / world record: no matches.

Problems found: none material. Two small editorial points that change no claim: HOW_WE_FOUND_IT.md refers to "The novelty review in panel/", a folder not in the package at review time, and its "What did not" paragraph has a parenthetical "(Penalty 2 means one pair at distance 4.)" that refers to nothing nearby.

## Reasoning

The object is an explicit list of M = 12504 distinct weight-11 binary vectors of length 26 with all pairwise distances >= 6 (d even), checked by my own independent all-pairs script. M is strictly greater than the lower bound 12335 shown in the live table cell at check time, the mirror cell was considered (same cell), M does not exceed the tabulated upper bound 42017, and neither the two named arXiv papers nor any newer arXiv paper I found lists a value for this cell. The package's factual statements I could check are true, credits are complete, and it does not overstate the result.

pass: true
