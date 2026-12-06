# CRITERION verdict: constant-weight-codes, cell A(29,12,12)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-06T21:01:39Z

## 1. Bank entry

Fetched once with curl at 2026-12-06T20:59:29Z: https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json, HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. One entry has id constant-weight-codes. A script in my scratch folder compared its fields with the text quoted in the brief, character by character:

```
matches 1
success_criterion identical: True
verification_method identical: True
```

## 2. My own all-pairs check

I wrote this check from the verification method before I read anything in verify-it-yourself/. It reads each 0/1 row as a Python int, asserts length 29, alphabet 0/1, popcount 12 and distinctness, then computes popcount(x ^ y) for every pair. Output on object/A-29-12-12-129words.txt:

```
sha256 adb95fad2437ee653c9543063d421589f9c63c6ae6cfd40dcccad688d7108183
M 129 pairs 8256 min distance 12 dist {12: 4373, 14: 78, 16: 3260, 18: 18, 20: 527}
all ok
```

`shasum -a 256` gives the same hash. The distance distribution agrees with the one in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md. I ran the claimant's check_cw.py and planted_bugs.py afterwards. Both printed PASS, and the pair took 0.129 s wall time, which agrees with "under a second".

## 3. The table cell

Fetched once with curl at 2026-12-06T20:59:22Z: https://aeb.win.tue.nl/codes/Andw.html, HTTP 200, Last-Modified Sun, 06 Dec 2026 17:29:09 GMT, ETag "2019b-661fa72655af7", Content-Length 131483, sha256 3498f4ebe00a576d43050589e170c5b41da78186c8607ab6d3b09bca16d8722c. This is the same sha256, Last-Modified and ETag that the-record-we-beat/RECORD.md gives, so the page had not changed since the claimant's fetch.

In section "Bounds on A(n,12,w)", the row headed 29 (columns w = 7 to 14 in order) has this cell in column w = 12:

```
<td><a href="cwc/d12/a29.12.12.124">124</a><sup>Mur</sup>-298<sup>L</sup></td>
```

- Lower bound 124 (label Mur: "Rusty McMurray, email 2026-12-06, shows A(29,12,11) ≥ 88 and A(29,12,12) ≥ 124."). 129 > 124, strictly, by 5.
- Upper bound 298 (label L under "Upper bounds": Delsarte linear programming bound). 129 ≤ 298. For reference, my recursive Johnson bound for A(29,12,12) is 1474.
- d = 12 is even.
- Mirror cell: n − w = 17. The table lists only w ≤ n/2, so A(29,12,17) is the same cell, read through complement symmetry. The package states this (README "What", RECORD.md).

arXiv: Echols, arXiv:2608.13906 (HTML v1), has rows for (29,12,10), (29,12,13), (29,12,14) and (29,14,13) but none for (29,12,12) or (29,12,17). Lysenstøen, arXiv:2607.19550 (abstract and HTML v1), treats d = 6 cells only and gives no n = 29, d = 12 value. I also read the arXiv search "constant-weight codes", newest first, 50 results back to September 2026. No abstract mentions A(29,12,12) or A(29,12,17). This search covers abstracts only. The newest table value is dated today and is below 129.

## 4. Package text against the object, logs and live pages

Checked and true:

- Scope sentence (README "What", first paragraph): 129 distinct words, length 29, weight 12, minimum distance 12, above 124 and not above 298 at the stated fetch. Each fact is confirmed above. The sentence claims nothing more.
- Start code: I fetched https://aeb.win.tue.nl/codes/cwc/d12/a29.12.12.124 once with curl at 2026-12-06T21:01:05Z (HTTP 200, Content-Length 1125, Last-Modified 17:29:09 GMT). Its sha256 d858bb1e1f63242313626cf7b5e94d4d5d461666b45ef417869700ca7c579a66 matches the hash pinned in rebuild.sh and RECORD.md. It decodes to 124 distinct weight-12 words of length 29 with minimum distance 12. Exactly 69 of them are in the object, as README and Credits state.
- (a) No copy of another person's code is in the package. A search for the start file's hex words found no matches. rebuild.sh downloads the start code by URL and checks its sha256. The object shares 69 words with the start code because it is derived from it; it is not a copy.
- (b) Times: the chain runs in logs/job.log and logs/original-runs.tsv are 93.9 + 2.1 + 11.3 + 46.9 + 23.4 = 177.6 CPU s, and in logs/rebuild-run.log 51.7 + 1.3 + 7.4 + 28.2 + 11.5 = 100.1 CPU s. These agree with README, RUN_IT_YOURSELF.md and COMMANDS.md. The per-step times in the COMMANDS.md table match the logs. Spanswap took 201.8 CPU s (job.log and spanswap.log). The whole job took 2793.5 s over the 28 runs plus 201.8 s for spanswap, which is 2995.3, as HOW_WE_FOUND_IT.md states. The 3600-s cap per step matches rebuild.sh, and the 120-s cap matches the logs.
- (c) Counts: 8256 = 129·128/2 pairs. C(29,12) = 51,895,935, which is above the 5e7 enumeration limit in cwbst.cpp. The sample size is min(2e6, 4e9/m) in cwbst.cpp, which gives 2,000,000 for m = 124 to 128. The logs hold 28 tabu runs, 21 NOT_FOUND, and 12 runs at 130, all NOT_FOUND with penalty 4 or 6. The seeds and step counts in chain.tsv match job.log.
- Credits: the start code's author, source URL, email date and Last-Modified are given (Rusty McMurray, 2026-12-06). So are the table's author and URL with the fetch time (A. E. Brouwer), the method authors (Rosin, arXiv:2603.00174 and the CWBC repository with its MIT notice in LICENSE-CWBC; Echols, arXiv:2608.13906) and the compared paper (Lysenstøen). The labels Mur and L are reported correctly.
- No "solved", "first ever", "breakthrough" or "world record" appears in the package's .md, .txt or .csv files.
- "Not claimed" is accurate: no optimality, maximality or symmetry is claimed, and the code is not yet in the table (the cell still reads 124 at my fetch).

Problems found (minor; none changes what is claimed about the object):

1. the-record-we-beat/RECORD.md says "a copy of the page is kept outside this folder", which describes a file that is not in the package (check (d)). My own fetch gave the same sha256, Last-Modified and ETag, so nothing depends on that copy.
2. HOW_WE_FOUND_IT.md refers to "The novelty review in panel/", which is not in the package as reviewed. Its last bullet reports a lengthening and shortening computation "by the contributor's own tooling" whose run is not in the package. seed_to_rows.py has lengthen and shorten modes, but there is no log of that computation. The bullet sits under "What was not established", and the claim does not rest on it.
3. README says the sample is "drawn by the seeded generator (ties broken by the same generator)". In cwbst.cpp the sample comes from a second mt19937 seeded from the first, and ties are broken by the first. Also, "2,000,000" is the number of draws, which are taken with replacement and skip start words. COMMANDS.md describes both points correctly. This is imprecise wording, not an overstatement.

## Reasoning

The object meets every clause of the bank's success criterion, as fetched and compared by program. It has M = 129 distinct binary vectors of length 29 and weight exactly 12, with all pairwise distances ≥ 12 (d even). 129 is strictly greater than the lower bound 124 shown in the (29,12,12) cell at check time, and the mirror cell A(29,12,17) was considered. No value for this cell appears in arXiv:2608.13906, arXiv:2607.19550 or the newer abstracts I read. 129 does not exceed the upper bound 298. The scope sentence claims exactly this and no more. Every time, count and hash I could check against the logs and live pages agrees. The three problems above are minor wording or cross-reference issues and overstate nothing material.

2026-12-06: Problems 1 to 3 above refer to the reviewed version and were fixed before filing: RECORD.md no longer mentions a page copy; HOW_WE_FOUND_IT.md's last bullet now points to panel/novelty.md (now in the package) instead of an unlogged computation; README.md now says the 2,000,000 draws come from a second generator seeded from the run's generator, with replacement and skipping start words, and that the run's own generator breaks ties. The object is unchanged.

pass: true
