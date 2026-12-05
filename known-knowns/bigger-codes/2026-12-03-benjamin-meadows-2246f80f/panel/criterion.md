# CRITERION verdict: constant-weight-codes, cell A(26,8,9)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-03T23:29:03Z

## 1. Bank entry compared with the quoted criterion

One curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-03T23:26:46Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. Exactly one entry has id constant-weight-codes. A script in my scratch folder read the two `> ` quote lines straight from the review brief and compared them with the entry's fields:

```
sc equal (brief file vs bank): True
vm equal (brief file vs bank): True
```

(success_criterion 582 characters, verification_method 413 characters, identical.)

## 2. My own all-pairs check

I wrote my own checker from the verification method before opening verify-it-yourself/. It reads each 0/1 row as a Python int, asserts length 26 and alphabet {0,1}, popcount == 9 for each word, all words distinct, and popcount(x ^ y) over all pairs. Output on object/A-26-8-9-891words.txt:

```
sha256 2246f80fb08cdb2b33e157565fd96bc150d00ef088e66ac196fe1d5d20173120
header_lines 1 rows 891
M 891 distinct 891 pairs 396495 min_distance 8 pairs_below_d 0
all weights == 9 ; result OK
```

`shasum -a 256` gives the same hash, matching the brief, README.md and INDEX.csv. A second script of mine gives the distance distribution `8:83252 10:38040 12:184861 14:58928 16:28859 18:2555 total 396495`, the same as the expected output printed in RUN_IT_YOURSELF.md. I did not run the claimant's checker; I read run_checks.sh afterwards. It takes the bounds 890 and 1901 as fixed arguments instead of fetching the table again. My own fetch below covers the "re-fetch at check time" step.

## 3. The table cell, its mirror, and the bounds

One curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-03T23:26:46Z: HTTP 200, 131004 bytes, Last-Modified Thu, 03 Dec 2026 01:01:20 GMT, sha256 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7. That is the same page hash and Last-Modified that the-record-we-beat/RECORD.md records, so the table has not changed since the claimant's fetch. In the section "Bounds on A(n,8,w)", the columns are w = 5..14 and row n = 26, column w = 9 reads:

```
<td><a href="cwc/d8/a26.8.9.890H">890</a><sup>E</sup>-1901<sup>Po</sup></td>
```

- Lower bound 890 (label E: William Echols, arXiv:2608.13906). Upper bound 1901 (label Po: Sven Polak, arXiv:1703.05171). Both label meanings come from the page's reference list.
- M = 891 > 890: the improvement is strict, by 1 word.
- M = 891 <= 1901: the code does not exceed the upper bound. As an extra sanity check, my own recursive Johnson bound gives A(26,8,9) <= 2600, which is also not exceeded.
- d = 8 is even.
- Mirror cell A(26,8,17): the table only lists w <= n/2 (its columns stop at 14), so A(26,8,17) is the same entry through complement symmetry and has no separate value. The complement of the object is a weight-17 code with the same distances, so the claim covers both cells.

Other values for this cell in the arXiv papers that the criterion names:
- arXiv:2608.13906 (Echols; abstract page 200, PDF 200, v1 only): Table 1 has the row `26 8 9 887 890 +3`, so its value is 890 and 891 is strictly greater. The paper's data repository has a file codes/26_8_9_890.txt (GitHub API tree, HTTP 200, not truncated).
- arXiv:2607.19550 (Lysenstoen; abstract 200, PDF 200): it is about d = 6 cells, and the full text has no A(26,8,9) or A(26,8,17) value.
- Newer arXiv papers: I ran one arXiv API query (HTTP 200) for abstracts containing "constant weight" or "constant-weight", sorted by submission date, 40 most recent. The relevant newer papers were 2611.24958, 2610.24025, 2611.03682 and 2608.20287. I fetched each PDF (all HTTP 200) and searched the text. None gives a value for A(26,8,9) or A(26,8,17). This search covers abstracts that use that phrase. It cannot prove that no paper anywhere has the cell. However, the table was updated on 2026-12-03 and already reflects the recent arXiv results (label E), which supports the result.

## 4. Package text against the object and live pages

What I checked and found true:
- README.md "## What" first paragraph, the scope sentence: 891 distinct words, length 26, weight 9, minimum distance 8, also A(26,8,17) by complement, above lower bound 890 and not above upper bound 1901 as recorded in RECORD.md from the 2026-12-03T22:54:37Z fetch. Each part matches my check and my own fetch of the table. The sentence claims nothing beyond these facts.
- "all 396495 pairs" = 891*890/2. True.
- Start code: one request to https://aeb.win.tue.nl/codes/cwc/d8/a26.8.9.890H (HTTP 200, 7129 bytes, Last-Modified Sun, 02 Aug 2026 11:05:44 GMT, sha256 869b2a22ad9dd9cba016540c03af7fd3de438c761d7019778a172b37ab898c3b). The hash matches RECORD.md and RUN_IT_YOURSELF.md. I parsed it myself: 890 distinct hex words, weight 9, minimum distance 8. "the final code shares 856 of its 891 words with the start code": my script gives `shared (MSB-first) 856`. True.
- Echols lists 890 for the cell; Lysenstoen lists no value. Both true (see section 3).
- Rosin arXiv:2603.00174 exists with that author and title. CWBC is MIT per the GitHub API (`"spdx_id": "MIT"`). how-we-built-it/LICENSE-CWBC holds the MIT text with Rosin's copyright.
- Credits: the start code's author (Echols), the table entry's author (Echols, label E), and the method's authors (Rosin for the bit-swap tabu search, Echols for the seeded variant) are all credited. So are Brouwer (table and hosted file) and Polak (upper bound, under "In numbers").
- "## Not claimed" correctly limits the claim: not optimal, one cell plus its complement, not a new method, maximality not checked, not yet in the table.
- A grep of README.md, HOW_WE_FOUND_IT.md, RECORD.md, RUN_IT_YOURSELF.md, INDEX.csv and how-we-built-it/COMMANDS.md for solved, first ever, breakthrough, world record, new record, state of the art and unprecedented found no matches.

## Problems found

None that affect the claim. Two minor wording points, both outside the scope sentence:
- README.md says the rebuild takes "roughly the original CPU time above" (462 CPU s). The replay output in how-we-built-it/logs/rebuild-run.log and RUN_IT_YOURSELF.md reports `cpu 1287.4` for the same run, about 2.8 times longer. This is a runtime estimate, not a statement about the code.
- HOW_WE_FOUND_IT.md (labelled "contributor text, unverified") says "The novelty review in panel/ reports its own check". The package has no panel/ folder at present, so that pointer depends on the review files being added later.

## Reasoning

The object is a valid (26,8,9) constant-weight code of 891 words. My independent all-pairs check confirms this, and the hash matches the claim. The live table cell, fetched at check time and unchanged since the claimant's fetch, gives lower bound 890 and upper bound 1901. 891 is strictly above 890 and not above 1901. The mirror cell is the same entry. d is even. The value 890 in Echols's paper and the lack of any value in Lysenstoen's paper or in the newer arXiv papers I found are both below 891. The bank's criterion text matches the brief character for character. The scope sentence states no more than these checks establish, the credits are complete, and no banned wording is used. The two minor points above are not material.

pass: true
