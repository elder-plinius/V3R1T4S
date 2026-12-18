# REPRODUCE verdict: constant-weight-codes, cell A(26,8,12)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-18T17:39:37Z

## 1. Independent check of the object and the start file

I wrote my own checker (my scratch folder, mycheck.py, Python standard library, run with `python3 -I`) from the definition before opening verify-it-yourself/; I did not run or use the claimant's checker. It reads every non-comment line, requires exactly 26 characters from {0,1}, stores each word as a Python int, checks the weight of every word, distinctness, and computes popcount(x ^ y) for every pair (no sampling).

object/A-26-8-12-3140words.txt:

```
sha256 ead77b301474eb032d0e3c60c9dfa96150ac5804eac87427e3acaf517264d8e3
bytes 84961 ends_with_newline True
words 3140 bad_lines 0 []
weights {12: 3140}
distinct True 3140
pairs 4928230 expected 4928230
hist {8: 582227, 10: 291683, 12: 2101916, 14: 883108, 16: 848019, 18: 196105, 20: 23822, 24: 1350}
min_distance 8
OK
```

This matches README.md (3140 distinct words, length 26, weight 12, minimum distance 8, sha256 beginning ead77b30) and INDEX.csv (full sha256 identical).

how-we-built-it/start-3139words.txt (the input of the rebuild):

```
sha256 3c5917fab2d11d6a73ec2586c9ad6ec70dae34c132c3b8e10f84ba73b82dedc6
bytes 85611
words 3139, weights {12: 3139}, distinct True
pairs 4925091 expected 4925091
hist {8: 590318, 10: 285259, 12: 2110379, 14: 872355, 16: 847369, 18: 194203, 20: 23857, 24: 1351}
min_distance 8
OK
```

The object shares 2997 words with the start code and 2643 with the hosted table code (0 with that code's coordinates reversed), as README.md states.

## 2. The table cell

One curl request to https://aeb.win.tue.nl/codes/Andw.html (headers and body saved in my scratch folder):

- HTTP status 200; Date: Fri, 18 Dec 2026 17:37:33 GMT; Last-Modified: Fri, 18 Dec 2026 15:22:49 GMT; Content-Length: 133747; body sha256 e7450c8398f353d85f226b2d157167e0a1e7eb29542253a388bb5b9e9d1bdfe2 (133747 bytes). The sha256 and Last-Modified equal the values in the-record-we-beat/RECORD.md.
- Section "Bounds on A(n,8,w)", row n = 26 (columns start at w = 5): 30, 130, 264, 763, 890, 1520, 2049, then for w = 12 the page source reads `<td><a href="cwc/d8/a26.8.12.3108H">3108</a><sup>Šim</sup>-6741<sup>S</sup></td>`, then w = 13 (3588-7080).
- Lower bound 3108, label Šim; reference entry: "Šim: Filip Šimerda, emails 2026-12-06, shows A(24,10,9) ≥ 60, and email 2026-12-07 with 7 new codes."
- Upper bound 6741, label S; reference entry: Alexander Schrijver, "New code upper bounds from the Terwilliger algebra and semidefinite programming", IEEE Trans. Inform. Theory 51 (2005) 2859-2866.
- Mirror cell A(26,8,14): not printed anywhere. Row 26 ends at w = 13 = n/2, and the page contains no "a26.8.14" link or "26,8,14" text (grep count 0). Under complement symmetry A(26,8,14) = A(26,8,12), so it carries the same bounds.
- 3108 < 3140 <= 6741: strictly greater than the lower bound and not above the upper bound.

## 3. Rebuild

### 3a. Reading how-we-built-it/

- Inputs: rebuild.sh uses only how-we-built-it/start-3139words.txt (sha256-pinned), the two source files plus cwlib.hpp, and the candidate file it regenerates with plowscan (sha256-pinned); it compares with object/A-26-8-12-3140words.txt. Nothing else is read; it needs only g++ and python3 (for sha256).
- Lane randomness: each lane constructs its own `std::mt19937_64 rng(seed0 + li)`; the clock is never read (no time/chrono/random_device/rand in the three files). Shared data (graph, adjacency bitset, words, candidate owners, incidence lists, cumulative tables, binomial table) is built before the threads start and is only read by them; each lane has its own ILS object, marks, batch buffers and output file name; the one `static thread_local` buffer in ILS::trySwap is per thread. The mutex only orders log printing. Hash containers (`unordered_set` while loading, `unordered_map` in Blocker scan mode) are used only for membership or lookup, never iterated to make a decision; plowscan's own open-addressing table uses a fixed hash function. Lane behaviour that depends on the lane index (anchor choice, maxlen) uses `li`, which is fixed per lane. Winner selection happens after join and depends only on the lanes' results. I found no decision that depends on thread timing.
- Scan: plowscan splits the rank range into fixed contiguous intervals per thread index and writes the per-thread records in thread order after the loop; `#pragma omp parallel for` is inactive because rebuild.sh compiles without -fopenmp, so the scan is single-threaded in the rebuild, and its output would not depend on timing even if parallel.
- First line: write_code writes `# ` plus a header built inside the program (`rebuild: src/poolmisfhymt10` + argv[1..] + ` | lane seed ` + seed + ` | iteration ` + i + ` M=` + size), so the object's first line is produced by the program and is covered by the byte-for-byte comparison.
- rebuild.sh checks: sha256 of the start file against 3c5917fa...dc6 (fail otherwise); sha256 of the regenerated candidate file against 56de44e1...8a58 (fail otherwise); exit status of the search; `grep -q '^lane 9008 RESULT base 3139 best 3140 gain +1 improved 1 iterations 16000 '`; `cmp -s` of the lane-9008 file with the object. Each check prints FAIL and exits on failure; PASS is printed only after cmp succeeds. The checks are honest.

### 3b. My run

On a Linux x86-64 machine (`uname -m` x86_64, g++ (Debian 14.2.0-19) 14.2.0, under other load), the unmodified package was copied into my named remote folder and `nohup nice -n 10 sh how-we-built-it/rebuild.sh > replay.out 2>&1 < /dev/null &` was run once. replay.out (copied to my scratch folder, sha256 1234e7db93e37a347b26c7c105d5477b0ea6a8b8e76acfc753af78bd7f35227b), last lines:

```
RESULT winner lane 2 seed 9008 best 3140 gain +1 wrote data/c8pop/r4-a.txt
0m0.000000s 0m0.000000s
2m10.090000s 0m1.240000s
finished 2026-12-18T17:37:16Z
lane 9008 output equals the object, byte for byte
PASS
```

It started at 2026-12-18T17:35:45Z (91 s wall). The start-file sha256 and the candidate-file sha256 checks both passed (`candidate file sha256 56de44e1e6aa70089465c36c7346a5095678add8ea054dac2bd167f999e68a58`).

Comparison of logs:
- Scan line: mine is `scanned 9657700 codeM 3139 kept 59532 hist 0 7292 2166 3467 3233 6498 7317 12251 20447 9595029`, identical to the last scan line of how-we-built-it/logs/original-run.log.
- The search block (from `poolmisfhymt10 base 3139 pool 59532` to `RESULT winner`, 15 lines: header, GRAPH, adjbits, 11 lane lines, winner line): sorted, its sha256 is b9d6aea8e661291ab9475c0c638deec7f580cb9dce58be99f489129d97e83bd3 for my run, for original-run.log and for rebuild-run.log, so every START, BEST, progress and RESULT line is identical in all three. The only difference is line order between lanes: in my run the `lane 9006 RESULT` line printed before `lane 9008 RESULT`, the reverse of the original; rebuild-run.log also has its own interleaving. Order between lanes is thread timing in printing only, as COMMANDS.md says.
- original-run.log also contains an earlier unfinished run of the round (pool 58582) and recombination lines; these are not part of the replay, as COMMANDS.md explains.

### 3c. Stated times

how-we-built-it/logs/rebuild-run.log: started 2026-12-18T17:20:05Z, finished 2026-12-18T17:21:39Z (94 s), `times` line `2m16.990000s 0m0.980000s` (137.97 s, stated as 138.0). README.md, RUN_IT_YOURSELF.md and COMMANDS.md all state 2m16.99s user, 0m0.98s system, 138.0 CPU seconds, 94 s wall; COMMANDS.md states the same start and end times; the log excerpt in RUN_IT_YOURSELF.md equals rebuild-run.log with its progress lines removed. All agree.

## 4. Lineage

My script (lineage_check.py in my scratch folder) parsed how-we-built-it/logs/lineage.tsv (112 rows), started from data/c8pop/r4-mosaic.txt and followed every data/, cells/ and ../inputs/ file name in the header and notes columns:

- The row data/c8pop/r4-mosaic.txt has sha256 3c5917fab2d11d6a73ec2586c9ad6ec70dae34c132c3b8e10f84ba73b82dedc6, the start file's sha256.
- Every name reached is a row of the table (no missing names); all 112 rows are reachable from the start row.
- Rows without a program-written `# rebuild:` / `# lowscan:` header: ../inputs/starts/table-cw-26-8-12-3108.txt (the table code), data/pd2612/base.txt (same sha256 as that file), and two candidate-word pools written by the search's round driver (data/pd2612/c1verts.txt and data/pd2612/allverts-r11.txt, the latter naming the scan data/pd2612/pd-r11.low, which is a row). These pools are lists of weight-12 candidate words from the search's own scans, not codes. The only row from outside the search is the table code.
- One curl request to https://aeb.win.tue.nl/codes/cwc/d8/a26.8.12.3108H: HTTP 200, Last-Modified Mon, 07 Dec 2026 08:51:57 GMT, Content-Length 24873, sha256 b83c891fd8e019615f76063d587ae8a21739efecf1ada472f78137176db67ece; first line `$BASE=16`, then 3108 hexadecimal rows. Converted to 26-digit binary (one word per line, same order, newline after each): sha256 365f7616c4602570c7c2df738f09c566239ad87c3a474e7b402d9c116ef6cc57, exactly the sha256 lineage.tsv gives for ../inputs/starts/table-cw-26-8-12-3108.txt. The converted code checks as 3108 distinct weight-12 words with minimum distance 8.
- 2643 of the object's 3140 words are words of the hosted code.

## Problems found

none. Observations only: the rounds before the last are not reproducible by design (stated in the package), and the two candidate-pool rows in lineage.tsv were made by a round driver that is not in the package; neither affects the object or the replayed round.

## Reasoning

The object is a valid constant-weight code with the claimed parameters, checked exhaustively by my own code; its size 3140 is strictly above the table's lower bound 3108 and below the upper bound 6741 read from the live page; the mirror cell is not separately printed and is equal by complement. The last round was rebuilt independently from the package alone on a different run, with identical scan output, identical candidate-file hash, identical lane lines and a byte-for-byte identical object including its first line. The code's reading shows no source of nondeterminism within a lane. The lineage table is closed and its only outside input is the table's own code, whose hash I reproduced from the hosted file.

pass: true
