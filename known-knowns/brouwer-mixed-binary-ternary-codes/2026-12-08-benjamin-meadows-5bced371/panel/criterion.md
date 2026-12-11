# CRITERION verdict: brouwer-mixed-binary-ternary-codes, cell N(4,10,7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T19:34:53Z

## 1. Bank entry

- Fetched once at 2026-12-08T18:55:05Z: https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json, HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- One entry with id brouwer-mixed-binary-ternary-codes. A program compared its success_criterion and verification_method with the text quoted in the brief, string for string: `success_criterion equal: True`, `verification_method equal: True`.

## 2. My own all-pairs check (written from the definition before I read verify-it-yourself/)

My scratch script (standard library only) skips `#` lines, requires length 14, symbols 0/1 in places 0-3 and 0/1/2 in places 4-13, counts distinct words and computes the Hamming distance of every pair. No sampling.

```
sha256 5bced371de9179b93be1883fc09b644d4bee06b62ef364238aff359719367916
M 108 distinct 108
pairs 5778 min_distance 7 pairs_below_d 0
```

Distance distribution from a second script of mine: `7:1890 8:1458 9:108 10:1080 11:1134 13:108`. Mutation check on copies in my scratch folder: a duplicated word gave `distinct 108` of 109 words and `min_distance 0`; a 2 in a binary place and an X in a ternary place each stopped with an AssertionError. So the checker does go red on bad input.

After that I read the claimant's checker and ran `sh verify-it-yourself/run_checks.sh` on a copy of the package. It printed the same distribution, all three planted bugs rejected, last line `PASS`, in 0.24 s real time.

## 3. Live table and literature

- Fetched once with curl at 2026-12-08T18:55:23Z: https://aeb.win.tue.nl/codes/23codes.html, HTTP 200, 52065 bytes, sha256 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7. That is the same sha256 as in the-record-we-beat/RECORD.md, so the page had not changed since the claimant's fetch.
- The d = 7 section has a single table. Its header row is `m\n, 0 ... 14`. A program parsed row m = 4, column n = 10: `86-224` (raw `<td>86-224</td>`). For the bounds the package mentions: row 2, column 12 = `162-432`; row 3, column 11 = `108-288`.
- The notes for this cell read: "The bound N(4,10,7) ≥ 84 follows by explicit construction due to spaik, 2012-04-17." and "The bound N(4,10,7) ≥ 86 is due to Ben Meadows, 2026-11-22."
- 108 > 86 and 108 <= 224. m = 4 >= 1, n = 10 >= 1.
- arXiv search at 2026-12-08T18:55:37Z: https://arxiv.org/search/?query=mixed+binary+ternary+codes&searchtype=all&order=-announced_date_first&size=50, HTTP 200, 10 results (newest announced May 2026). Only one is on mixed binary/ternary codes: "Semidefinite bounds for mixed binary/ternary codes", which gives upper bounds. None gives N(4,10,7) at or above 108. By mistake I also sent one unrelated request to an arXiv path (`/a/search?x`); I discarded its output, and it was not a retry of any URL.

## 4. Package statements

Rebuild: I ran how-we-built-it/rebuild.sh unmodified on a Linux x86-64 machine (Debian 13, gcc 14.2.0, Python 3.13.5, numpy 2.5.5, networkx 3.7), with other jobs loading the machine. It ended in `PASS`, and every intermediate sha256 matched. Apart from the CPU-seconds line, its output equals how-we-built-it/logs/rebuild-run.log line for line (checked with diff). The CPU-seconds line read 1554.7 here; the log records 1825.1.

Intermediate codes: I ran a second copy of the script in my scratch folder, changed in one place only: the temporary folder is kept instead of deleted. It also gave `PASS`, with the same output. My own script read the kept intermediate codes and confirmed every count the package states:

```
A closed under C2 gens, orbits: (True, 18, [9])            (step A: 18 cosets of C2)
D closed under stepC translation: (True, 55, [3])  |D&B|= 0
E superset of D: True  new words 3
|F&E|= 165  |F&B|= 0  F orbits under stepC translation: (True, 57, [3])
F derivations: max 117 at [(10,'01'), (10,'02'), (12,'02'), (12,'12')]
|H&G|= 108  H orbits under 11111111020 (M=3): (True, 42, [3])
H derivations: max 99 at [(11,'12')]  place 11: {'01': 81, '02': 72, '12': 99}
I subset of J: True  new 9
J equals object words: True
space size 944784
free points of the object: 0
```

All steps A to J have minimum distance 7 and the stated sizes. Further checks:

- The object is closed under adding 1111111120 to its ternary places, in 36 orbits of size 3.
- C2 has 9 words, and its nonzero words have weights 9 and 12.
- 1111111100200 is a word of C2.
- 2125764 = 4·3^12 and 944784 = 16·3^10.
- The tabu tenure in orbit_ils.c is 7 to 27 when there are more than 1000 candidates, otherwise 7 to 12, as COMMANDS.md says.
- The place indices passed to mixderive.py (12, then 11) are t10 and t8, as stated.
- The README's maximality argument for step J is sound, and the exhaustive scan above confirms it (0 free points).
- "No other ternary place and pair of symbols keeps more than 117" is true. Three other choices tie at 117, and the wording does not claim the maximum is unique.

Item-by-item results:

- Scope sentence. The first paragraph under "## What" states 108 words, 4 binary + 10 ternary places, minimum distance 7, above 86 and not above 224, from the 2026-12-08T18:16:25Z fetch. All of this is established; it claims nothing more.
- Credits. The present lower bound is quoted exactly as the page gives it ("The bound N(4,10,7) ≥ 86 is due to Ben Meadows, 2026-11-22."), with the page as source. The starting construction is quoted exactly ("The bound N(0,13,7) ≥ 162 follows by explicit construction (18 cosets of <1011100011122,0100011122111>) due to spaik, 2011-06-11."). The earlier 84 bound is credited to spaik, 2012-04-17, with its link. A. E. Brouwer is credited as the table's author, along with the 1998 paper as the page cites it. A grep found none of "solved", "first ever", "breakthrough", "world record" or "new record".
- (a) No file holds someone else's code. The step A code is only regenerated by the rebuild. The package says plainly that it was not checked whether it equals spaik's cosets.
- (b) Run times. "1825.1 CPU seconds" in README.md, RUN_IT_YOURSELF.md and COMMANDS.md matches logs/rebuild-run.log. COMMANDS.md says the original logs record no times, which is true.
- (c) Every step number, seed, target, size, orbit count, overlap and scan count stated matches the logs and my recomputation above: 3722, 6141, 6 and 593; seed 1; targets 162, 163, 432 and 288 (the last two are the table's upper bounds); 3 and 9 free points.
- (d) Runs outside the package are named as such: "other runs ... their logs are not part of this package", the original program copies under other names, and the two sibling claim folders, each called a separate claim. No file names a missing script as if it were included.
- (e) A grep found no AI system, model or company name, no host name, no local absolute path and no e-mail address in the package.
- (f) PR #1367: one GitHub API request at 2026-12-08T18:58:54Z returned HTTP 200 with title "[claim] brouwer-mixed-binary-ternary-codes: N(4,10,7) >= 89 (table 86)". The PR is open, so it exists and is for this cell with the value stated.

## Problems found

None that affect the verdict. One minor point: I did not re-check the Last-Modified header that README.md cites. The page bytes, however, are identical to the claimant's fetch.

## Reasoning

The object is an explicit list of 108 distinct words with the right alphabets. Every one of the 5778 pairs is at distance at least 7, by my own exhaustive check. 108 is strictly above the live lower bound of 86 and below the upper bound of 224. The bank's criterion text matches the brief verbatim. My arXiv search on the day shows no bound at or above 108. The rebuild reproduces the object byte for byte. Every checkable statement in the package is true, credits match the page, and nothing is overstated.

pass: true
