# REPRODUCE verdict: constant-weight-codes, cell A(28,8,12)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-18T17:38:06Z

## 1. Independent check of the object and the start code

I wrote my own checker (my scratch folder, mycheck.py, Python standard library, run with `-I`) from the definition before reading anything in verify-it-yourself/. It reads every line, skips lines starting with `#`, requires each remaining line to be exactly 28 characters from {0,1}, converts it to a Python int, checks popcount == 12, distinctness, and computes popcount(x ^ y) for every one of the M(M-1)/2 pairs (no sampling).

object/A-28-8-12-4965words.txt:

```
sha256 65045bc3a9d0524c9077a4671aa8ec9da1acb41d67c971e4e23ca7beff16e220
bytes 144178 ends_with_newline True
lines 4966 comment_lines 1 word_lines 4965
comment: # rebuild: src/poolmisfhymt10 28 8 12 data/pd2812/pd-mosaic-r6.txt data/pd2812/pd-r7.low data/pd2812/pd-r7 14018 3 30000 8 25000 0 6 700000 20 50 1 8 | lane seed 14020 | iteration 48000 M=4965
M 4965 distinct 4965
pairs 12323130 expected 12323130
hist 8:625887 10:664727 12:4379780 14:2007558 16:3815347 18:467764 20:359084 22:143 24:2840
min_distance 8
OK
```

This agrees with README.md and RUN_IT_YOURSELF.md (sha256 65045bc3..., 4965 words, 12323130 pairs, the same distance distribution, minimum distance 8). After my own check I also ran the claimant's verify-it-yourself/check_cw.py on the object; it printed the same sha256, pair count and histogram and `PASS` (exit 0).

how-we-built-it/start-4964words.txt (the input of the rebuild):

```
sha256 116d3d1a871ab622d3f17299b85e8259f362e67232df07f817efe77b817a65bf
bytes 144844
lines 4965 comment_lines 1 word_lines 4964
M 4964 distinct 4964
pairs 12318166 expected 12318166
hist 8:625701 10:664002 12:4379014 14:2005300 16:3815133 18:466972 20:359057 22:122 24:2865
min_distance 8
OK
```

It is a valid 4964-word code with minimum distance 8, and its sha256 is the one pinned in how-we-built-it/rebuild.sh and listed in README.md.

## 2. The table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html (saved with headers in my scratch folder), started 2026-12-18T17:36:05Z:

```
http_code=200 size=133747
date: Fri, 18 Dec 2026 17:36:06 GMT
content-length: 133747
last-modified: Fri, 18 Dec 2026 15:22:49 GMT
sha256 e7450c8398f353d85f226b2d157167e0a1e7eb29542253a388bb5b9e9d1bdfe2
```

Section "Bounds on A(n,8,w)" has columns w = 5 to 14. Row n = 28, eighth data cell (w = 12), as in the page source:

```
<td><a href="cwc/d8/a28.8.12.4962H">4962</a><sup>Pl</sup>-17008<sup>KT</sup></td>
```

Reference entries on the page for those labels:

- Pl: "Pliny the Liberator (elder-plinius), emails, 2026-10-13,16, with 30 new codes."
- KT: "Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1, Dec 2012."

The mirror cell A(28,8,16) is not printed anywhere: the table's columns stop at w = 14 = n/2, and a search of the page source for `28.8.16`, `A(28,8,16)` and `28,8,16` found nothing (grep exit 1). By complement symmetry its value is the same cell's.

So lower bound 4962 (Pl), upper bound 17008 (KT). M = 4965 > 4962 (margin 3) and 4965 <= 17008. The Last-Modified date matches the one in README.md, so the page has not changed since the claimant's read.

Not in my role's steps: the comparison with the arXiv papers named in the success criterion (Echols, Lysenstoen and newer); I did not check those.

## 3. Rebuild

### 3(a) Reading how-we-built-it/

- Inputs. rebuild.sh uses only files in the package: it checks the sha256 of how-we-built-it/start-4964words.txt and of the included candidate file, compiles how-we-built-it/plowscan.cpp and how-we-built-it/poolmisfhymt10.cpp (which includes how-we-built-it/cwlib.hpp), copies the start file into a temporary folder under its original name, regenerates the candidate file with the scan there and gives that regenerated file (not the included one) to the search. The included how-we-built-it/candidates-4964words.low is used only for the comparison. It needs only g++ (C++17, threads) and python3 (for sha256).
- Lane randomness. Each lane builds its own `mt19937_64 rng(seed0+li)` and its own ILS state, batch buffers and marks inside the lane lambda; random numbers are taken only as `rng() % k` (no library distributions, whose output can vary between implementations). The shared objects (graph, adjacency bits, candidate and owner tables, byc, cumhot1) are built before the threads start and only read; fillscore and pickscore are copied into each lane's ILS. The only `static` in the search code is a `thread_local` scratch vector in trySwap. A grep of the three sources for time, chrono, clock, random_device, getpid and distribution found nothing; the clock is not read. Hash containers (`unordered_set` in both programs, `unordered_map` in cwlib's Blocker) are used only for membership tests and are never iterated to make a decision; the Blocker uses its hash-count mode for this cell, and the graph is built by sorting. Each lane writes its own file (named with `-s`, its seed and `.txt`); output to standard output is under a mutex and only its interleaving depends on timing. The winner choice after the join depends only on the lane results. I found no decision that depends on thread timing or on hash iteration order.
- Scan. plowscan splits the C(28,12) ranks into fixed contiguous ranges per thread, collects each range into its own vector and writes them in range order; rebuild.sh compiles it without -fopenmp, so the `omp` pragma is ignored and the ranges run one after another in a single thread. The output cannot depend on thread timing. Its first line records the command line, so the same file names give the same bytes.
- First line of the object. The search writes the first line itself (`write_code` writes `# ` plus a header built from the literal `rebuild: src/poolmisfhymt10` and the program's own arguments, the lane seed, the iteration and M), so the byte-for-byte comparison covers it.
- rebuild.sh checks. Start file sha256 against the pinned 116d3d1a...; the included candidate file's sha256 against c023f648...; the regenerated candidate file's sha256 against the same value and `cmp -s` against the included copy; the search's exit status; `grep -q '^lane 14020 RESULT base 4964 best 4965 gain +1 improved 1 iterations 48000 '`; and `cmp -s` of data/pd2812/pd-r7-s14020.txt (the lane file) against object/A-28-8-12-4965words.txt. Every failure path prints FAIL and exits 1; PASS is printed only after the last cmp succeeds. The checks are honest.

### 3(b) My run

I copied the package as a tar file (sha256 3759d18ad43413ee9eaad38fec4661c2f5460befdf66838374257abd65038c39) to a Linux x86-64 machine (uname -m: x86_64; g++ (Debian 14.2.0-19) 14.2.0; Python 3.13.5), unpacked it in my named folder and ran `nohup nice -n 10 sh how-we-built-it/rebuild.sh > replay.out 2>&1 < /dev/null &` once, from the unpacked package. The machine was loaded by other work (load average about 10). replay.out (copied to my scratch folder, sha256 53165aeaff56095036d700ffb47872aa8b24bc9eaa375a09ca84350ca31145e6), in full:

```
started 2026-12-18T17:35:48Z
start file sha256 116d3d1a871ab622d3f17299b85e8259f362e67232df07f817efe77b817a65bf
scanned 30421755 codeM 4964 kept 4150 hist 0 5460 1490 172 35 50 94 395 1418 30412641
candidate file sha256 c023f648dfe02b2dce6e90992bbe8c9c5164fb2372ee70f0d52ddcfefd3be3d0
candidate file equals how-we-built-it/candidates-4964words.low, byte for byte
poolmisfhymt10 base 4964 pool 4150 vertices 9114 hist c0=0 c1=496 c2=1490 c3=172 c4=35 c5=50 c6=94 c7=395 c8=1418
GRAPH V 9114 E 98851 avgdeg 21.692 maxdeg 338
adjbits 9.9 MiB
lane 14018 START sol 4964 base 4964
lane 14019 START sol 4964 base 4964
lane 14020 START sol 4964 base 4964
lane 14020 BEST iteration 8175 size 4965 gain +1
lane 14018 progress it 25000 cur 4964 best 4964 gain +0 log 0 hy 7.78 bp -4.29/0
lane 14019 progress it 25000 cur 4964 best 4964 gain +0 log 0 hy 6.33 bp -3.36/0
lane 14020 progress it 25000 cur 4965 best 4965 gain +1 log 0 hy 7.66 bp -4.27/0
lane 14019 RESULT base 4964 best 4964 gain +0 improved 0 iterations 48000 hy 6.33 bp -3.36/0
lane 14018 RESULT base 4964 best 4964 gain +0 improved 0 iterations 48000 hy 7.79 bp -4.32/0
lane 14020 RESULT base 4964 best 4965 gain +1 improved 1 iterations 48000 hy 7.70 bp -4.30/0
RESULT winner lane 2 seed 14020 best 4965 gain +1 wrote data/pd2812/pd-r7.txt
0m0.000000s 0m0.000000s
1m27.180000s 0m0.320000s
finished 2026-12-18T17:37:12Z
lane 14020 output equals the object, byte for byte
PASS
```

84 seconds of wall time (17:35:48 to 17:37:12), 1m27.18s user and 0.32s system CPU.

Comparison of the 10 search lane lines (3 START, 1 BEST, 3 progress, 3 RESULT), sorted, with how-we-built-it/logs/original-run.log and how-we-built-it/logs/rebuild-run.log: identical as sets, every line byte for byte (diff of the sorted lists shows only rebuild.sh's own line "lane 14020 output equals the object, byte for byte", which is not a search line and is absent from the original log). Only the order in which lanes printed differs: my run printed the 14018 progress line before the 14019 one (original: after), and the RESULT lines in the order 14019, 14018, 14020, which matches the original log and differs from rebuild-run.log (14018 first). This is the thread-timing interleaving that COMMANDS.md describes, not a difference in content. The scan line `scanned 30421755 codeM 4964 kept 4150 hist 0 5460 1490 172 35 50 94 395 1418 30412641` is identical to the original log's; the `poolmisfhymt10 base ...`, `GRAPH`, `adjbits` and final `RESULT winner` lines are identical too.

### 3(c) Times stated in the package

how-we-built-it/logs/rebuild-run.log: `started 2026-12-18T17:20:05Z`, `finished 2026-12-18T17:21:29Z` (84 s), times line `1m26.340000s 0m0.450000s` (86.79 CPU seconds). README.md states 1m26.34s user, 0m0.45s system, 86.8 CPU seconds and 84 seconds of wall time; RUN_IT_YOURSELF.md states the same and shows the same start and end lines; COMMANDS.md states start 2026-12-18T17:20:05Z, end 2026-12-18T17:21:29Z, 84 s, 1m26.34s user and 0m0.45s system, 86.8 CPU seconds. All agree with the log.

## 4. Lineage and the table code

how-we-built-it/logs/lineage.tsv has 43 rows. My script (my scratch folder, lineage_check.py) takes every `data/...` or `../inputs/...` file name ending in .txt or .low from the command part of each header and looks it up:

- the row data/pd2812/pd-mosaic-r6.txt has sha256 116d3d1a871ab622d3f17299b85e8259f362e67232df07f817efe77b817a65bf, the start code's;
- every parent file named in any header is a row of the table (missing parent names: none);
- following parents from data/pd2812/pd-mosaic-r6.txt reaches 42 of the 43 rows (the one not reached is the object's own row);
- the only row without a header is ../inputs/starts/table-cw-28-8-12-4962.txt, the table code. The one other row without parents, data/pd2812/c1verts.txt, has a header saying it is a pool of arity-one candidates collected by the search's driver (a word pool from the scans, not a code from outside).
- The row data/pd2812/bestcell.txt now holds the object (sha256 65045bc3...), so the recorded graph has a loop through it; COMMANDS.md discloses this and says that when pd-mosaic-r6.txt was made the file held data/pd2812/pd-r3-s14006.txt. That is the contributor's record and cannot be checked from the package; it concerns only the earlier, unreplayed rounds.

One curl request to https://aeb.win.tue.nl/codes/cwc/d8/a28.8.12.4962H at 2026-12-18T17:37:25Z: `http_code=200 size=39705`, Last-Modified Sat, 17 Oct 2026 05:47:12 GMT, sha256 d228596a2b65c0af68b81a290139a442959b0d3180ef9a77e15aed0c2713eb4f. After skipping the header line `$BASE=16`, I converted each of the 4962 hexadecimal numbers to its 28-digit binary expansion, one word per line in the same order with a newline after each:

```
decoded words 4962 distinct 4962 weights [12]
decoded sha256 02553ea43f9584446414c23dc611e751cbfb6a8f037e0c115d30aae43e6c5341
```

This equals the sha256 that lineage.tsv gives for ../inputs/starts/table-cw-28-8-12-4962.txt. My checker on the decoded file: 4962 distinct weight-12 words, minimum distance 8.

Overlap: 4131 of the object's 4965 words are in the hosted code as written (224 with coordinates reversed); 4339 of the object's words are in the 4964-word start code. These match the numbers in README.md.

## Problems found

None that affect the claim. Notes:

- The rounds before the last one are not replayed (stated by the package); their lineage rests on the recorded headers and hashes, and the bestcell.txt row is the overwritten file, as disclosed.
- The arXiv part of the success criterion is not among this role's steps and I did not check it.

## Reasoning

The object is a valid constant-weight code with the claimed parameters: 4965 distinct words of length 28 and weight 12, minimum distance 8, checked over all 12323130 pairs by my own code. The live table cell is 4962 (Pl) to 17008 (KT), so 4965 is a strict improvement of 3 and within the upper bound; the mirror cell is not printed separately. The source shows no clock, no shared mutable state between lanes and no decision on hash order or thread timing, and the scan is single-threaded in fixed rank order. One rebuild, run by me on a different machine from the package alone, regenerated the candidate file byte for byte and produced the object byte for byte (first line included), with search and scan log lines identical in content to both included logs. The stated times agree with the included rebuild log, and the lineage leads back only to its own rows and to the hosted table code, whose decoded sha256 matches.

pass: true
