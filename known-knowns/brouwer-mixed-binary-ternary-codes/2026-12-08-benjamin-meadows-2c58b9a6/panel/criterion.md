# CRITERION verdict: brouwer-mixed-binary-ternary-codes, cell N(3,11,7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T20:13:14Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-08T19:35:57Z: HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry has id brouwer-mixed-binary-ternary-codes. A script in my scratch folder compared its `success_criterion` and `verification_method` with the two texts quoted in the review brief, as Python string equality: `success_criterion equal: True`, `verification_method equal: True`.

## 2. My own all-pairs check (written before I read verify-it-yourself/)

I wrote a standard-library script from the definition. It skips `#` lines, requires each word to have length 14 with 0/1 in places 0..2 and 0/1/2 in places 3..13, checks that the words are distinct, and computes the Hamming distance of every pair (no sampling). On object/N-3-11-7-126words.txt:

```
sha256 2c58b9a6ecf75c45ec21371ebc48b76e7620ee3c0ed45ffbc52bba0a3dc41d3b
words 126 bad 0 blank 0
distinct 126
pairs 7875 min distance 7 pairs below d 0
```

Mutation check of my script: three planted copies were each rejected. The first had a word appended at distance 1 from word 1, giving `min distance 1, pairs below d 10`. The second had a 2 in a binary place, giving `bad 1`. The third had a duplicated word, giving `distinct 126` of 127 and `min distance 0`. My distance distribution, 7:2313 8:1917 9:198 10:1764 11:1458 12:63 13:162, matches the one the claimant's checker prints.

After that I ran the claimant's checker (verify-it-yourself/run_checks.sh) on a copy of the package in my scratch folder: exit 0, last line PASS, 0.27 s real time. Its output is identical to verify-it-yourself/RECEIPTS.md and to the expected-output block in RUN_IT_YOURSELF.md.

## 3. Live table and literature

- Fetched https://aeb.win.tue.nl/codes/23codes.html once with curl at 2026-12-08T19:35:58Z: HTTP 200, 52065 bytes, sha256 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7. This is the same sha256 and the same length as the claimant's fetch recorded in the-record-we-beat/RECORD.md, so the page has not changed since then.
- In section "d = 7" (one table), the header row reads `m\n, 0, 1, ..., 14`. By program, row m = 3 holds `['1','1','1','1','2','3','4','7','16-18','30-48','57-112','108-288']`, so the cell for column n = 11 is `108-288`. I read the same cell by eye in the source: `<td>108-288</td>`.
- Lower bound 108, upper bound 288. M = 126 is strictly greater than 108 and not above 288. m = 3 >= 1 and n = 11 >= 1.
- Page notes for this cell: "The bounds N(1,12,7) ≥ 108 and N(2,12,7) ≥ 162 and N(3,11,7) ≥ 108 follow from N(0,13,7) ≥ 162." and "The bound N(0,13,7) ≥ 162 follows by explicit construction (18 cosets of <1011100011122,0100011122111>) due to spaik, 2011-06-11." No other note names N(3,11,7).
- Literature: I ran one arXiv search at 2026-12-08T19:36:46Z ("mixed binary ternary codes", all fields, newest first). It returned HTTP 200 and 10 results. None mentions N(3,11,7). The only relevant paper, arXiv:1606.06930 (semidefinite upper bounds), gives upper bounds and is already cited on the page. I found no value of N(3,11,7) at or above 126.

## 4. Package text against the object, the logs, the scripts and the page

Scope sentence (first paragraph under "## What"): it claims 126 distinct words in {0,1}^3 x {0,1,2}^11 with minimum distance 7, above the lower bound 108 and not above the upper bound 288, as recorded in RECORD.md. All of this is established above, and the sentence claims nothing more.

Rebuild: I ran how-we-built-it/rebuild.sh unchanged on a Linux x86-64 machine (Debian 13, gcc 14.2.0 (Debian 14.2.0-19), Python 3.13.5 with numpy 2.5.5 and networkx 3.7). Last line PASS: "step H output equals the object (without its first line), byte for byte". Its output differs from how-we-built-it/logs/rebuild-run.log in one line only, the CPU time: 2064.3 s in my run against 1817.6 s in the log. My run shared the machine with a second copy of the steps (below) and other load, so this difference is expected. Separately, I ran the commands listed in COMMANDS.md one by one in a folder that keeps the intermediate files. Both group files equal the ones in the package. The sha256 of every intermediate code equals the value stated in COMMANDS.md and rebuild.sh.

Checks on those intermediate codes (my standard-library script):

```
A 162 distinct 162 mind 7   B 162 mind 7   D 165 mind 7   E 168 mind 7   F 171 mind 7   G 117 mind 7   H 126 mind 7
A: closed under C2 True cosets 18
B closed under stepC map True orbits 54 sizes [3]
D closed under stepC map True orbits 55 sizes [3]
F closed under stepC map True orbits 57 sizes [3]
D&B 0 E-D 3 D<=E True F&E 165 F&B 0 H&G 108
E new words pairwise [9, 9, 9] min dist to D 7
stepG candidates top [(117, 12, '12'), (117, 12, '02'), (117, 10, '02'), (117, 10, '01'), (114, 13, '12')]
object equals stepH: True
C2 size 9 nonzero weights [9, 12]; 1111111100200 in C2: True; with place 8 dropped: 111111110200
object closed under +11111111020: True orbits 42 sizes [3]
```

Each stated count and setting matches the scripts' output and the logs. Step A: 162 words, target reached at step 3722, 18 cosets of C2, nonzero weights 9 or 12. Step B: 162 words, minimum distance 7, a union of step C orbits. Step D: 165 words, 55 orbits of size 3, target 163 reached at step 6141, no word shared with step B. Step E: all 2125764 = 4·3^12 words scanned, 3 free words, pairwise distance 9. Step F: 171 words first reached at step 6, 20000 steps, 165 words shared with step E, none with step B, 57 orbits under the step C map. Step G: 117 words. Two other place and symbol-pair choices also keep 117 words, so "No other ternary place and pair of symbols keeps more than 117 words" is true as written. Step H: 126 words first reached at step 593, 108 words shared with step G, 42 orbits under +11111111020. The table bounds the package quotes (432 for N(2,12,7), whose lower bound is 162; 288 for N(3,11,7)) match the live page. The settings in the logs (seeds, step limits, targets, ILS_STALL=4000) match COMMANDS.md and rebuild.sh. The tabu tenure of 7 to 27 steps, or 7 to 12 with at most 1000 candidates, matches `tmax = 7 + (nc>1000?20:5)` in orbit_ils.c. The program seeds its generator only from SEED and reads no clock.

(a) No copy of someone else's code: the package holds only the object, the group files and the program. The step A code is produced by the package's own search, and the package says plainly that it was not compared with spaik's cosets. Nothing else in the package is a list of codewords.

(b) Run times: the only run time stated in README.md, RUN_IT_YOURSELF.md and COMMANDS.md is 1817.6 CPU seconds, and it equals the line in logs/rebuild-run.log. The block in RUN_IT_YOURSELF.md is byte-identical to that log (checked by program). COMMANDS.md says the original logs record no times, and they contain none.

(c) Counts and settings: covered above. Every original log, except its first line (the command), appears line for line in the rebuild log.

(d) Files and runs outside the package: COMMANDS.md and HOW_WE_FOUND_IT.md say plainly that the original runs used copies under other names and that other runs exist whose logs are not included. The two other claim folders are named as separate claims. Every script and file named as part of this package is in it.

(e) A case-insensitive grep of every package file for AI systems, models and companies, host names, local absolute paths, user names and e-mail addresses found nothing. The only pattern hits were substrings inside ordinary words such as "improve", which are false positives.

(f) PR #1387: one plain request to the GitHub API at 2026-12-08T19:40:16Z returned HTTP 200. The PR is open, not merged, titled "[claim] brouwer-mixed-binary-ternary-codes: N(3,11,7) >= 109 (table 108)", for this cell with value 109 and a different search (a group of order 20). This matches README.md.

Credits: the table author A. E. Brouwer is credited, with the page URL and the [BHÖS] paper. The page's note for this cell and spaik's construction note are quoted word for word, with the page as source, in README.md "## Credits" and in RECORD.md. Banned words: none of "solved", "first ever", "breakthrough" or "world record" appears.

## Problems found

None that affect the verdict. One minor wording point: the parenthesis under "## What" says the lower bound 108 is "credited on the page to spaik, as a consequence of N(0,13,7) ≥ 162". The page itself says only that 108 follows from N(0,13,7) ≥ 162, which it credits to spaik. The qualifier and the exact quotation in "## Credits" make the source clear, so I do not count this as an overstatement.

## Reasoning

The object is an explicit list of 126 distinct words with 3 binary places and 11 ternary places and minimum distance 7. I checked this exhaustively with my own script. 126 is strictly greater than the live table's lower bound of 108, in a page fetched today and identical to the claimant's fetch. 126 is within the upper bound of 288. My arXiv search found nothing at or above 126. The rebuild reproduces the object byte for byte. Every count, hash, setting and time I could check matches the logs and what the code computes, and the package claims no more than this.

pass: true
