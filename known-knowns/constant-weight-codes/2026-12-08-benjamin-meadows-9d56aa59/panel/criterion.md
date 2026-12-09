# CRITERION verdict: constant-weight-codes, cell A(75,14,8)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-09T05:06:13Z

## 1. Bank entry

One curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-09T05:02:32Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. A script in my scratch folder found exactly one entry with id constant-weight-codes and compared its fields with the text quoted in the brief by string equality:

```
matches 1
success_criterion equal: True
verification_method equal: True
```

## 2. My own all-pairs check (written from the verification method before I read verify-it-yourself/)

Words stored as Python ints, popcount by bin(x).count('1'), all 4005 pairs, standard-library Python 3.15.2 run with -I.

```
object/A-75-14-8-90words.txt sha256 9d56aa59979d93cae097e251afba0cebe318fb69c5db8c31bfda07ce25c522d1
M 90 n 75 w 8 min_distance 14 pass True
unused columns []
appended-zero min distance 14
object distance distribution [(14, 3136), (16, 869)] pairs 4005
```

Every word has length 75 and weight 8, all 90 are distinct, the minimum distance is 14. Appending a zero coordinate keeps the minimum distance 14 (so the package's statement that the code gives A(76,14,8) >= 90 is true).

After that I ran the claimant's checker (verify-it-yourself/run_checks.sh) on a copy of the package in my scratch folder: its output matches verify-it-yourself/RECEIPTS.md and RUN_IT_YOURSELF.md line for line, last line PASS, 0.11 s wall time.

## 3. The table cell and the reading of the criterion

One curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-09T05:02:34Z: HTTP 200, 132066 bytes, sha256 de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973. This is the same sha256 and byte count that the-record-we-beat/RECORD.md records for its fetch at 2026-12-09T04:43:30Z, so the page has not changed since the claimant's fetch. (I did not capture response headers, so the Last-Modified and ETag values in RECORD.md were not re-read; the body is identical.)

Section "Bounds on A(n,14,w)", subsection "Values of A(n,14,8)", row for n = 61 to 76, as in the page source:

```
<td>57-61</td><td>...58</a><sup>Sa</sup>-62</td><td>63.</td><td>72.</td>
<td>-73</td><td>-74</td><td>-75</td><td>-76</td>
<td>...77</a>.<sup>Bo</sup></td>
<td>-78</td><td>80<sup>s</sup>-87</td><td>89-90</td>
<td>-91</td><td>-92</td><td>-93</td><td>-95</td>
```

So n = 72 is 89-90, n = 73 is -91, n = 74 is -92, n = 75 is -93, n = 76 is -95. The n = 75 cell prints no lower bound, the upper bound 93, and no trailing period (not marked exact). The note reads "We have 89 ≤ A(72,14,8) ≤ 90, where the lower bound follows by deleting the points of one line from AG(2,9), and removing a point from the eight lines parallel to it." The d = 14 tables list weights only up to 16 (w <= n/2), so the mirror cell A(75,14,67) is not printed separately; it is the same cell by complement symmetry, and the page mentions no other value for A(75,14,8) or A(75,14,67).

My reading of "the lower bound shown at verification time in the (n,d,w) cell": the page states at the top that "The tables below give the best known lower (and upper) bounds". In this row the page uses three forms: "a." (exact), "a-b" (both bounds) and "-b" (upper bound only). The "-b" form appears exactly at n = 65 to 68 (after 72. at n = 64), at n = 70 (after 77. at n = 69) and at n = 73 to 76 (after 89-90 at n = 72), and the next printed lower bound is always larger than the one before it (80 at n = 71, 89 at n = 72). That is, the table leaves the lower end blank when it is no better than the lower bound to its left, which carries over because A(n,d,w) does not decrease in n (append zero coordinates). Read in the table's own notation, the n = 75 cell "-93" stands for the interval 89 to 93, so the lower bound the cell shows is 89. The other possible readings (no bar at all, or 0) would contradict the page's own statement that the tables give the best known lower bounds and would make the bar weaker, not stricter; 89 is the largest lower bound derivable from the page for this cell (no other row or note gives more for n = 75). I therefore judge that the criterion can be applied to this cell with the bar 89 without stretching its wording, and the package compares against exactly that value while saying plainly that the cell lists no lower bound of its own. A strictly literal reader could object that no number is printed in the cell; I record that objection and do not accept it, for the reasons above.

Remaining conditions: M = 90 > 89; M = 90 <= 93 (upper bound not exceeded); d = 14 is even; the cell is not marked exact; the mirror cell was considered (README.md names A(75,14,67) explicitly).

arXiv (one request per URL):
- https://arxiv.org/abs/2608.13906 and https://arxiv.org/html/2608.13906v1 (Echols): HTTP 200 each. The results table parses into 124 rows, with n from 20 to 63 and d in {6, 8, 10, 12, 14}; the d = 14 rows are (29,14,13), (30,14,13), (34,14,14), (38,14,14). No value for A(75,14,8).
- https://arxiv.org/abs/2607.19550 and https://arxiv.org/html/2607.19550v1 (Lysenstoen): HTTP 200 each; the paper is about A(23,6,10) and A(24,6,10). No value for this cell.
- Newer papers: one arXiv API query (https://export.arxiv.org/api/query, "constant weight codes" OR "constant-weight codes", newest first, 40 results), HTTP 200. Papers since August 2026 that give lower bounds: 2611.24958 (13 cells, all d = 4 or 6; its HTML, HTTP 200, lists them), 2610.24025 (d = 6 only, per abstract), 2611.03682 (d = 8 codes for kissing numbers, per abstract). None mentions A(75,14,8) or d = 14 at this length. A first request to the http form of the API URL answered 301 (redirect to https); the https URL was then requested once.

The criterion holds for this object and cell under the reading above.

## 4. The package's statements

Checked against the object, the logs, the source code and the live page:

- Scope sentence (README.md, first paragraph under "## What"): states the object, n, w, d, M = 90, that the n = 75 cell shows no lower bound of its own and the upper bound 93, that the bar 89 comes from the 89-word A(72,14,8) code padded with three zero coordinates, and that 90 exceeds 89 and does not exceed 93. True and not overstated. The phrase "the largest size the table gives for this cell is 89" is an inference worded as table content, but the same sentence and the next paragraph say exactly how it is obtained; not material.
- Quote of the page's sentence: present in README.md (twice) and RECORD.md; matches the page character for character with line breaks collapsed (script output: "quote in page ... True", "README.md contains quote: True count 2", "RECORD.md contains quote: True count 1"). The page uses the literal character ≤, not an entity.
- Credits: the table's author (A. E. Brouwer) with the page URL, the fetch time 2026-12-09T04:43:30Z and the exact quote; the construction the start code follows is credited to the page's note. Method sources: Rosin, arXiv:2603.00174 (HTTP 200, title "Automated Discovery of Improved Constant Weight Binary Codes", abstract names a bit-swap tabu search) and https://github.com/Constructive-Codes/CWBC (HTTP 200); Echols, arXiv:2608.13906 for seeded initialization (its abstract says "Using seeded initialization with bit-swap tabu search"). Adequate.
- No "solved", "first ever", "breakthrough", "world record" or similar (grep found none).
- (a) No copy of someone else's code: the start code is built by how-we-built-it/w8starts.py; nothing is downloaded. I built it myself: 89 words, weight 8, minimum distance 14, positions 73 to 75 zero in every word, sha256 456c23faff803c5014f0cccf74228494600b598bf04db0d155b7b5961a403b8a as stated; the object shares 0 of its 90 words with it, as stated. The script deletes the line x = 0 of AG(2,9) (GF(9) = GF(3)[t]/(t^2+1)), keeps 8 points on each of the 81 lines meeting it and drops one random point (random.Random(1)) from each of the 8 parallel lines, which is the page's construction.
- (b) Run times: 9.5 CPU s (Linux x86-64) and 1.7 CPU s (macOS arm64) in README.md, RUN_IT_YOURSELF.md, RECEIPTS.md and COMMANDS.md agree with how-we-built-it/logs/rebuild-run.log and rebuild-run-macos.log. My own replay of how-we-built-it/rebuild.sh on a scratch copy (macOS arm64, Apple clang 21.0, Python 3.15.2) printed the same lines with 1.9 CPU s, "iter 272231: size 90 found", "search output equals the object (without its first line), byte for byte", PASS.
- (c) Against how-we-built-it/ppsearch.c, run_tabu and greedy_block: the added word takes a random first position, then seven times the position minimising the sum of cov over chosen positions, ties random (as COMMANDS.md says); the cost is sum of c(c-1)/2 over position pairs (add_block_cov adds cov before incrementing); the clash list is the words with blockconf > 0, i.e. sharing two positions with another word; with --scan 16, K = 16 draws clist[rbelow(nb)] with repetition when the list has more than 16 words, otherwise the whole list; every 1-to-0 move of each word drawn is evaluated and the lowest new cost taken, ties random; the tabu mark is step + 10 + rbelow(11) on both positions, tabu while mark > current step, which is the next 9 to 19 steps; aspiration when the new cost is below the least cost seen at this size; a random move when every examined move is tabu; --noise-permille 0 disables the default 5 per mille random moves; the cost-0 check is at the top of each step, and the found code is written sorted (wcmp). With no --climb there is no other `continue`, so "found at the start of step 272,231 (after 272,230 moves)" is exact. Seed 51, --iters 12000000, --target 90 match rebuild.sh and the logs. The program reads no clock (grep for time/clock finds only the header comment).
- (d) No sentence describes a run, state or file outside the package. Pull request #1368: one request to the GitHub REST API (HTTP 200) shows it open, unmerged, opened by the same contributor account, claiming A(76,14,8) >= 90 with a different object (sha256 prefix 402e8f63). The package's statement that appending a zero coordinate to this code gives A(76,14,8) >= 90 is true (my check above), and the package does not claim that cell.
- (e) No file names an AI system, model or AI company, a host name or a local absolute path (grep over the whole package; the only hits for the host-name pattern were substrings of the word "improving").
- (f) README.md, RUN_IT_YOURSELF.md, COMMANDS.md, RECEIPTS.md, INDEX.csv and RECORD.md agree on M = 90, bar 89, upper bound 93, object sha256 9d56aa59..., start-code sha256 456c23fa..., seed 51, step 272,231, fetch time 2026-12-09T04:43:30Z, page sha256 de1fe0c4..., and the run times.

## Problems found

None material. Minor notes only:
- verify-it-yourself/planted_bugs.py labels mix 1-based word numbers with 0-based positions ("word 1: 1 moved from position 2 to 3"); the behaviour is correct.
- RECEIPTS.md dates its runs "2026-12-08" with no time zone while the page fetch is 2026-12-09T04:43:30Z UTC; the logs carry no dates, so this cannot be checked, and it is consistent with a local date west of UTC.
- The header comment of how-we-built-it/ppsearch.c says "Every clashing word is scanned", which is the default; COMMANDS.md correctly describes the --scan 16 behaviour actually used.

## Reasoning

The bank text matches the brief exactly. The object is a valid (75,14,8) constant-weight code of 90 words by my own exhaustive check, and it is rebuilt byte for byte from the package's own start-code script and search program. The table cell, read in the table's own notation, shows the interval 89 to 93; 90 is strictly above the lower end and not above the upper end, the cell is not exact, the mirror cell is the same cell, and neither the two named arXiv papers nor any newer arXiv paper I found gives a value at or above 90 for this cell. The package states its bar plainly, credits the table, the construction and the method sources, and every number, time and code description I checked agrees with the logs, the code and the live page.

pass: true
