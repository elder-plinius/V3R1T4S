# CRITERION verdict: constant-weight-codes, cell A(31,10,14)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T05:11:10Z

## 1. Bank entry

One curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-01T05:08:56Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.

A script in my scratch folder took the two quoted lines from the review brief and compared them by string equality with the `success_criterion` and `verification_method` fields of the entry with id `constant-weight-codes`:

```
found 1
success_criterion equal: True
verification_method equal: True
```

Both texts match character for character.

## 2. Independent all-pairs check

I wrote my own check from the verification method before I read anything in verify-it-yourself/. It reads every non-`#` line as a Python int (base 2) after checking for length 31 and a 0/1 alphabet, asserts that the popcount is 14 for every word and that all words are distinct, and takes the minimum popcount(x ^ y) over all pairs.

- `shasum -a 256 object/A-31-10-14-1777words.txt`: 4108e488a7b16012d5428241a709b78d01fd0a5ee5e3506ebdff875b0c68cdef (matches the claim)
- Output: `M 1777 min_distance 10 pairs 1577976 all_weight 14 distinct True`
- My own distance distribution: `10:132622 12:265661 14:334029 16:458585 18:260772 20:105833 22:16614 24:3129 26:380 28:351`. After my check I ran the claimant's verify-it-yourself/check_cw.py. It printed the same distribution and `PASS`. That checker takes the table bounds as arguments and does not re-fetch the table, so my own fetch below is the one that counts for the criterion.

## 3. Table cell and mirror

One curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-01T05:08:58Z: HTTP 200, sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef. This is the same sha256 that the-record-we-beat/RECORD.md gives for the claimant's fetch, so the page has not changed since then.

Section "Bounds on A(n,10,w)", row n = 31, column w = 14 (the columns start at w = 6, so this is the ninth cell, and its link name a31.10.14 confirms the column):

```
<td><a href="cwc/d10/a31.10.14.1771H">1771</a><sup>Mea</sup>-13519<sup>Po</sup></td>
```

- Lower bound 1771. 1777 > 1771, a strict improvement of 6.
- Upper bound 13519 (Po: Sven Polak, arXiv:1703.05171). 1777 <= 13519. I also computed the restricted Johnson recursion A(n,10,w) <= floor(n/w * A(n-1,10,w-1)) with A(m,10,5) = floor(m/5): A(31,10,14) <= 38931. 1777 is below both bounds.
- d = 10 is even.
- Mirror cell: the table lists only w <= n/2. A(31,10,17) has no separate entry and equals A(31,10,14) under complement, so the same bounds 1771 and 13519 apply. The README states the mirror explicitly.
- arXiv papers. Echols, arXiv:2608.13906, Table 1 (HTML v1) lists `31 | 10 | 14 | 1538 | 1539 | +1`. Its value 1539 is below 1777. Lysenstøen, arXiv:2607.19550, covers only d = 6 cells (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)), so it has no value for this cell. An arXiv search for "constant-weight codes", newest first, turned up nothing newer that reports this cell. The newer papers that improve bounds cover only d = 4 and d = 6 (Iskandar 2611.24958, Dzoba 2610.24025) or d = 8, w = 8 (Lin 2611.03682).

The criterion holds for this object and this cell.

## 4. Package statements

Facts I checked against the object or the live pages:
- 1777 words, length 31, weight 14, minimum distance 10, distinct: true (section 2).
- Cell values 1771 (Mea) and 13519 (Po), and the label meanings: true. The page reads "Mea: Benjamin Meadows, A(30,12,9) ≥ 45 and more (emails, 2026-11-26,27,28)", "Po: Sven Polak ... arXiv:1703.05171" and "Bo: Jordan Boisclair, email 2026-08-22, 2026-08-30, 2026-11-20".
- Start code: the A(30,10,14) cell links to cwc/d10/a30.10.14.1467H with label Bo. One curl request returned HTTP 200, sha256 b42a6a0689f59a481c48d0736e1db63bb12c3f16b30e745247eaa93d244ba9a3 (matches RECORD.md), and 1467 words of weight 14. I appended a 0 to every word (x << 1); 1179 of the object's words then appear in the start code, exactly the README's figure "shares 1179 of its 1777 words".
- Chain: how-we-built-it/chain.tsv has 238 steps; step 1 has size 1540, step 232 size 1771, step 238 size 1777. This is consistent with the README's "238 chained runs" and with the credit line saying the table's 1771 is step 232 of the same chain. I did not replay the chain; that belongs to another role.
- Echols lists 1539 for the cell: true. Lysenstøen lists no value: true. Rosin, arXiv:2603.00174, is "Automated Discovery of Improved Constant Weight Binary Codes" and describes a tabu search at the level of bit swaps, so the method credit is accurate.

Scope sentence: the first paragraph under "## What" claims only that the listed code has these properties and lies between 1771 and 13519 in the cell as fetched, plus the complement cell. That is exactly what is established. "## Not claimed" disclaims optimality, a new method, maximality and table inclusion. It discloses that the current lower bound 1771 is the same contributor's earlier code.

Credits: Brouwer for the table and the hosted start code, Boisclair for the start code, the table entry's author (Mea, the contributor himself, stated plainly), Rosin and Echols for the method, and Lysenstøen as a compared source. All are present.

Wording: a case-insensitive grep of the package's .md, .csv and .txt files for solved, first ever, breakthrough, world record, unprecedented and state of the art found nothing. The only hit for "novel" was "novelty review".

## Problems found

None material. One minor point: the last bullet of HOW_WE_FOUND_IT.md says "The novelty review in panel/ reports its own check", but the package has no panel/ folder at the moment. That file is headed "contributor text, unverified", and the sentence claims nothing about the object.

## Reasoning

The bank text matches the brief. My own all-pairs check confirms a valid (31,10,14) code of 1777 words. The live table cell shows lower bound 1771 and upper bound 13519, so 1777 is a strict improvement and does not exceed the upper bound. The mirror cell is covered by complement. No arXiv paper I could find gives a value at or above 1777. The package's statements I could check are true, and its scope claims no more than this.

pass: true
