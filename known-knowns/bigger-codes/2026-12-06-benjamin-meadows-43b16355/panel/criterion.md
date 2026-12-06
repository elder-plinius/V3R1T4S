# CRITERION verdict: constant-weight-codes, cell A(22,4,7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-06T14:21:41Z

## 1. The bank entry

One plain curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-06T14:17:03Z: HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.

A script in my scratch folder walked the JSON, found exactly one object with id constant-weight-codes, and compared its fields with the text quoted in the brief by string equality:

```
entries_found 1
success_criterion identical: True len 582 582
verification_method identical: True len 413 413
```

The quoted criterion and method are the bank's text, character for character.

## 2. My own all-pairs check

I wrote this check from the bank's verification method before opening verify-it-yourself/. It reads each word as a Python int, checks length 22 and the 0/1 alphabet, popcount == 7 for every word, distinctness, and popcount(x ^ y) for every pair, with no sampling:

```
sha256 43b16355438e74b63a1de5327498da7ab7be6bcce55e3ff0933288cf9da55cd3
malformed_lines 0
M 8356
all_weight_w True
distinct True
pairs_checked 34907190 expected 34907190
min_distance 4
violations 0
PASS
```

A separate script of mine computed the distance distribution `4:514225 6:3173677 8:9856549 10:12858894 12:7185344 14:1318501 total 34907190`. That is the same distribution RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md print. After my own checks I ran the claimant's verify-it-yourself/run_checks.sh on a copy in my scratch folder. It printed the expected output, including the three rejected planted bugs, and ended in `PASS`.

## 3. The table cell, its mirror, and the bounds

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-06T14:17:05Z: HTTP 200, 131381 bytes, sha256 400c51a900910af97204f5a9042e5bb5f7f2ab4cec8c6ad40a542d477c18ef7d. This is the same sha256 that the-record-we-beat/RECORD.md records for the claimant's 13:54:15Z fetch, so both of us read the same page.

- Section "Bounds on A(n,4,w)", which says "For now, lower bounds only." Row n = 22 lists w = 3 to 11 as `73.`, `385.`, `1386.`, `3927`, `8338`, `16527`, `25902`, `37127`, `40624`. The w = 7 cell is `<td>8338<sup>p</sup></td>`. Label p means "using partitions, see [BSSS] ... Most of these bounds are from the Brouwer-Etzion paper."
- Mirror cell: the table prints only w up to n/2, so A(22,4,15) has no separate entry. Under complement symmetry it is the same entry, 8338. I considered the mirror, and the package also states the A(22,4,15) consequence.
- d = 4 is even.
- 8356 > 8338, a margin of 18. The improvement is strict.
- Upper bound: the d = 4 section prints none. I computed the iterated Johnson bound with both parts of the first Johnson bound, as in the page's own note, recursing down to A(m,4,2) = floor(m/2). Output: `johnson_A(22,4,7) 10032`, `johnson_A(22,4,15) 10032`. 8356 ≤ 10032 holds.
- An older commented-out note in the page source lists `A(22,4,7) ≥ 8252`. That is below the live 8338 and does not change the result.

arXiv. I fetched each abstract page and PDF once (all HTTP 200) and read the text:

- arXiv:2608.13906 (Echols): Table 1 lists 124 cells, none with d = 4. No value for A(22,4,7) or A(22,4,15).
- arXiv:2607.19550 (Lysenstøen): covers d = 6 cells only. No value for this cell.
- arXiv:2611.24958 (Iskandar), which the package also cites: its 13 code files are A16_4_7, A20_4_5, A25_4_6, A29_4_5, A29_6_5, A36/38/39/44/54/55/60/62_4_5. None is this cell.
- "Any newer arXiv paper": one arXiv search for "constant weight" codes, newest first, gave 177 results. The first 25 included three relevant newer papers, and I fetched each PDF once:
  - arXiv:2610.24025 (Dzoba): A(n,6,w) cells only.
  - arXiv:2610.10973 (Chee): asymptotic G-invariant packings.
  - arXiv:2611.03682 (Lin): weight-8, distance-8 codes for kissing numbers.

  None of them mentions an A(22,4,·) cell.

M is therefore strictly greater than every value I could find for this cell, and it does not exceed the computed upper bound.

## 4. Package text against the object, the logs and the live pages

Scope sentence (first paragraph under "## What"): every fact in it holds. These are the file name and sha256, 8356 distinct words of length 22 and weight 7, minimum distance 4, the complement cell, the lower bound 8338 from the fetch recorded in RECORD.md, and the Johnson bound 10032. It claims a lower bound only. "## Not claimed" disclaims optimality, a new method, maximality and any symmetry.

Words: grep finds no "solved", "first ever", "breakthrough", "world record" or "new record". The only occurrence of "record" in this sense is the package's required folder name and heading, "The record we beat".

Credits: these entries are present:

- Brouwer's table with its Last-Modified date.
- [BSSS] 1990 and Brouwer and Etzion 2011, the sources behind label p and the partition-product start code.
- The four partition files, with URL, Last-Modified date and sha256 in RECORD.md.
- Echols and Lysenstøen, with arXiv numbers.

(a) No code by others is copied into the package. There are no .pk files. how-we-built-it/rebuild.sh downloads the four partition files and pins them by URL and sha256. I fetched the four files once each (HTTP 200). Their sha256 values match the pinned ones. With them, how-we-built-it/construct_product.py, run from a copy in my scratch folder, produced the 8338-word start code with sha256 02b8acf9106bce1929e11bed3f0884fe5d359dc4cc833b4cea81437ba44891a0, the value recorded for stage 1. My checker shows that code has minimum distance 4. Its terms are 924 + 5889 + 1512 + 13, as in how-we-built-it/COMMANDS.md and logs/construct_small.log.

(b) Times against the logs:

- Stage 4: "607 s" / "607.4 s" matches `SUCCESS tid 0 iter 26960613 time 607.445 size 8356` in logs/stage4-original-run.log. The batch log shows elapsed 608.6.
- Stage 2: "about 80 s" matches the last improvement at `time 78.372`. The original command passed a 1200 s wall-clock limit, so this is the time to reach 8347, not the length of the run.
- Stage 3: "about 2 s" matches 1.197 s to build adjacency plus 0.497 s of search in logs/stage3-original-run.log. logs/stage3-batch.log records 3.3 s elapsed including start-up.
- Replay: "574 s" appears only in verify-it-yourself/RECEIPTS.md. logs/rebuild-run.log contains no timing, so no log in the package can confirm or contradict it. I could not replay stages 2 to 4 here because this machine has no GCC with libstdc++.

(c) Counts against the code and logs:

- C(22,7) = 170544, which is the `V 170544` in the logs.
- The stage-2 removal size is pertbase + rng % (4·pertbase + 1) = 8 to 40, times 4 with probability 1/100. A restart after more than 2000 stagnant iterations happens with probability 1/4. Both match the README and COMMANDS.md.
- The seed formulas match the sources: 1234567 + start second, and SEEDBASE + 0x9e3779b9 + start second.
- 730000 + 2·911 + (1796375321 mod 1000) = 732143.
- The stage-4 log has 42 bestconf (improvement) lines. Script seconds 1796375280 to 1796375360, times two program seconds each, give 162 pairs.
- The start seconds convert to 2026-11-28T05:58:26Z, 2026-12-01T19:01:38Z and 2026-12-04T09:08:41Z, as stated.
- "Shares 7977 words with the 8338-word start code": my overlap count gives 7977.
- "Shares 7976 with the 8348-word code of stage 3": I could not check this without a stage 2–3 replay.
- The three replay diffs match a fresh diff of each original against its replay source.
- HOW_WE_FOUND_IT.md's list of failed cells, their times (about 900 s each, 459 s for A(23,4,8)) and the cells with no logged result all match logs/stage4-batch.log. Every target there is at least 0.1% above the table value. For example 8356/8338 = 1.00216, and the lowest is 23491/23467 = 1.00102.

(d) Statements that point outside the package, none of them used for the criterion:

- HOW_WE_FOUND_IT.md says "The novelty review in panel/ reports its own check", but there is no panel/ folder in the package as reviewed.
- HOW_WE_FOUND_IT.md describes a derived-code closure computation "rebuilt 2026-12-05 over the whole table" (at most 8096 words for this cell). No script or log for it is in the package. It sits under "What was not established" and is labelled as the contributor's own computation.
- README.md and COMMANDS.md cite open claim #1349 and other claims (A(22,4,8), a 41468-word A(23,4,9)). Stages 1 to 3 of #1349 are rebuilt inside this package, so the object does not depend on any file outside it.

## Problems found

None that bear on the criterion or overstate the result. These are minor and not material:

1. The panel/ reference and the 2026-12-05 derived-code closure run point to a folder and a computation that are not in the package as reviewed (see (d)).
2. The 574 s replay time and the 7976-word overlap with stage 3 are not supported by any log in how-we-built-it/logs/ and could not be checked on this machine.
3. "Stage 2 took about 80 s" is the time to reach the result. The run itself had a 1200 s limit.
4. Iskandar (arXiv:2611.24958) is compared against in "## Compared to" but is not listed under "## Credits". That paper has no code for this cell, so no prior code is left uncredited.

## Reasoning

The bank's criterion, verified word for word, requires each of the following, and each holds for this object:

- An explicit list: 8356 words.
- Distinct, length 22, weight exactly 7, all 34907190 pairwise distances at least 4, with d = 4 even.
- M strictly greater than the lower bound in the live (22,4,7) cell: 8356 > 8338, with the mirror cell A(22,4,15) being the same entry.
- M strictly greater than any value for this cell in the named arXiv papers and in every newer constant-weight paper I found: none lists one.
- M not above the upper bound: none is printed, and the computed Johnson bound is 10032.

The scope sentence claims exactly this and nothing more. Every checkable fact in the package that I tested against the object, the logs, the source code and the live pages was true. The open items above are side details that the criterion does not depend on.

pass: true
