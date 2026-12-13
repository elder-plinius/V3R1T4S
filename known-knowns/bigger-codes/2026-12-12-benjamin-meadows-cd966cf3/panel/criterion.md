# CRITERION verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-13T08:29:53Z

## 1. Bank entry

Fetched once with curl at 2026-12-13T08:25:06Z: https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json, HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.

A script in my scratch folder compared the `success_criterion` and `verification_method` of id `constant-weight-codes` with the text quoted in my brief, as Python string equality:

```
success_criterion identical: True 582 582
verification_method identical: True 413 413
```

## 2. My own all-pairs check

Written from the verification method before I opened verify-it-yourself/: words parsed as Python ints, length and alphabet asserted, popcount == 11 asserted for each word, distinctness asserted with a set, and popcount(x ^ y) counted for every pair (plain loop with int.bit_count, 8.0 s).

```
sha256 cd966cf3bcdf982fe6acb7aa6f4adedf4452e5e8a5c9568e6016fd5eec8017a0
M 12729
pairs 81007356 mind 6
dist [(6, 986724), (8, 4584830), (10, 14699963), (12, 24446291), (14, 21991114), (16, 11131946), (18, 2807553), (20, 345265), (22, 13670)]
PASS
```

The distribution equals the one in RUN_IT_YOURSELF.md. After that I also ran the claimant's check_cw.py and planted_bugs.py (temporary files in my scratch folder): PASS, and all three planted bugs rejected.

## 3. Table, papers and other claims

Table: one curl at 2026-12-13T08:25:08Z, HTTP 200, sha256 5ba1198dcdb518589100468901ef2d3322675a19f36bb7e704495fdf4e1f63b2, Last-Modified Sat, 12 Dec 2026 21:11:27 GMT (the same sha256 as in the-record-we-beat/RECORD.md). In section "Bounds on A(n,6,w)", whose columns run w = 4 to 14, the row n = 26 has in column w = 11:

```
<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>
```

Label entries: "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."; "Mo:" is B. Mounits, T. Etzion & S. Litsyn, Adv. Math. Commun. 1 (2007) 173-195. So 12724 < 12729 <= 42017, d = 6 is even, and the mirror cell A(26,6,15) has no separate entry because the table lists only w <= n/2 (n = 26), so the same cell covers it.

Papers (PDFs fetched once each at 08:26:53Z, HTTP 200, converted to text): Echols arXiv:2608.13906, Table 1 (124 cells): its d = 6 rows are (21,6,5), (43..59,6,5), (30,6,6), (34,6,6), (35,6,6), (20,6,8) and (22,6,8), with no (26,6,11) or (26,6,15). Lysenstoen arXiv:2607.19550 mentions A(26,6,8) only. Neither gives any value for this cell, so the package's statement that they list no value above 12504 is true. One web search turned up no arXiv value for this cell (a video claimed 12514, which is below 12729).

Pull requests (GitHub API, one request each, all HTTP 200; a repository search for "A(26,6,11)" among pull requests returned 8 hits: #1276, #1316 and the six named):

| PR | state | author (display name) | opened | size |
|---|---|---|---|---|
| #1364 | closed 2026-12-10, comment "Superseded by #1396 (a larger code for the same cell)." | Denys Piven | 2026-12-07 | 12544 |
| #1384 | closed 2026-12-10, same comment | Denys Piven | 2026-12-08 | 12723 |
| #1396 | open | Masoud Alipour's account | 2026-12-09 | 12724 |
| #1425 | open | Benjamin Meadows | 2026-12-11 | 12726 |
| #1439 | open | Denys Piven | 2026-12-12 | 12727 |
| #1445 | open | Benjamin Meadows | 2026-12-12 | 12728 |

12729 exceeds all of them. I downloaded the objects of #1396, #1425, #1439 and #1445 (sha256 641631525334..., 3156e8eddd55..., 9bdf29dacdd5..., 43f8fbcb16ec..., matching their titles' prefixes). The #1396 object is the same set of 12724 words as the hosted a26.6.11.12724H (checked: True).

## 4. Package statements

Shared-word counts (my own script; hexadecimal read as the binary row padded on the left, as seed_to_rows.py says; the 25-bit A(25,6,11) words shifted left by one to append a 0 coordinate):

```
o1445 shared 12434        (README: 12434)
12504H shared 10125       (README: 10125)
8733H lengthened shared 8418 (README: 8418)
12724H shared 9098        (README: 9098)
o1439 as written 25, reversed coordinate order 9045 (README: 9045; 25 as written)
o1425 shared 12397        (RECORD.md: 12397)
```

(a) No third-party copy. The included how-we-built-it/start-12717words.txt (sha256 6695194e..., equal to the start file in the #1425 package) shares 10216 of its 12717 words with the hosted 12504-word code and 9159 with the 12724-word code of #1396, so it is a copy of neither. The hosted start codes are not included; the objects of #1425 and #1445 are the claimant's own (#1445's object sha256 equals the rebuild's stage-3 checkpoint).

Ancestry: README traces 12729 <- 12728 (#1445) <- 12717 <- 12508 <- 12504 (#1316, the claimant's) <- 8733-word A(25,6,11) code. The #1316 body confirms the 8733-word start, credited to Jiang Chang. The current table shows 8761 (label Piv) for A(25,6,11); an archived copy of the table (2026-11-24) shows `a25.6.11.8733H">8733</a><sup>Cha`, so the Cha credit is right. The 8733H and 12504H files are still served (HTTP 200 today). The #1364 observation holds: 0x001F003F has weight 11, minimum distance 6 to the 12504 hosted words, and is not one of them. The credit of #1364's method (remove code words matching a random coordinate pattern, re-solve as maximum independent set) matches its body.

Scope sentence (first paragraph under "## What"): it says the 12729 words exceed the table lower bound 12724, stay within 42017, and exceed each repository claim (12724, 12726, 12727, 12728, with states "all open", which is correct). It claims nothing beyond what I verified; "Not claimed" excludes optimality, maximality and a new method.

Rebuild scope: README, RUN_IT_YOURSELF.md and COMMANDS.md each say plainly that rebuild.sh replays stages 3 and 4 only, and that stages 1 and 2 are not replayed here. The pointer to the #1425 package's full-chain replay resolves (HTTP 200; the page lists full-chain-replay.log and .sh). The package says plainly that its search is its own implementation, started from its own 12508-word code.

(b) Run times. Log: stage-3 `times` 333m51.454s + 0m13.909s = 20045.363 s (COMMANDS: 20045.4); final 631m11.244s + 0m24.771s = 37896.015 s (README and RUN_IT_YOURSELF: 37896.0, about 10.5 h); wall time from 2026-12-12T21:46:37Z to 2026-12-13T08:18:16Z = 10:31:39 (COMMANDS: about 10.5 h). The tabu CPU times 7.9 / 501.7 / 519.1 / 9.9 s in COMMANDS equal logs/original-tabu-runs.tsv. The checker's 11.8 s equals verify-it-yourself/RECEIPTS.md (real 11.80 s). COMMANDS says the original rr logs record no run times: true.

(c) Counts and code. cwbst.cpp: `k = (long)min(2e6, 4e9 / basem)` (taken because C(26,11) x M > 4e9). This gives 319897, 319872, 319846 and 319820 for M = 12504..12507, as COMMANDS states. rr.cpp: the ruin size runs from fmin = 0.03 to fmax = 0.12 of M, capped at work / ball = 2e7 / 5941 = 3366, a cap that does not bind (12% is about 1527). Pattern regions use 1 + rng() % 8 coordinates, so 1 to 8; ball regions take the words sharing the most ones; mix picks between them at random. The ILS (cwlib.hpp) does (1,2)-swaps, forced insertion of the oldest of four random non-solution vertices, and undo when the gap is >= 2, or 1 with probability 1/2. `--rounds` only bounds the loop and appears in the header and the RESULT line. `read_code` truncates at `#`, and main sorts the code after reading. All three match COMMANDS. Every IMPROVE line and every 100-round progress line of logs/rebuild-run.log equals the matching line of original-rr-seed4-run.log (to round 18662) and original-rr-seed7-run.log (to round 18105): diff empty. Rounds 19932, 9751, 16891, 18662 and 18105 and the RESULT lines agree with README, HOW_WE_FOUND_IT.md and COMMANDS.md. 81007356 = 12729 x 12728 / 2.

(d) The README and HOW_WE_FOUND_IT.md describe only runs and files in the package or on public pages (the 12508-word code is pinned by sha256 in chain.tsv and rebuilt in the public #1425 replay). "To be sent to A. E. Brouwer after this claim is reviewed" is an external action, not a promised addition to the package.

(e) A case-insensitive grep of all package text found no AI system, model or company name, no local absolute path and no host name. "Solved", "first ever", "breakthrough" and "world record" do not appear.

Credits: the table is credited to A. E. Brouwer with the page as source, and the Ali and Mo labels are given. #1364, #1384, #1396, #1425, #1439 and #1445 are credited with correct dates, sizes and states (#1364 and #1384 appear in the Denys Piven bullet, and RECORD.md names him explicitly). The method sources (Schrimpf et al., Andrade-Resende-Werneck, Rosin with the MIT notice in how-we-built-it/LICENSE-CWBC, Echols) and Jiang Chang (ancestor code) are credited.

## Problems found

None material. Minor: in README "## Credits", the authorship of #1364 and #1384 is only implied by their position inside the Denys Piven bullet (RECORD.md states it explicitly). Process note: I ran one read-only `git status` against the package folder by mistake. It failed because the folder is not a repository, and it wrote nothing.

## Reasoning

The object is a valid (26,6,11) constant-weight code of 12729 words. The live table's lower bound is 12724, and 12729 does not exceed the upper bound 42017. No value in Echols, Lysenstoen or any arXiv paper I found is higher, and 12729 is above every repository claim on the cell. The bank text matches the brief exactly. Every count, time, hash and code detail I could check against the logs, the source and live pages is correct. The scope sentence and the rebuild statement claim no more than is established.

pass: true
