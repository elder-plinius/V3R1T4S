# CRITERION verdict: brouwer-mixed-binary-ternary-codes, cell N(3,11,3)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:38:56Z

## 1. Bank entry

One curl request at 2026-12-01T03:35:41Z to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.

A script in my scratch folder loaded the JSON, found exactly one entry with id brouwer-mixed-binary-ternary-codes, and compared its fields with the brief's quoted text by string equality:

```
found 1
success_criterion equal: True
verification_method equal: True
```

The quoted criterion matches the live bank, character for character.

## 2. My own all-pairs check

I wrote this check from the definition before opening anything in verify-it-yourself/. Method: m = 3, n = 11, d = 3. For every word I generate every string in {0,1}^3 x {0,1,2}^11 at Hamming distance 1 or 2 from it (25 + 289 = 314 neighbours per word) and look each one up in the set of words. Two words at distance 1 or 2 would show up as a hit, and two words at distance 0 would show up as a duplicate. So zero hits plus zero duplicates covers all 833279076 unordered pairs, with no sampling. A second script counted the pairs at distance exactly 3 over the radius-3 neighbourhood of every word.

```
sha256 83ff2137117ca24fb832065ffebfcd16fcdf08d70f861296e5bab2af18eb8f4e
M (lines) 40824
alphabet/length violations 0
distinct 40824 duplicates 0
probes radius1+2 12818736 hits at distance 1 or 2 0
pairs at distance 3 found from first 2000 words 153290
min distance 3
---
ordered 3117204 pairs at distance 3 1558602
```

Mutation check of my checker: I appended a word at distance 1 from the first word, and the checker reported `hits at distance 1 or 2 6` and `min distance NOT 3`. I appended a word with a 3 in a binary place, and it reported `alphabet/length violations 1`. Both mutations were caught.

Result: sha256 83ff2137...8f4e, M = 40824, all words distinct, all alphabets correct, minimum distance 3. My count of distance-3 pairs (1558602) equals the distance-3 entry in the package's stated distribution.

I also checked the stated construction against the object, with a separate script in my scratch folder:

```
|C| 729 min weight 3
cosets of C 243
blocks 56 each 729 words, one binary prefix, one coset: True distinct (b,coset): 56
incompatible coset pairs among the 56: 0
vertices 1944 edges 173016
pairs 833279076 margin 729
```

The object is exactly 56 consecutive blocks of 729 words. Each block has one 3-bit prefix and one coset of the ternary [11,6,3] code with generator [I6 | A], built from the matrix in the page comment. The 1944-vertex graph has 173016 edges, as the package states.

## 3. Live table cell and literature

One curl request at 2026-12-01T03:36:44Z to https://aeb.win.tue.nl/codes/23codes.html: HTTP 200, 51985 bytes, sha256 652d59273303e54edef4915dd5dbb076b42bfc3f66a3bc9057d49d2bbd4c03d4. This hash is identical to the one in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

In section "d = 3", the second table has header `m\n | 8 9 10 11 12 13 14`. In row m = 3, the cells in order are 1944-2464 (n=8), 5832-6846 (n=9), 17496-18589 (n=10), then:

```
<td>40095-52488</td><!--Codigo-->
```

That is n = 11. Lower bound 40095, upper bound 52488. The note says the bound was "announced by Código ... No explicit construction was given". The HTML comment `11T03D_D3_40095` gives the six-row matrix and "55 cosets of a 3^6 code".

- 40824 > 40095: yes, strictly greater by 729.
- 40824 <= 52488: yes.
- m = 3 >= 1 and n = 11 >= 1: yes.

Literature: one arXiv search at 2026-12-01T03:37:05Z ("mixed binary ternary codes", all fields, newest first), HTTP 200, sha256 3384592245573af43c622f0f0bd3935f9e9df92d762eaa2a86ba974eb34796f8, 10 results. The only one on mixed binary/ternary codes is arXiv:1606.06930 (Litjens, semidefinite upper bounds, already cited on the page). No result gives a lower bound for N(3,11,3), and the strings "40824" and "N(3,11,3)" do not appear in the results page. The live page also cites a Nov. 2026 preprint by Jiang Chang, but it concerns m = 2 and the m = 2 cells, not N(3,11,3). I found nothing on arXiv at or above 40824.

## 4. Package statements

I read README.md, "## Not claimed", "## Credits", HOW_WE_FOUND_IT.md, how-we-built-it/COMMANDS.md, the-record-we-beat/RECORD.md, RUN_IT_YOURSELF.md and INDEX.csv.

- Scope sentence (first paragraph under "## What"): 40824 distinct words, 3 binary then 11 ternary places, minimum distance 3, above lower bound 40095 and not above upper bound 52488, as recorded from the fetch at 2026-12-01T03:17:43Z. Every part is established by sections 2 and 3, and it claims nothing more.
- Checkable facts are true: the margin is 729 (one coset); 56 * 729 = 40824; there are 8 * 243 = 1944 cosets; the graph has 173016 edges; there are 833279076 pairs; the distance-3 count matches; the page sha256, Content-Length 51985, cell text and quoted comment match my fetch. The README quotes "No explicit construction was given" correctly, and it is correct that the construction appears only in an HTML comment. The Date, Last-Modified and ETag headers in RECORD.md were not re-read, because I made only one request. Since the page bytes are identical they are plausible, but I did not verify them. They are not material to the criterion.
- Credit to Código: stated plainly in the README "What" section, in "Not claimed" ("the base code C and the use of its cosets with fixed binary digits are Código's; this package adds one coset"), and in "Credits". The package does not present the construction as new.
- The table's author is credited: A. E. Brouwer's page, and the [BHÖS] paper with the same citation the page gives (IEEE Trans. Inform. Theory 44 (1998) 140-161). The method's source is credited: Andrade, Resende and Werneck, J. Heuristics 18 (2012) 525-547.
- A grep for solved / first ever / breakthrough / world record / new record / best known / unprecedented / optimal found only "Not optimal" and "Not an optimal code", which are disclaimers.
- Limits are stated: not optimal, 56 not shown to be the most cosets that fit, maximality not checked, relation to Código's 55 cosets unknown, and the [I6 | A] reading flagged as an interpretation that the claim does not depend on.

Minor and not material: the object's header line spells the name "Codigo" without the accent, the same way as the page's own HTML comment. RECORD.md joins the note's line breaks into spaces.

## Problems found

None material.

## Reasoning

Each part of the bank criterion holds:
- the explicit list of M = 40824 distinct words in {0,1}^3 x {0,1,2}^11 is present;
- an independent script (mine) checked every pair and found minimum distance 3;
- M is strictly greater than the live lower bound 40095 for N(3,11,3), re-fetched today and identical to the claimant's copy, and not above the upper bound 52488;
- the arXiv search on the day found no value at or above M.

The package states only what these checks establish, credits Código for the base code and the coset construction, credits the table and the method sources, and uses none of the words "solved", "first ever", "breakthrough" or "world record".

pass: true
