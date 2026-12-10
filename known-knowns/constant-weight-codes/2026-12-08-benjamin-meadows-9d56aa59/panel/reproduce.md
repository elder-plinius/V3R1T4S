# REPRODUCE verdict: constant-weight-codes, cell A(75,14,8)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-09T05:06:50Z

## 1. Own check of the object (written from the definition, before reading verify-it-yourself/)

My script (mycheck.py in my scratch folder, Python standard library) reads object/A-75-14-8-90words.txt, skips the one `#` line, parses each remaining line as a Python int, and asserts length 75, alphabet {0,1}, weight 8, distinctness, then computes the Hamming distance of every one of the C(90,2) pairs (no sampling). Output:

```
sha256 9d56aa59979d93cae097e251afba0cebe318fb69c5db8c31bfda07ce25c522d1
header lines 1 first line is header True
words 90 distinct 90
pairs 4005 min distance 14 histogram {14: 3136, 16: 869}
body sha256 5fa9762c3768c1e1ba8bf3c3912f5d2cd512ffc8ef7ebe45394cc163b1dec903
```

This agrees with README.md and RUN_IT_YOURSELF.md (sha256 9d56aa59..., 90 words, 4005 pairs, distance distribution 14:3136 16:869, minimum distance 14). Only after this did I read verify-it-yourself/check_cw.py; it performs the same exact checks (all pairs, weight, length, alphabet, distinctness, lb < M <= ub).

## 2. The table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html (headers and body saved in my scratch folder), started at 2026-12-09T05:02:40Z:

- HTTP status 200
- Date: Wed, 09 Dec 2026 05:02:41 GMT
- Last-Modified: Tue, 08 Dec 2026 21:24:43 GMT
- Content-Length: 132066 (body 132066 bytes)
- sha256 of the body: de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973

This is the same page sha256, Last-Modified and ETag that the-record-we-beat/RECORD.md records from its earlier fetch.

From the page source, section "Bounds on A(n,14,w)", table "Values of A(n,14,8)", row for n = 61 to 76, the cells for n = 72 to 76 are:

```
<td>89-90</td>
<td>-91</td><td>-92</td><td>-93</td><td>-95</td>
```

So A(75,14,8) shows `-93`: no lower bound of its own, no trailing `.` (not marked exact), upper bound 93. The note under the table reads: "We have 89 ≤ A(72,14,8) ≤ 90, where the lower bound follows by deleting the points of one line from AG(2,9), and removing a point from the eight lines parallel to it." The mirror cell A(75,14,67) is not printed anywhere on the page (grep for `A(75` finds only A(75,18,10); the A(n,14,w) tables stop at w = 8 / n = 76 here). Since A(n,d,w) does not decrease in n, the table implies A(75,14,8) >= 89 from the A(72,14,8) cell; no cell for n = 73 to 76 gives a larger lower bound. 89 < 90 <= 93 holds.

The arXiv comparisons (Echols, Lysenstoen, newer papers) are not part of the REPRODUCE role and I did not check them.

## 3. Rebuild

I packed the package folder unchanged into a tar file (sha256 02cdd28f04225e6ac447f87cfe00243b5a800fbbf24832b9407e68636f8f9fe1, same hash after copying), unpacked it on a Linux x86-64 machine in the folder the brief names, and ran `nohup nice -n 10 sh how-we-built-it/rebuild.sh` from the package folder. Its full output (rebuild.out, copied to my scratch folder):

```
compiler: cc (Debian 14.2.0-19) 14.2.0; Python 3.13.5; Linux x86_64
start code sha256 456c23faff803c5014f0cccf74228494600b598bf04db0d155b7b5961a403b8a (89 words)
ppsearch n=75 w=8 mode=tabu seed=51 start=start.txt
start size 89, target 90
iter 272231: size 90 found, written to best.txt
final: best size 90 (start 89) in best.txt
final: least cost (clashing position pairs) at size 90 was 0
CPU seconds of all steps (user+system): 9.4
search output equals the object (without its first line), byte for byte
PASS
```

It ends in PASS. `diff` against how-we-built-it/logs/rebuild-run.log shows one differing line only: `CPU seconds ... 9.4` (mine) vs `9.5` (the log). Every other line is identical.

Compiler and architecture: gcc 14.2.0 (Debian 14.2.0-19), Linux x86_64, Python 3.13.5.

Second build by hand with `gcc -O3 -march=native` on the same machine, start code built with `python3 how-we-built-it/w8starts.py ag29 75 1 start.txt` (sha256 456c23fa...403b8a), then the same search command. Output (native.out in my scratch folder):

```
ppsearch n=75 w=8 mode=tabu seed=51 start=start.txt
start size 89, target 90
iter 272231: size 90 found, written to best.txt
final: best size 90 (start 89) in best.txt
final: least cost (clashing position pairs) at size 90 was 0
real 0m7.519s  user 0m7.246s  sys 0m0.004s
```

sha256 of best.txt: 5fa9762c3768c1e1ba8bf3c3912f5d2cd512ffc8ef7ebe45394cc163b1dec903, equal to the sha256 of the object's word lines (the object without its first line).

Reading of how-we-built-it/ (COMMANDS.md, w8starts.py, ppsearch.c, rebuild.sh, logs/):

- Self-contained: rebuild.sh compiles ppsearch.c (includes only stdio, stdlib, string, stdint), runs w8starts.py (imports only random, sys, itertools) and a hashlib one-liner. Nothing is downloaded; no network call anywhere.
- Randomness: all from `--seed` via splitmix64 seeding xoshiro256** (`rseed`, `rnext`, rejection-sampled `rbelow`); no clock is read. Matches COMMANDS.md.
- Adding a word (`greedy_block`): first position `rbelow(n)`, then seven times the position minimizing the sum over chosen positions of cov[q][p] (number of words containing both), ties by reservoir sampling. Matches.
- Cost (`add_block_cov`): adds the old cov before incrementing, so cost = sum over position pairs of c(c-1)/2. Matches.
- Words examined: `clist` = words with `blockconf > 0`, i.e. sharing a position pair with another word (sharing 2 or more positions). With `--scan 16`, if the list has more than 16 words, 16 draws with repetition (`clist[rbelow(nb)]`), else the whole list. Matches.
- Move rule: for each examined word, every 1-position a to every 0-position q; the delta `-R[a] + S[q] - cov[pa][q]` is the correct cost change of the swap; lowest delta taken, ties at random. Matches.
- Tabu rule: after a move both positions get mark `it + 10 + rbelow(11)`; a move is tabu if either mark `> it`, unless `cost + dl < bestcost` (least cost seen at this size). Marks it+10..it+20 make the move tabu for the next 9 to 19 steps, as stated. If every examined move is tabu, a random move is made. `--noise-permille 0` disables the default (5) random moves. Matches.
- Stopping rule: at the top of each step, if cost == 0 the code is checked by `validcode`, sorted, written, and (no `--climb`) the loop stops; `--iters` is the step limit. "iter 272231: size 90 found" therefore means the check at the start of step 272,231 found cost 0 after moves at steps 1 to 272,230, i.e. 272,230 moves, as README.md and COMMANDS.md state.
- CPU times: README.md and COMMANDS.md state 9.5 s (Linux x86-64) and 1.7 s (macOS arm64); logs/rebuild-run.log says 9.5, logs/rebuild-run-macos.log says 1.7. They agree.
- Comparison: rebuild.sh pipes `grep -v '^#'` of the object (only its first line starts with `#`) into `cmp -s` against the freshly written best.txt in a new temporary folder; best.txt cannot be a leftover. The comparison is honest, byte for byte.

## 4. Start code against my own AG(2,9)

I ran how-we-built-it/w8starts.py with `ag29 75 1 FILE` in my scratch folder (start.txt, sha256 456c23faff803c5014f0cccf74228494600b598bf04db0d155b7b5961a403b8a, the value COMMANDS.md states). My script ag29check.py builds GF(9) independently as pairs a + b·i over GF(3) with i² = -1 (checks that every nonzero element has a unique inverse and distributivity), builds AG(2,9) as all point sets {p + t·d}, finds 90 lines of 9 points with any two meeting in at most one point, deletes the line D = {x = 0}, and maps position j (1..72) to the j-th remaining point in (x, y) order. Output:

```
AG(2,9): points 81 lines 90 two lines meet in <=1 point
start words 89 sha256 456c23faff803c5014f0cccf74228494600b598bf04db0d155b7b5961a403b8a
positions 73-75 zero in every word: True
weights {8} distinct 89
min distance 14 {14: 3168, 16: 748}
words that are 8-point subsets of a line of AG(2,9) minus line D (under this bijection): 89
distinct lines used 89 max words per line 1
lines parallel to D: 8 each contributes one word with one point removed: True
object words in start code: 0
```

So every start word, on its first 72 positions, is an 8-point subset of a distinct line of AG(2,9) on the 72 points left after deleting one line; positions 73 to 75 are 0 in every word; 89 words, weight 8, minimum distance 14; sha256 as stated. None of the object's 90 words is in the start code, as README.md says. (The bijection I used is the natural point order; any bijection that works is a witness, and this one does.)

## Problems found

none

## Reasoning

The object is a valid code of 90 words, length 75, weight 8, minimum distance 14, with the sha256 and distance distribution the claim states. The table page, fetched now and identical to the claimant's snapshot, shows `-93` for A(75,14,8) with no lower bound and not exact, and 89-90 for A(72,14,8), so the implied bar is 89 and 89 < 90 <= 93. The start code is the page's AG(2,9) construction with three zero coordinates, confirmed against my own field and plane. The replay of how-we-built-it/rebuild.sh, using only the package, reproduces the object byte for byte and its log line for line except CPU time; a second build with -O3 -march=native gives the same output. The program's behaviour matches COMMANDS.md on every point I was asked to check, including the step count 272,231 / 272,230 moves.

pass: true
