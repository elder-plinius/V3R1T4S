# CRITERION verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-11T00:05:30Z
note_2026-12-11b: added by the packaging run, not by the reviewer. This verdict's remarks on the full-chain replay refer to the earlier text, which said the replay was running and would be added later. On 2026-12-11 the finished replay was added as how-we-built-it/logs/full-chain-replay.sh and full-chain-replay.log (it ends in PASS; its CPU time was not recorded), and README.md, RUN_IT_YOURSELF.md, HOW_WE_FOUND_IT.md and COMMANDS.md were reworded to describe it. The object, rebuild.sh and the other logs did not change.

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-11T00:01:52Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry has id constant-weight-codes. A program compared its fields with the text quoted in the brief, character by character:
  - success_criterion: equal=True (582 characters each)
  - verification_method: equal=True (413 characters each)

## 2. My own all-pairs check

I wrote my own check from the verification method before I opened verify-it-yourself/. It stores each row as a Python int, asserts length 26 over the alphabet 0/1, popcount 11, distinctness, and computes popcount(x ^ y) for every pair.

- object/A-26-6-11-12726words.txt: sha256 3156e8eddd55c515469a2bb3b9ad8d7121512b3ab5ad1abe43f1d3cc80bd1df7
- Output: `header_lines 1 M 12726`, `all weight 11`, `all distinct`, `min_distance 6 pairs 80969175`
- A second script of mine gave this distance histogram: 6:986443 8:4583096 10:14693808 12:24434478 14:21980798 16:11126108 18:2805886 20:344860 22:13698 (total 80969175).
- After that, I ran the claimant's verify-it-yourself/run_checks.sh on a scratch copy. It printed the same pair count and histogram, rejected all three planted bugs, and ended with PASS (11.9 s wall time here).

## 3. Table, mirror cell, papers, pull requests

Table: fetched https://aeb.win.tue.nl/codes/Andw.html once at 2026-12-11T00:01:53Z. HTTP 200, 132403 bytes, sha256 7e9fc215b1c50038a7668db07aae3e9c1f8dcf7dd892a590f0a5687834ac07e1. These bytes are identical to the claimant's second reading in the-record-we-beat/RECORD.md.

- Section "Bounds on A(n,6,w)", row 26, column w=11 reads: `<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>`
- Lower bound 12724, label Ali ("Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."). Upper bound 42017, label Mo (Mounits, Etzion and Litsyn, who show A(26,6,11) ≤ 42017).
- M = 12726 > 12724, so the improvement is strict, by 2 words. 12726 ≤ 42017. d = 6 is even.
- Mirror cell: the d=6 table only has columns for w ≤ n/2 (row 26 runs w = 4..13), so A(26,6,15) is not listed separately and equals A(26,6,11) by complement. The package says this (README.md, RECORD.md).

Papers, each fetched once as a PDF from arXiv (HTTP 200) and read as text:

- Echols, arXiv:2608.13906: Table 1 has d=6 entries only for w = 5, 6, 8. It has no entry for (26,6,11) or (26,6,15).
- Lysenstoen, arXiv:2607.19550: covers cells with n = 23, 24 and mentions A(26,6,8). It gives no value for A(26,6,11).
- The package's sentence "Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell above 12504" is therefore true; neither paper lists any value for this cell.
- The criterion also names "any newer arXiv paper". One web search turned up Dzoba, arXiv:2610.24025 (16 Oct 2026). I fetched it once and it gives no value for A(26,6,11); its only n=26 mention is A(26,6,9). I found no other newer paper with this cell. The package does not mention Dzoba, but it does not claim to have searched beyond the two papers, so this is not an overstatement.

Pull requests (GitHub API, one request each, HTTP 200):

| PR | author | opened | state | size |
|---|---|---|---|---|
| #1364 | DenysPiven | 2026-12-07T20:39:27Z | closed 2026-12-10T08:53:46Z, draft, not merged | 12544 |
| #1384 | DenysPiven | 2026-12-08T07:19:09Z | closed 2026-12-10T08:53:49Z, draft, not merged | 12723 |
| #1396 | masoud-al | 2026-12-09T09:13:53Z | open, draft | 12724 |

- The closing comments on #1364 and #1384, one request each, both read "Superseded by #1396 (a larger code for the same cell)."
- M = 12726 is above 12544, 12723 and 12724.

## 4. The package's statements

Scope sentence (README.md "## What", first paragraph):

- It says the object exceeds the 12504 lower bound of the 2026-12-10 reading, the 12724 of open claim #1396, and 12544 and 12723 of #1364 and #1384.
- It then says that at the 2026-12-11T00:00:15Z reading the lower bound is 12724 (Ali), "which 12726 exceeds by 2".
- So it states plainly that M exceeds both the current table and every claim on the cell. It claims nothing beyond a lower bound; "Not claimed" excludes optimality, maximality and a new method.

Rebuild scope:

- "What the rebuild replays" says plainly that rebuild.sh replays stage 3 only, from the included 12717-word file, and that stages 1 and 2 are not replayed.
- RUN_IT_YOURSELF.md and COMMANDS.md say the same.
- The full-chain replay is described only as running and to be added later, in README.md, RUN_IT_YOURSELF.md, COMMANDS.md and HOW_WE_FOUND_IT.md.

Credits:

- A. E. Brouwer's table is credited with the page URL as source.
- The table's label Mo and the paper behind it are credited.
- #1364 is credited to Denys Piven with correct dates, size and state (closed in favour of #1396). The credit includes its observation that the hosted 12504-word code admits one more word, 001F003F, and its ruin-and-recreate method. I checked that word against the hosted 12504H code: it has weight 11, its minimum distance to the 12504 words is 6, and it is not among them.
- #1384 (Denys Piven, 12723, from his own 12548-word code) and #1396 (masoud-al, 12724, code credited in its package to its contributor and started from #1384's code) match the PR texts.
- The package says plainly: "the programs here are our own implementations, and the search started from our own 12508-word code, not from the code of any other claim."
- Method sources are credited: Schrimpf et al.; Andrade, Resende and Werneck; Rosin's CWBC (MIT licence, notice in how-we-built-it/LICENSE-CWBC); Echols.
- The start code's credit to pull request #1316 checks out: I read that PR once through the API; it is TheBenMeadows' claim of A(26,6,11) ≥ 12504 by chained seeded bit-swap tabu runs.

Banned words: a search of every text file finds none of "solved", "first ever", "breakthrough" or "world record".

(a) No copy of another person's code. My own counts, with each hosted hexadecimal word read as an int:

| file | words | shared with hosted 12504H | shared with hosted 12724H |
|---|---|---|---|
| object | 12726 | 10157 | 9112 |
| how-we-built-it/start-12717words.txt | 12717 | 10216 | 9159 |

- How the comparison codes were fetched:
  - 12504H: one fetch, HTTP 200, sha256 3a9312aa…c130, the same hash as in RECORD.md. Converted to rows, its sha256 is 0fa17906…1d462, as stated.
  - 12724H: sha256 b83cad4c…d59b, as stated.
  - #1396's own object, fetched at its head commit: sha256 641631525334…df18d7, as stated in that PR. As a set of words it equals the hosted 12724H.
- The start file is a valid code (my all-pairs check: 12717 words, minimum distance 6, sha256 6695194e…162b as pinned). It shares 12225 words with the object.
- With 2501 and 3558 words not found in those codes, neither the start file nor the object can be a copy of either code. The 12504-word code is not copied into the package; only its URL and hashes are given.

(b) Run times agree with the logs:

- how-we-built-it/logs/rebuild-run.log has the times line 828m39.010000s 2m31.830000s. My computation gives 49870.84 s, or 13.85 h. The package states "49870.8 CPU seconds, about 13.9 hours" in README.md, RUN_IT_YOURSELF.md and COMMANDS.md.
- The stage-1 CPU times 7.9 / 501.7 / 519.1 / 9.9 s in COMMANDS.md equal logs/original-tabu-runs.tsv.
- The original rr logs contain no time lines, as COMMANDS.md says.
- Not checkable from the logs (they carry no timestamps): the replay dates (2026-12-09/10, nice 10), the stage-1 dates (2026-11-30, 2026-12-01) and "about 25 seconds" for the checker. None of these is material to the criterion.

(c) Counts against the logs and the source code:

- Seed-2 log: starts at 12508, last IMPROVE is round 19932 M 12717, RESULT is best 12717 rounds 20000, 390 lines.
- Seed-4 log: 107 lines ending at IMPROVE round 9751 M 12726.
- The IMPROVE and round lines of the rebuild log are identical to those of the original seed-4 log (diff empty). There are 97 progress lines, which fits 9751 rounds with a line every 100 rounds.
- cwbst.cpp: C(26,11) × M > 4×10^9, so the program samples k = min(2e6, 4e9/M) words. My computation gives 319897, 319872, 319846 and 319820 for M = 12504..12507, as stated.
- rr.cpp and cwlib.hpp:
  - Ruin size is between floor(0.03·M) and floor(0.12·M), capped at 2e7/ball. The ball size is 1 + 11·15 + C(11,2)·C(15,2) = 5941, and the program prints "ball 5941".
  - The pattern ruin draws 1 to 8 coordinates. The ball ruin takes the words sharing the most ones with a random code word.
  - The independent-set search runs `--iters` perturbations: forced insertion of the oldest of four random non-solution vertices, (1,2)-swaps, and an undo when the walk is 2 or more below its best, or 1 below with probability 1/2. Graphs of up to 64 vertices are solved exactly, a detail the package does not mention.
  - `--rounds` is used only as the loop bound and in the header and RESULT line, so the statement about the 9751-round rebuild holds.
  - Ruin sizes in the logs, as a fraction of M, range from 0.02996 (R = 381 = floor(0.03 × 12717)) to 0.109. This agrees with "3% to 12%".

(d) Runs and files outside the package:

- The only one beyond the future full-chain replay is the name segB.sh in the comment of logs/replay-script.sh. COMMANDS.md explains it as that same script's earlier name.
- The 12508-word code and the stage-1 output files are not included. The package says so and gives their sha256 in how-we-built-it/chain.tsv.
- Stages 1 and 2 are presented as original runs that the rebuild does not replay. I could not recompute those hashes; that is the reproduce role's work and does not bear on the criterion.

(e) Names, hosts and paths: a search of all files except the two code files found:
- no AI system, model or company;
- no local absolute path or home-directory path;
- no host name;
- no e-mail address.

The only hits for host-like strings were inside the words "IMPROVE" and "improvement".

## Problems found

None material. Minor points, none of which changes the claim:
- The package does not mention exact solving of graphs with up to 64 vertices.
- Some dates and the checker's run time cannot be checked against timestamped logs.
- The package's paper check names only the two papers the bank names. The newer arXiv:2610.24025, which I checked, has no value for this cell either.

## Reasoning

The criterion holds for this object and cell:
- The object is an explicit list of 12726 distinct weight-11 words of length 26 with minimum distance 6 (d even), checked over all pairs by my own script.
- 12726 is strictly greater than the lower bound shown in the live table at my fetch (12724). The mirror cell A(26,6,15) is the same cell under complement and is not listed separately.
- 12726 is above every arXiv value for the cell that I found (none) and above every claim on the cell in the repository (12544, 12723, 12724).
- 12726 does not exceed the upper bound 42017.

Every statement in the package that I could check is true, and it claims no more than this.

pass: true
