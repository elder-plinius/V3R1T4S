# CRITERION verdict: constant-weight-codes, cell A(22,4,8)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-06T14:21:23Z

## 1. Bank entry

One plain curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-06T14:16:46Z: HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.

A script in my scratch folder found exactly one entry with id constant-weight-codes and compared its fields with the text quoted in the brief by string equality:

```
matches 1
success_criterion identical: True
verification_method identical: True
```

## 2. My own all-pairs check

I wrote this check from the verification method before I opened anything in verify-it-yourself/. It reads every non-comment line as a Python int, asserts length 22 and alphabet 0/1, popcount == 8 for every word, all words distinct, and computes popcount(x ^ y) for every pair. As a second, independent test it confirms that no 7-subset lies inside two words (for weight 8 this is the same as distance at least 4). Output:

```
sha256 f169f6d11aa0fb2dc392223b0839de3f9c4c2b154e28b7fbc5d136178ebec677
M 16545
pairs 136860240 min distance 4 secs 11.2
7-subsets covered twice 0
ALL OK
```

The pair-distance distribution I computed separately is `4:1258083 6:8426685 8:30373787 10:47690069 12:36101085 14:11718790 16:1291741`. That matches the distribution printed in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md. Only after this did I read verify-it-yourself/check_cw.py. It checks the same properties on all pairs, with no sampling.

## 3. Brouwer's table, the mirror cell and the upper bound

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-06T14:16:48Z: HTTP 200, 131381 bytes, sha256 400c51a900910af97204f5a9042e5bb5f7f2ab4cec8c6ad40a542d477c18ef7d. That is the same sha256 as the page recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

- In section "Bounds on A(n,4,w)" ("For now, lower bounds only"), row 22 has the columns w = 3..11: `73. 385. 1386. 3927 8338 16527 25902 37127 40624`. The w = 8 cell is `<td>16527<sup>p</sup></td>`, and footnote p means "using partitions".
- The mirror cell is A(22,4,14). The table lists only w ≤ n/2 = 11, so A(22,4,14) is this same entry by complement symmetry. The README states the complement cell.
- 16545 > 16527, a margin of 18.
- d = 4 is even.
- The table prints no upper bound for d = 4. My own recursive Johnson bound (A(n,4,2) = floor(n/2), A(n,4,w) ≤ min(floor(n·A(n-1,4,w-1)/w), floor(n·A(n-1,4,w)/(n-w))), with complement symmetry) gives 20674 for A(22,4,8) and for A(22,4,14). The plain packing bound C(22,7)/8 gives 21318. 16545 is below both. 20674 is the value the package states.

## 4. arXiv papers named in the criterion, and newer ones

I fetched each page once with curl, and every request returned HTTP 200.

- arXiv:2608.13906 (Echols). I parsed all 124 rows of Table 1. The d values are 6, 8, 10, 12 and 14, with no d = 4 row. The only n = 22 row is (22,6,8).
- arXiv:2607.19550 (Lysenstøen). Every cell it names has d = 6.
- arXiv:2611.24958 (Iskandar). Table 1 has 13 rows. Its d = 4 rows are n = 16, 20, 25, 29, 36, 38, 39, 44, 54, 55, 60 and 62, with no (22,4,8) row.
- Newer papers: I ran one arXiv API query (sorted by submission date, 40 results, back to July 2026) for constant-weight code papers. It also lists arXiv:2610.24025 (Dzoba, 16 Oct 2026, new lower bounds from prescribed-automorphism search). Its HTML version names only d = 6 and d = 8 cells, with no (22,4,8) cell and no number from 16500 to 16599. arXiv:2611.00173 is an upper bound for A(19,6,8) and does not concern this cell.

No arXiv value for this cell reaches 16545, so the strict improvement holds against every source the criterion names.

## 5. Package statements checked

- The scope sentence (first paragraph under "## What") claims 16545 words, length 22, weight 8, distance 4, the complement cell, more than 16527 at the stated fetch, and not above the Johnson bound 20674. Sections 2 and 3 above confirm each of these. It claims no more than that.
- Banned words: a case-insensitive grep of every .md file for solved, first ever, breakthrough, world record, record-breaking and unprecedented found nothing.
- No third-party code is copied into the package. Only object/ holds 22-character 0/1 lines. The start code is not included. how-we-built-it/rebuild.sh downloads the five partition files from Brouwer's site and checks each against a pinned sha256. I downloaded each file once at 2026-12-06T14:18:35Z (all HTTP 200), and all five sha256 values match RECORD.md and rebuild.sh. The scripts in original/ load a helper from another repository by path. That repository's code is not in the package, as the README says.
- Stage 1 is reproduced. I ran how-we-built-it/construct_product22_8.py on those files and got 16527 words, sha256 6efb5033284840748143dbe27cc7433aad22d5c5fe9fee677ba270701057cdff, the recorded value. The term sizes 51, 4620, 10591, 1260 and 5 match COMMANDS.md and logs/stage1-original-run.log. My check shows this start code itself has minimum distance 4. It shares 15251 words with the object, the number stated in the README.
- Run times against the logs:
  - Stage 2 is stated as 7.4 s / 7.40 s and 84294 iterations. The log line is `SUCCESS tid 0 iter 84294 time 7.39972 size 16529`.
  - Stage 3 is stated as 17.2 s / 17.22 s and 329047 iterations. The log line is `SUCCESS tid 0 iter 329047 time 17.2209 size 16545`.
  - The batch logs show elapsed 9.8 s and 18.4 s for these cells, which includes process start-up.
  - logs/rebuild-run.log matches the replay output in RUN_IT_YOURSELF.md line for line.
- Seeds: 1000 + 1796154269 mod 100000 = 55269, and 730000 + 4·911 + 1796376221 mod 1000 = 733865, both as stated. The seconds convert to 2026-12-01T19:44:29Z and 2026-12-04T09:23:42Z, matching the stated dates.
- HOW_WE_FOUND_IT.md's account of the 2026-12-04 batch matches logs/stage3-batch.log: A(23,4,8) killed at 459.3 s, the 41456-word A(23,4,9) hit, no result logged for (22,4,9), (26,4,7) and (25,4,8). Its target of 16545 is at least 0.1% above 16527.
- Credits:
  - Brouwer is credited for the table cell, with URL, Last-Modified date and fetch time.
  - The table label p is credited to BSSS (1990) and Brouwer and Etzion (2011), and these are also credited as the authors of the construction.
  - Brouwer's five partition files are credited, with URLs, Last-Modified dates and sha256 in RECORD.md.
  - The helper repository used in the original stage-1 run is credited.
  - Echols and Lysenstøen are named as compared sources.

## Problems found

None material. Minor points that do not change the verdict:

1. The README's "15 s" replay time comes from verify-it-yourself/RECEIPTS.md, and the README says so. logs/rebuild-run.log has no timing, so the logs neither confirm nor contradict it.
2. I could not check the README's count of 15246 words shared with the 16529-word stage-2 code, or the claim that each seed window held exactly one matching pair. Both need the C++ replay, which requires GCC's libstdc++, and this machine has no GNU g++. The criterion needs neither, and the reproduce role covers them.
3. HOW_WE_FOUND_IT.md is marked "contributor text, unverified". It cites "the novelty review in panel/", which is not in the package, and it describes a derived-code closure computation (2026-12-05: 15180, 15305 and 16205 words) whose run and logs are not in the package. RECORD.md says the copy of the table page is kept outside the folder, but its sha256 matches my own fetch.
4. The README's arXiv comparison names 2608.13906, 2607.19550 and 2611.24958 but not 2610.24025. That paper has no d = 4 cell (section 4), so this is a gap in what the package lists, not an overstatement.
5. The helper repository is credited without a commit or date. No code or data from it is in the package, and the start code the package uses is rebuilt from Brouwer's own files.

## Reasoning

Each part of the bank's criterion holds for this object and cell:
- explicit list: yes
- distinct words: yes
- length 22: yes
- weight 8: yes
- all pairs at distance at least 4: yes, every pair checked
- d even: yes
- M = 16545 strictly greater than the live lower bound 16527 in the (22,4,8) cell: yes
- mirror cell considered: yes, the same entry
- strictly greater than every value in the named arXiv papers and the newer ones I found: yes, none lists this cell
- not above the upper bound: yes, 16545 ≤ 20674 by the Johnson bound

The bank entry matches the brief's quoted text exactly. Every package statement I could check against the object, the logs and the live pages is true. The scope sentence claims nothing beyond what is established, and no banned wording appears.

pass: true
