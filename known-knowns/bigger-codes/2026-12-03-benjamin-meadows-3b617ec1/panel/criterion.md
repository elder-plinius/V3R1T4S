# CRITERION verdict: constant-weight-codes, cell A(28,8,10)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T03:17:49Z

## 1. Bank entry

One plain curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-04T03:15:35Z: HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. Exactly one entry has id constant-weight-codes. A script in my scratch folder compared its fields with the text quoted in the review brief, character by character:

```
success_criterion identical: True 582 582
verification_method identical: True 413 413
```

## 2. My own all-pairs check

Written from the verification method (Python ints, popcount of x ^ y over every pair, standard library only) before I opened verify-it-yourself/. Output on object/A-28-8-10-2175words.txt:

```
sha256 3b617ec16b94f84e38dcde9cda6f25ced95fd47fda3e1db0f9736dd8534cc6e0
M 2175
all weight 10 True
all distinct True
pairs 2364225 min distance 8 ok True
Johnson bound (w chain) A(28,8,10) <= 8954  complement chain A(28,8,18) <= 38893
```

Every line after the `#` header is 28 characters of 0/1. After my own check I also ran the claimant's verify-it-yourself/check_cw.py directly (not the planted-bug script, which writes files). It agrees: 2364225 pairs, minimum distance 8, PASS.

## 3. The table cell, live

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-04T03:16:01Z: HTTP 200, 131004 bytes, sha256 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7. That is the same sha256 that the-record-we-beat/RECORD.md gives for the claimant's fetch, so the page has not changed since then. Section "Bounds on A(n,8,w)", row 28, column w = 10:

```
<td><a href="cwc/d8/a28.8.10.2167H">2167</a><sup>Sma</sup>-7016<sup>S</sup></td>
```

- Lower bound 2167 (label Sma), upper bound 7016 (label S: Alexander Schrijver, IEEE Trans. Inform. Theory 51 (2005) 2859-2866, as the page states).
- M = 2175 > 2167 (strict, margin 8), and 2175 <= 7016. It is also below the Johnson bound I computed (8954).
- d = 8 is even.
- Mirror cell: the d = 8 table has columns w = 5..14 only, i.e. w <= n/2 for n = 28, so A(28,8,18) is not printed separately. By complement it equals the w = 10 cell. The package states this (README, RECORD.md).

## 4. arXiv values for the cell

Each page was read once:
- arXiv:2608.13906 (Echols), Table 1: "28 | 8 | 10 | 2067 | 2103 | +36". The value is 2103 < 2175. The README says "lists 2103": true.
- arXiv:2607.19550 (Lysenstoen), abstract: its cells are A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8). There is no d = 8 cell. The README says "lists no value": consistent.
- arXiv:2603.00174 (Rosin), Table 1: "28 | 8 | 10 | 1867 | 2028". The README says 2028: true.
- Newer papers: one arXiv API search (all:"constant weight codes", newest first, HTTP 200, 2026-12-04T03:16:49Z) listed two later table-improvement papers. arXiv:2610.24025's abstract raises only A(n,6,w) cells. arXiv:2611.24958's Table 1 has 13 cells, all with d = 4 or 6 and none with n = 28. Neither gives a value for A(28,8,10) or A(28,8,18).

No arXiv value for the cell reaches 2175.

## 5. Package statements checked

- Start code: one curl request to https://aeb.win.tue.nl/codes/cwc/d8/a28.8.10.2167H, HTTP 200, sha256 f98d0c289371f4c044ec976aedf1837902c13c436d15d891e72b90496b499e30, Last-Modified Thu, 26 Nov 2026 22:02:10 GMT, Content-Length 17345. All four match RECORD.md. The file holds 2167 distinct weight-10 words of 28 bits with minimum distance 8. It shares 1946 words with the object, which matches the README.
- Label Sma on the page reads "Basma Smart (Iraq), ... email 2026-11-24 with 21 new codes". The README's credit (Basma Smart, email 2026-11-24, label Sma) matches the person and date.
- CPU time: the original-runs log sums to 2225.9 s. The README says 2226 and HOW_WE_FOUND_IT.md says 2225.9: consistent. chain.tsv lists 8 steps from 2168 to 2175.
- Neighbouring cells: A(27,8,10) = 1765 and A(27,8,9) = 1054 on the live page. That agrees with "the largest was 1765".
- Scope sentence (first paragraph under "## What"): it claims a list of 2175 distinct weight-10 length-28 words at minimum distance 8, above lower bound 2167 and not above upper bound 7016 as fetched at the stated time, plus the complement cell. Every part of this is established above, and it claims nothing more.
- Credits: the table author (A. E. Brouwer), the start code's author (Basma Smart, label Sma), the method authors (Rosin; Echols for the seeded variant) and Lysenstoen are all named. The upper-bound author (Schrijver) is cited.
- Overclaim words: a grep for solved, first ever, breakthrough, world record, record-breaking, unprecedented, best known and new record found none. "Optimal" appears only in "Not an optimal code" and "Not optimal".

## Problems found

None that are material. Minor, informational only:
- HOW_WE_FOUND_IT.md (labelled "contributor text, unverified") says that at 2172 words two seeds found a code. The shipped logs/original-runs.tsv lists one run per size, so I could not check this from the package. It also has a stray sentence, "(Penalty 2 means one pair at distance 6.)", with nothing for it to refer to. Neither affects the claim.
- The package does not mention arXiv:2610.24025 or arXiv:2611.24958. I checked both, and neither has a value for this cell.

## Reasoning

Every clause of the bank's success criterion holds for this object and cell:
- an explicit list of distinct words with the right length and weight;
- all pairs at distance at least 8, with d even;
- M = 2175 strictly above the live table's lower bound 2167, with the mirror cell considered;
- strictly above every arXiv value for the cell (Echols 2103, Rosin 2028, none in Lysenstoen or the two newer papers);
- not above the tabulated upper bound 7016.

The package's scope sentence claims no more than this, and its credits are complete.

pass: true
